---
name: business-assessment-workbench
description: 将产品/项目/服务说明书、课件、飞书文档、PDF、旧调研表或主页资料，分「精准测评题目共创确认」与「高质感苔绿紫藤测评工作台 1:1 复刻」两大步，一键转化为客户免登录即可自测的公开外链式高转化可视化测评 AI 工作台（完美适配 WorkBuddy、Antigravity、豆包工作/飞书妙搭、Codex、Claude Code 等主流 Agent 平台）。严格复刻苔绿紫藤视觉体系、国内双高速霞鹜文楷字体、首页三平行知识卡片、双行圆点 Slogan、20 题极低门槛交互、安全视口五维 SVG 雷达图、动态行高 2x Canvas 报告长图、一键复制完整画像与 5 重「润物细无声」转化钩子，同时题目内容、维度逻辑与洞察批注随客户真实业务动态生长。当用户想把自己的产品、课程、咨询或服务做成引流钩子测评页、体检报告网站或高客单前置诊断工具时使用。
metadata:
  version: "1.0.0"
  display_version: "V1"
  marketplace: "banmu-skills"
  repository: "https://github.com/banmu23/banmu-skills"
---

# 商业测评AI工作台一键生成 · V1

把你的产品、课程、咨询或服务资料，分两大步打造成一份**客户 2 分钟傻瓜式自测、自动看清业务短板、先被自己的问题说服、并主动把体检报告和完整画像发给你**的高质感外链式测评 AI 工作台。

## 首次使用欢迎、版本检查与署名边界

- **客户通用场景**：首次响应时用温和简洁的口吻打招呼，清晰告知本流程分「第一步：共创并确认精准测评题目 → 第二步：1:1 复刻高质感测评 AI 工作台并出公开外链」两大步；并在对话结尾保留轻量版权与持续更新提示：`@半目 版权所属 / ➕微信 banmu23 / 获取持续更新🧡`（不支持 emoji 时用 `@半目 版权所属 / 微信 banmu23 / 获取持续更新`）。
- **纯净交付底线**：上述版权更新提示**仅出现在 Agent 对话回复中，绝不写入客户正式交付给其终端客户的 HTML 页面正文或页脚**；客户正式版的品牌、Slogan、赠品与联系名片 100% 归属客户自有品牌（仅当客户尚未备齐资料、主动选择“先用半目老师示范样板跑预览”时，允许在临时预览版采用示范样板并醒目提醒客户正式外发前一键替换）。
- **内部调用场景**：当检测到运行在半目 AI 工作台内部时，自动切换为内部资料源与 `AI 同行者` 品牌预设，不强行输出版权提醒。
- **版本更新检查**：新会话首次调用且网络可用时，可只读比对 `https://raw.githubusercontent.com/banmu23/banmu-skills/main/versions/business-assessment-workbench.json`；发现新版时先展示更新摘要并征得确认，绝不静默覆盖用户本地文件。

## 质量优先的 Token 节省原则

优先级固定为：**1. 成品质量 → 2. 事实准确 → 3. 隐私安全 → 4. 业务判断 → 5. Token 节省**。

- 先读最小必要资料，长文档/PDF/飞书链接分段提炼核心事实，不无差别搬运全文；
- 按当前所处阶段按需读取 `references/`，不一次性盲读所有文件；
- 第一步出题严格对标 `assets/sample-questionnaire-20q.md` 骨架与细节铁律，第二步建站严格复刻 `assets/golden-reference-workbench.html` 的完整视觉、交互与 Canvas 长图引擎，避免从零试错返工；
- 缺口追问一次集中只问 1–4 项关键项，全部附带默认兜底值（支持先用半目老师示范样板跑通预览、随时喊我一键替换）。

## 按需参考索引

- 完整 T01–T12 节点契约、通过条件与断点格式：[references/workflow.md](references/workflow.md)
- 第一大步｜精准测评题双路设计、20 题控量与选填引导细则：[references/questionnaire-design-spec.md](references/questionnaire-design-spec.md)
- 多源资料摄取、智能补缺话术与「先用半目示范样板预览」兜底：[references/intake-and-fallback.md](references/intake-and-fallback.md)
- 第二大步｜苔绿紫藤视觉规范、三平行卡片、5 重润物细无声钩子与防踩坑细则：[references/design-and-hook-spec.md](references/design-and-hook-spec.md)
- 主流 Agent 平台一键出公开外链实操与免改接力口令：[references/publish-and-platforms.md](references/publish-and-platforms.md)
- 跨平台开箱即用调用口令集：[references/cross-platform-prompts.md](references/cross-platform-prompts.md)
- 客户 3 分钟快速上手手册：[references/usage-guide.md](references/usage-guide.md)
- **第一步出题黄金样例（20 题终版）**：[assets/sample-questionnaire-20q.md](assets/sample-questionnaire-20q.md)
- **第二步建站 1:1 像素级视觉母版**：[assets/golden-reference-workbench.html](assets/golden-reference-workbench.html)
- **自动化硬质检脚本**：`scripts/verify_assessment_workbench.py`

---

## 核心执行流程（两大步 · T01–T12）

**硬规则：严禁跳过第一步「测评题共创确认门（T04）」直接生成网页！**（除非用户已明确说明“题稿已最终定稿，直接进入第二步生成网站”）。

### 第一大步｜多源读料、智能补缺与精准测评题目共创（T01–T05）

1. **T01 多源资料摄取与模式判定**
   - 接收用户上传或指定的任意产品/项目资料：产品说明书、课程大纲/课件、飞书文档链接（优先用飞书 CLI 读取，不凭标题猜内容）、PDF/Word、旧信息收集表/调研问卷、公众号/小红书主页或口述背景。
   - 判定运行模式：`internal`（半目工作台内部）或 `customer`（客户通用调用）。
2. **T02 业务解码与智能主动补缺（T02b）**
   - 提炼目标客群、核心痛点、产品卖点、5 大诊断维度、前端最想收齐的客户线索，以及后端要承接的产品/咨询/服务。
   - 扫描缺失项：品牌名与双行 Slogan、主理人称呼、微信二维码图与微信号、首页 02 附赠福利/课程清单（名称 + 链接）、期望外链发布方式。
   - **主动提醒补缺 + 最优解示范样板兜底话术**（详见 [references/intake-and-fallback.md](references/intake-and-fallback.md)）：
     - 温和一次性提醒客户补充缺失项，但**绝不卡死进度**——明确告知：“如果手头资料暂时还没整理好，不用被卡住，直接回我一句「先用半目老师样板出预览」，我先用半目老师的公开示范资料帮你把整套高质感测评工作台跑出来看效果；等你准备好自己的品牌、二维码和资料，随时喊我一声「帮我替换成我的资料」，10 秒一键全部换完。”
3. **T03 测评题双路分流**（先按需读 [references/questionnaire-design-spec.md](references/questionnaire-design-spec.md) 与 [assets/sample-questionnaire-20q.md](assets/sample-questionnaire-20q.md)）
   - **路线 A（客户已提供现成、精准的测评题目）**：
     - 直接沿用客户核心题目骨架，不推倒重做；
     - 站在高转化实战视角，从「降低填写门槛（开放问答改选择 + 轻引导选填框）、控量在 18–22 题黄金区间、五维计分对称性、前置高价值画像建档、选项认知钩子与结果页批注联动」5 个角度，输出**中肯、具体、可直接勾选采纳的落地优化建议**。
   - **路线 B（客户未提供现成测评题）**：
     - 参照内置 20 题最终版样例（`5 题极速底盘建档 + 5 大业务维度 × 3 题场景 4 选 1 = 整 20 题`，满分 500 分，80 分稳定放大虚线），根据客户真实业务动态生长全部题目与选项；
     - 严格落实：**能用选择题绝不用问答题**；纯单选自动翻页；高价值线索题采用「选择 + 带具体示例公式的可跳过选填框」；称呼与城市合并为首屏双选填；关键工具/成熟度阶梯直接升格入对应计分维度首题（并回显顶部画像），消除重复提问。
4. **T04 客户互动打磨与题稿锁定【必经确认门】**
   - 清晰呈现完整题目清单、维度计分映射、选填引导语以及「主理人视角批注 + 微信名片 3 条钩子」草案；
   - 留存当前决策断点，等待客户增删改或拍板“确认，开始生成工作台”。
5. **T05 锁定测评结构与洞察映射**
   - 根据客户定稿，锁定五维短名（4–6 字防雷达图拥挤）、4 档总分阶段称号、交叉批注模板（必自然引用客户选填线索）、每维 7 天最小一步与隐晦破局提示、以及对症「优先看」赠品映射。

---

### 第二大步｜1:1 视觉复刻、双质检与跨平台一键出外链（T06–T12）

6. **T06 加载黄金母版与品牌/素材绑定**（读取 [assets/golden-reference-workbench.html](assets/golden-reference-workbench.html) 与 [references/design-and-hook-spec.md](references/design-and-hook-spec.md)）
   - 100% 复刻「苔绿紫藤」视觉令牌（`#f2f1ed` 纸底、`#fcfaf7` 奶白卡、`#445742` 深苔墨绿主色、`#8b7394` / `#f1eaf5` 灰调紫藤点睛色）、中国国内双高速分片霞鹜文楷异步字体镜像（ZeoSeven + ZStatic，另支持纯离线模式）与品牌几何印记（客户有 Logo 则 Base64 内嵌替换）。
   - 严格复刻首页**三张平行知识卡片**结构：
     - **品牌介绍小卡**：闭合奶白卡 + 1 句通顺导语 + **圆角双行圆点紫藤 Slogan 微卡**（第一行去行尾标点，两行行首圆点垂直对齐，手机端绝不折胖）；
     - **01 核心测评大卡**（深苔墨绿 3px 顶线）：大号题量 + 开始体检 + 单次本地留存卡（默认无多余“两次对比”）+ 内置真二维码生成器自动编码当前 URL `?start=1`；
     - **02 附赠课程/资料大卡**（灰调紫藤 3px 顶线）：等宽等圆角平行书单目录（若客户暂无附赠资料，可按客户确认隐藏或转为加微领资料提示卡）。
7. **T07 单文件自包含 HTML 组装**
   - 将客户真实微信二维码压缩后以 Base64 无损内嵌（无二维码时渲染清晰占位提示框，绝不留破图）；
   - 落实 5 大防踩坑铁律：仅 `@media (hover: hover)` 触发选项悬停且切题主动 `blur()`；选填胶囊与子卡徽章 `white-space: nowrap`；SVG 雷达图严格使用安全视口坐标（`viewBox="0 0 428 316"`）确保 320px–1920px 零裁切；「重点攻克」用协调 `14px` 引导句 + 两枚独立带分数胶囊；2x Canvas 报告长图先动态测量文本行数算总高度，保证标题、7 天最小一步与底部二维码转化卡全文零截断；
   - 保留单次「保存我的体检报告图」全宽紫藤主按钮 + 「一键复制完整体检结果」（自动附带发给主理人的零尴尬开场白）+ 尾页 3 条润物细无声钩子微信名片。
8. **T08 自动化脚本硬质检**
   - 优先执行内置质检脚本（普通客户无需手动运行）：
     ```bash
     python3 scripts/verify_assessment_workbench.py /path/to/output.html --mode customer
     ```
     （若客户明确选择先用半目示范样板跑预览，用 `--mode preview-sample`；半目内部使用 `--mode internal`）。
   - 任一硬门槛 FAIL 立即定向修补并重跑，直到全部 PASS。
9. **T09 多视口真实浏览器目视验收**
   - 若当前宿主具备浏览器/Playwright 能力，务必在 **桌面端（1280/1440px）**、**右侧窗/窄桌面（720px）**、**移动端（390×844）** 真实走通 `?start=1` 直达、全套题目、结果页雷达图安全边距、重点攻克双胶囊、Canvas 长图弹窗零截断、单次留存与一键复制 Toast，确认 `scrollWidth <= clientWidth` 且无控制台报错；若宿主无浏览器环境，如实说明静态校验边界。
10. **T10–T11 跨平台一键生成公开外链**（按需读取 [references/publish-and-platforms.md](references/publish-and-platforms.md)）
    - **WorkBuddy**：原文件免改部署，直接返回免登录可打开的 `*.app.workbuddy.host` / `workbuddy.link` 首页与 `?start=1` 双链接并验活；
    - **豆包工作 / 飞书妙搭**：通过 `lark-apps` 静态应用托管发布并设置客户可见；
    - **Antigravity（反重力）**：同步用原生 `write_file` 输出自包含右侧窗可预览 HTML Artifact 链接（确保符合右侧窗 CSP）；有已授权托管 CLI 则直发外链，否则附带一段“一键发给 WorkBuddy 原样免改出外链”的标准口令；
    - **Codex / Claude Code / 通用 Agent**：按本机已登录 CLI（Cloudflare Pages / Vercel / EdgeOne / GitHub Pages）部署，无云账号时直接给零门槛 WorkBuddy 接力口令 + 本地单文件兜底。
11. **T12 落盘、双链与简洁交付**
    - 保存正式 HTML 文件（保留 `localStorage` 键名稳定以便后续迭代不丢记录）；内部调用按规范补齐 Obsidian 双链；
    - 简洁交付：公开外链（或接力发布口令）、预览/本地文件路径、质检结果与后续替换/微调提示；客户模式对话末尾附轻量版权与更新提示（若本次用了半目示范样板，额外醒目提示“正式发给客户前记得随时喊我替换成你的二维码与微信号”）。
