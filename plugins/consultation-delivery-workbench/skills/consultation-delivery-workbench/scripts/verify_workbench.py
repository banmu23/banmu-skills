#!/usr/bin/env python3
"""
咨询交付AI工作台一键生成 · 自动化硬质检脚本（V1）

用途：
  校验生成的单文件 HTML 是否满足「森林奶油」设计系统、零外链阻塞、
  零表单负担、中文数据卡标题、H2 汉字前置大序号、脱敏零残留及 Base64 图片合法性。
  脚本校验通过不能替代真实多视口目视验收。

用法：
  python3 verify_workbench.py <html_path> --mode customer
  python3 verify_workbench.py <html_path> --mode internal
  python3 verify_workbench.py <html_path> --mode reference
  python3 verify_workbench.py <html_path> --mode customer --browser --screenshots-dir ./shots
"""

from __future__ import annotations

import argparse
import base64
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import Any


CUSTOMER_FORBIDDEN = [
    "林川老师",
    "青松咨询工作室",
    "your_wechat_id",
    "ZIHE",
    "AI同行者",
    "banmu23",
    "@半目",
    "半目AI工作台",
    "/Users/banmu",
    "示例日期",
    "示例样板",
]

INTERNAL_FORBIDDEN = [
    "林川老师",
    "青松咨询工作室",
    "your_wechat_id",
    "/Users/banmu",
    "示例日期",
    "示例样板",
]

REFERENCE_FORBIDDEN = [
    "ZIHE",
    "AI同行者",
    "banmu23",
    "@半目",
    "多特瑞",
    "xiaohongshu.com/explore/",
    "/Users/banmu",
]

CORE_PALETTE_TOKENS = ["#f4f4ed", "#173c31", "#244b38", "#d0e7a2"]
CJK_RE = re.compile(r"[\u4e00-\u9fff]")


class WorkbenchHTMLInspector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.external_assets: list[str] = []
        self.form_elements: list[str] = []
        self.base64_images: list[dict[str, Any]] = []
        self.svg_count = 0
        self.chapter_classes: list[str] = []
        self.h2_records: list[dict[str, Any]] = []
        self.hero_r_strongs: list[str] = []
        self.style_chunks: list[str] = []

        self._in_style = False
        self._in_h2 = False
        self._h2_has_num = False
        self._h2_num_text = ""
        self._in_h2_num = False
        self._h2_text_parts: list[str] = []

        self._hero_r_depth = 0
        self._in_hero_strong = False
        self._hero_strong_parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        t = tag.lower()
        cls = attr_map.get("class", "")
        cls_tokens = set(cls.split())

        if t == "style":
            self._in_style = True
        elif t == "svg":
            self.svg_count += 1
        elif t in ("input", "textarea", "select"):
            self.form_elements.append(t)
        elif t == "script":
            src = attr_map.get("src", "").strip()
            if src.startswith(("http://", "https://", "//")):
                self.external_assets.append(f"script:{src}")
        elif t == "link":
            href = attr_map.get("href", "").strip()
            rel = attr_map.get("rel", "").lower()
            if href.startswith(("http://", "https://", "//")) and (
                "stylesheet" in rel or "preconnect" in rel or "font" in href
            ):
                self.external_assets.append(f"link:{href}")
        elif t == "img":
            src = attr_map.get("src", "").strip()
            if src.startswith(("http://", "https://", "//")):
                self.external_assets.append(f"img:{src}")
            elif src.startswith("data:image/"):
                self._check_data_uri(src, attr_map.get("alt", ""))
        elif t == "section" and "chapter" in cls_tokens:
            self.chapter_classes.append(cls)
        elif t == "h2":
            self._in_h2 = True
            self._h2_has_num = False
            self._h2_num_text = ""
            self._h2_text_parts = []
        elif t == "span" and self._in_h2 and "h2-num" in cls_tokens:
            self._h2_has_num = True
            self._in_h2_num = True

        if "hero-r" in cls_tokens:
            self._hero_r_depth = 1
        elif self._hero_r_depth > 0:
            self._hero_r_depth += 1
            if t == "strong":
                self._in_hero_strong = True
                self._hero_strong_parts = []

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t == "style":
            self._in_style = False
        elif t == "span" and self._in_h2_num:
            self._in_h2_num = False
        elif t == "h2" and self._in_h2:
            full_text = "".join(self._h2_text_parts).strip()
            self.h2_records.append(
                {
                    "has_num_badge": self._h2_has_num,
                    "num_text": self._h2_num_text.strip(),
                    "full_text": re.sub(r"\s+", " ", full_text),
                    "has_cjk": bool(CJK_RE.search(full_text)),
                }
            )
            self._in_h2 = False

        if self._hero_r_depth > 0:
            if t == "strong" and self._in_hero_strong:
                txt = re.sub(r"\s+", " ", "".join(self._hero_strong_parts).strip())
                if txt:
                    self.hero_r_strongs.append(txt)
                self._in_hero_strong = False
            self._hero_r_depth -= 1

    def handle_data(self, data: str) -> None:
        if self._in_style:
            self.style_chunks.append(data)
        if self._in_h2:
            if self._in_h2_num:
                self._h2_num_text += data
            self._h2_text_parts.append(data)
        if self._in_hero_strong:
            self._hero_strong_parts.append(data)

    def _check_data_uri(self, uri: str, alt: str) -> None:
        ok = False
        reason = "invalid_header"
        size = 0
        m = re.match(r"^data:image/([a-zA-Z0-9.+-]+);base64,(.+)$", uri, re.S)
        if m:
            fmt = m.group(1).lower()
            payload = re.sub(r"\s+", "", m.group(2))
            try:
                raw = base64.b64decode(payload, validate=True)
                size = len(raw)
                if size < 16:
                    reason = "too_small"
                elif fmt == "png" and not raw.startswith(b"\x89PNG"):
                    reason = "bad_png_magic"
                elif fmt in ("jpeg", "jpg") and not raw.startswith(b"\xff\xd8"):
                    reason = "bad_jpeg_magic"
                else:
                    ok = True
                    reason = "ok"
            except Exception as exc:  # noqa: BLE001
                reason = f"decode_error:{exc}"
        self.base64_images.append({"alt": alt, "ok": ok, "reason": reason, "bytes": size})


def run_browser_check(html_path: Path, screenshots_dir: Path | None) -> dict[str, Any]:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return {"ran": False, "reason": "playwright_not_installed"}

    chrome_candidates = [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/usr/bin/google-chrome",
        "/usr/bin/chromium",
    ]
    exe = next((p for p in chrome_candidates if Path(p).exists()), None)
    results: dict[str, Any] = {"ran": True, "viewports": {}, "all_passed": True}

    if screenshots_dir:
        screenshots_dir.mkdir(parents=True, exist_ok=True)

    url = html_path.resolve().as_uri()
    with sync_playwright() as p:
        launch_kwargs = {"executable_path": exe} if exe else {}
        browser = p.chromium.launch(**launch_kwargs)
        for name, vp in [
            ("desktop_1440", {"width": 1440, "height": 900}),
            ("sidepane_720", {"width": 720, "height": 900}),
            ("mobile_390", {"width": 390, "height": 844}),
        ]:
            page = browser.new_page(viewport=vp)
            errors: list[str] = []
            ext_reqs: list[str] = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
            page.on("request", lambda r: ext_reqs.append(r.url) if r.url.startswith("http") else None)
            page.goto(url, wait_until="networkidle")
            metrics = page.evaluate(
                """() => {
                const imgs = [...document.querySelectorAll('img')];
                return {
                    overflow: document.documentElement.scrollWidth > document.documentElement.clientWidth,
                    scrollWidth: document.documentElement.scrollWidth,
                    clientWidth: document.documentElement.clientWidth,
                    imgCount: imgs.length,
                    imgsOk: imgs.every(i => i.complete && i.naturalWidth > 0)
                };
            }"""
            )
            shot_path = None
            if screenshots_dir:
                out_png = screenshots_dir / f"{html_path.stem}_{name}.png"
                page.screenshot(path=str(out_png), full_page=(name != "mobile_390"))
                shot_path = str(out_png)
            vp_ok = (not metrics["overflow"]) and metrics["imgsOk"] and not errors and not ext_reqs
            if not vp_ok:
                results["all_passed"] = False
            results["viewports"][name] = {
                **metrics,
                "errors": errors,
                "external_requests": ext_reqs,
                "screenshot": shot_path,
                "passed": vp_ok,
            }
            page.close()
        browser.close()
    return results


def verify_html(
    html_path: Path,
    mode: str = "customer",
    allow_forms: bool = False,
    check_browser: bool = False,
    screenshots_dir: Path | None = None,
) -> dict[str, Any]:
    text = html_path.read_text(encoding="utf-8")
    # Strip HTML comments before leakage/placeholder text checks so instructional comments do not cause false positives
    text_no_comments = re.sub(r"<!--.*?-->", "", text, flags=re.S)

    inspector = WorkbenchHTMLInspector()
    inspector.feed(text)

    checks: dict[str, dict[str, Any]] = {}

    # 1. Unreplaced placeholders {{...}}
    placeholders = re.findall(r"\{\{[^{}]+\}\}", text_no_comments)
    checks["unreplaced_placeholders"] = {
        "passed": len(placeholders) == 0,
        "found": sorted(set(placeholders)),
    }

    # 2. Forbidden leakage words by mode
    forbidden_list = {
        "customer": CUSTOMER_FORBIDDEN,
        "internal": INTERNAL_FORBIDDEN,
        "reference": REFERENCE_FORBIDDEN,
    }[mode]
    leaked = [w for w in forbidden_list if w in text_no_comments]
    checks["desensitization_and_brand_isolation"] = {
        "passed": len(leaked) == 0,
        "mode": mode,
        "leaked_terms": leaked,
    }

    # 3. Zero external blocking CDN / font / script / stylesheet / remote image
    checks["zero_external_blocking_assets"] = {
        "passed": len(inspector.external_assets) == 0,
        "found": inspector.external_assets,
    }

    # 4. Zero form burden (unless explicitly allowed)
    checks["zero_form_burden"] = {
        "passed": True if allow_forms else len(inspector.form_elements) == 0,
        "allow_forms": allow_forms,
        "found": inspector.form_elements,
    }

    # 5. Core Forest Cream palette tokens present
    style_all = "\n".join(inspector.style_chunks).lower()
    missing_palette = [c for c in CORE_PALETTE_TOKENS if c not in style_all]
    checks["forest_cream_design_tokens"] = {
        "passed": len(missing_palette) == 0,
        "missing": missing_palette,
    }

    # 6. Chapter count (5~7 optimal, 4~8 tolerated with warning; hard fail < 3) + H2 Chinese bold numbering
    ch_count = len(inspector.chapter_classes)
    bad_h2 = [
        h
        for h in inspector.h2_records
        if not (h["has_num_badge"] and re.match(r"^\d{2}$", h["num_text"]) and h["has_cjk"])
    ]
    checks["chapters_and_chinese_h2_numbering"] = {
        "passed": (3 <= ch_count <= 8) and len(inspector.h2_records) >= ch_count and len(bad_h2) == 0,
        "chapter_count": ch_count,
        "recommended_range": "5-7",
        "h2_count": len(inspector.h2_records),
        "invalid_h2": bad_h2,
    }

    # 7. Hero right data panel must have clear Chinese title (not English-only)
    hero_cjk_titles = [s for s in inspector.hero_r_strongs if CJK_RE.search(s)]
    checks["hero_data_panel_chinese_title"] = {
        "passed": len(hero_cjk_titles) > 0,
        "found_titles": hero_cjk_titles[:4],
    }

    # 8. Inline SVG charts presence
    checks["inline_svg_visualizations"] = {
        "passed": inspector.svg_count >= 2,
        "svg_count": inspector.svg_count,
    }

    # 9. Embedded base64 images valid
    bad_imgs = [im for im in inspector.base64_images if not im["ok"]]
    checks["base64_images_valid"] = {
        "passed": len(bad_imgs) == 0,
        "image_count": len(inspector.base64_images),
        "invalid": bad_imgs,
    }

    browser_res = run_browser_check(html_path, screenshots_dir) if check_browser else {"ran": False}
    all_static_passed = all(c["passed"] for c in checks.values())
    overall_passed = all_static_passed and (browser_res["all_passed"] if browser_res.get("ran") else True)

    return {
        "file": str(html_path),
        "mode": mode,
        "overall_passed": overall_passed,
        "static_passed": all_static_passed,
        "checks": checks,
        "browser_check": browser_res,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify consultation delivery workbench HTML quality gates.")
    parser.add_argument("html_file", type=Path, help="Path to the generated single-file HTML")
    parser.add_argument("--mode", choices=["customer", "internal", "reference"], default="customer")
    parser.add_argument("--allow-forms", action="store_true", help="Allow form inputs when customer explicitly requested")
    parser.add_argument("--browser", action="store_true", help="Also run multi-viewport Chrome/Playwright checks")
    parser.add_argument("--screenshots-dir", type=Path, default=None, help="Save verification screenshots here")
    parser.add_argument("--json-out", type=Path, default=None, help="Write JSON verification report to file")
    args = parser.parse_args()

    if not args.html_file.exists():
        print(json.dumps({"overall_passed": False, "error": f"File not found: {args.html_file}"}, ensure_ascii=False))
        return 2

    report = verify_html(
        html_path=args.html_file,
        mode=args.mode,
        allow_forms=args.allow_forms,
        check_browser=args.browser,
        screenshots_dir=args.screenshots_dir,
    )
    out = json.dumps(report, ensure_ascii=False, indent=2)
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(out, encoding="utf-8")
    print(out)
    return 0 if report["overall_passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
