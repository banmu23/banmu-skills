#!/usr/bin/env python3
"""Automated hard quality-gate validator for business-assessment-workbench HTML outputs."""

import argparse
import base64
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path


def check_js_syntax(html: str) -> tuple[bool, str]:
    scripts = re.findall(r"<script[^>]*>([\s\S]*?)</script>", html, flags=re.I)
    if not scripts:
        return False, "No inline <script> block found"
    node_bin = None
    if subprocess.run(["which", "node"], capture_output=True).returncode == 0:
        node_bin = "node"
    else:
        wb_nodes = sorted((Path.home() / ".workbuddy/binaries/node/versions").glob("*/bin/node"))
        if wb_nodes:
            node_bin = str(wb_nodes[-1])
    if not node_bin:
        return True, "node not available; skipped syntax parse (non-empty script verified)"
    for idx, code in enumerate(scripts):
        with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as tf:
            tf.write(code)
            tmp_path = Path(tf.name)
        try:
            proc = subprocess.run([node_bin, "--check", str(tmp_path)], capture_output=True, text=True)
            if proc.returncode != 0:
                return False, f"Script #{idx+1} syntax error: {proc.stderr.strip()[:240]}"
        finally:
            tmp_path.unlink(missing_ok=True)
    return True, f"Validated {len(scripts)} inline script block(s) with node --check"


def check_base64_images(html: str) -> tuple[bool, str]:
    uris = re.findall(r'data:image/(png|jpeg|jpg|webp|svg\+xml);base64,([A-Za-z0-9+/=\s]+)', html)
    if not uris:
        return False, "No embedded Base64 image (QR code / logo) found"
    for fmt, payload in uris:
        try:
            raw = base64.b64decode(re.sub(r"\s+", "", payload), validate=True)
            if len(raw) < 64:
                return False, f"Embedded data:image/{fmt} suspiciously small ({len(raw)} bytes)"
            if fmt == "png" and not raw.startswith(b"\x89PNG"):
                return False, "Embedded PNG header invalid"
            if fmt == "svg+xml" and b"<svg" not in raw[:200]:
                return False, "Embedded SVG header invalid"
        except Exception as exc:
            return False, f"Base64 decode failed for {fmt}: {exc}"
    return True, f"Decoded {len(uris)} embedded Base64 image(s) successfully"


def validate(html_path: Path, mode: str, strict_offline: bool) -> dict:
    html = html_path.read_text(encoding="utf-8")
    checks = []

    def add(name: str, passed: bool, detail: str):
        checks.append({"check": name, "passed": bool(passed), "detail": detail})

    # 1. Theme & palette lock (Sage & Wisteria)
    tokens = ["#f2f1ed", "#fcfaf7", "#445742", "#8b7394"]
    missing_tokens = [t for t in tokens if t not in html.lower()]
    add("palette_sage_wisteria", not missing_tokens, "All core tokens present" if not missing_tokens else f"Missing: {missing_tokens}")

    # 2. Three parallel knowledge cards on home
    has_intro = "panel-intro" in html
    has_checkup = "panel-checkup" in html
    has_gift = ("panel-gift" in html) or ("no-gift-card" in html)
    add("home_three_parallel_cards", has_intro and has_checkup and has_gift,
        f"intro={has_intro}, checkup={has_checkup}, gift_or_opted_out={has_gift}")

    # 3. Dual-line dotted slogan without trailing punctuation on line 1
    slogan_lines = re.findall(r'class="slogan-line"[^>]*>(?:<i[^>]*></i>)?([^<]+)<', html)
    line1_clean = len(slogan_lines) >= 2 and not slogan_lines[0].strip().endswith(("，", "。", ",", ".", "；", ";"))
    add("dual_line_dotted_slogan", line1_clean,
        f"lines={slogan_lines}" if slogan_lines else "Missing .slogan-line dual-line slogan")

    # 4. Question count and low-friction structure
    q_ids = re.findall(r"\bid\s*:\s*['\"]q(\d+)['\"]", html)
    q_count = len(set(q_ids))
    add("question_count_range", 12 <= q_count <= 26, f"Detected {q_count} questions (recommended 18-22)")

    # 5. Single-choice auto advance & hover/blur anti-ghost guard
    has_hover_guard = "@media (hover: hover)" in html
    has_blur_guard = ".blur()" in html
    add("anti_ghost_hover_and_blur", has_hover_guard and has_blur_guard,
        f"hover_media={has_hover_guard}, blur_on_render={has_blur_guard}")

    # 6. Safe-box SVG radar chart with 80-point dashed target line
    has_dashed_80 = "stroke-dasharray" in html and "80" in html
    has_radar_svg = "viewBox=" in html and "polygon" in html
    add("svg_radar_80_target_line", has_dashed_80 and has_radar_svg,
        f"radar_svg={has_radar_svg}, dashed_80={has_dashed_80}")

    # 7. Focus pills & anti-orphan wrap guards
    has_focus_pills = "focus-pill" in html and "focus-item-head" in html
    has_nowrap = "white-space: nowrap" in html
    add("focus_chips_and_anti_orphan", has_focus_pills and has_nowrap,
        f"focus_pills={has_focus_pills}, nowrap={has_nowrap}")

    # 8. Single result (no redundant twice-compare) + Canvas dynamic poster + copy + ?start=1
    no_twice_compare = "查看两次对比" not in html and "存为开营成绩" not in html
    has_canvas_poster = "toDataURL('image/png')" in html or 'toDataURL("image/png")' in html
    has_start_param = "params.get('start') === '1'" in html or 'params.get("start") === "1"' in html
    add("single_result_poster_and_start_param", no_twice_compare and has_canvas_poster and has_start_param,
        f"no_compare={no_twice_compare}, canvas_poster={has_canvas_poster}, start_param={has_start_param}")

    # 9. No blocked CDN (jsdelivr / google fonts) & optional strict offline
    blocked_cdns = ["cdn.jsdelivr.net", "fonts.googleapis.com", "fonts.gstatic.com", "unpkg.com"]
    found_blocked = [c for c in blocked_cdns if c in html]
    if strict_offline:
        ext_links = re.findall(r'<link[^>]+href=["\']https?://[^"\']+["\']', html, flags=re.I)
        ext_scripts = re.findall(r'<script[^>]+src=["\']https?://[^"\']+["\']', html, flags=re.I)
        add("offline_and_cdn_safety", not found_blocked and not ext_links and not ext_scripts,
            f"blocked={found_blocked}, ext_links={len(ext_links)}, ext_scripts={len(ext_scripts)}")
    else:
        add("china_cdn_safety", not found_blocked,
            "No slow/blocked overseas CDNs" if not found_blocked else f"Found blocked CDN: {found_blocked}")

    # 10. Base64 image validity
    b64_ok, b64_detail = check_base64_images(html)
    add("embedded_base64_images", b64_ok, b64_detail)

    # 11. Inline JS syntax validation
    js_ok, js_detail = check_js_syntax(html)
    add("inline_js_syntax", js_ok, js_detail)

    # 12. Placeholders & privacy/brand boundary by mode
    placeholder_tokens = ["{{", "}}", "__BANMU_QR_DATA_URI__", "TODO_REPLACE"]
    local_path_prefix = "/" + "Users/"
    if mode == "customer":
        placeholder_tokens.extend(["YOUR_WECHAT_ID", "example.com/gift-lesson", "清禾商业实验室", "林清禾", "示例占位码"])
        private_leaks = [local_path_prefix, "半目" + "AI工作台", "banmu23", "AI 同行者", "AI同行者", "南景", "养生商业", "@半目 版权所属"]
    elif mode == "preview-sample":
        private_leaks = [local_path_prefix, "半目" + "AI工作台", "清禾商业实验室", "林清禾", "南景", "养生商业", "@半目 版权所属"]
    elif mode == "golden":
        # Golden template intentionally carries YOUR_WECHAT_ID & 清禾商业实验室 as clean reference slots
        placeholder_tokens = ["{{", "}}", "__BANMU_QR_DATA_URI__", "TODO_REPLACE"]
        private_leaks = [local_path_prefix, "半目" + "AI工作台", "banmu23", "半目", "AI 同行者", "AI同行者", "my." + "feishu.cn", "南景", "养生商业"]
    else:  # internal
        private_leaks = ["清禾商业实验室", "林清禾", "南景", "养生商业", "YOUR_WECHAT_ID", "@半目 版权所属"]

    found_placeholders = [p for p in placeholder_tokens if p in html]
    found_leaks = [p for p in private_leaks if p in html]
    add("zero_unreplaced_placeholders", not found_placeholders,
        "Clean" if not found_placeholders else f"Found placeholders: {found_placeholders}")
    add("privacy_and_brand_isolation", not found_leaks,
        "Clean" if not found_leaks else f"Found unexpected brand/private tokens: {found_leaks}")

    passed_all = all(c["passed"] for c in checks)
    return {
        "file": str(html_path),
        "mode": mode,
        "strict_offline": strict_offline,
        "bytes": html_path.stat().st_size,
        "passed": passed_all,
        "pass_count": sum(1 for c in checks if c["passed"]),
        "total_checks": len(checks),
        "checks": checks,
    }


def main():
    parser = argparse.ArgumentParser(description="Validate business-assessment-workbench HTML output.")
    parser.add_argument("html_file", help="Path to HTML file to validate")
    parser.add_argument("--mode", choices=["customer", "preview-sample", "internal", "golden"], default="customer")
    parser.add_argument("--strict-offline", action="store_true", help="Require zero external <link>/<script> URLs")
    args = parser.parse_args()

    result = validate(Path(args.html_file), args.mode, args.strict_offline)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(0 if result["passed"] else 1)


if __name__ == "__main__":
    main()
