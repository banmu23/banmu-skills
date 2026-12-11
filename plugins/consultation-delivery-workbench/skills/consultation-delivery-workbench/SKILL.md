---
name: consultation-delivery-workbench
description: 将深度咨询结束后的逐字稿、会议纪要、飞书文档、PDF、课件或笔记，一键转化为高质感「森林奶油」单文件可视化交付 AI工作台，并按当前 Agent 平台能力（WorkBuddy、Antigravity、豆包工作/飞书妙搭、Codex、Claude Code 等）生成客户可直接打开的公开外链。严格复刻清晰色区隔离、汉字前置大序号、中文核心数据看板、内联 SVG 可视化图表、零表单阅读负担与克制隐形升级钩子，同时内容结构随客户资料动态生长。不负责咨询前备课或纯文字咨询方案起草。
metadata:
  version: "1.0.0"
  display_version: "V1"
  marketplace: "banmu-skills"
  repository: "https://github.com/banmu23/banmu-skills"
---

# 咨询交付AI工作台一键生成 · V1

把一场深度咨询沉淀成客户打开就眼前一亮、3 秒看懂重点、毫无操作负担、可直接转发外链的高质感可视化 AI工作台。

## 首次使用欢迎、版本检查与署名边界

- **客户通用场景**：首次响应时用温和简洁的口吻打招呼，说明将按流程先读资料、补齐极少必要信息再生成高质感交付页；并在对话结尾保留一条轻量版权与持续更新提示：`@半目 版权所属 / ➕微信 banmu23 / 获取持续更新🧡`（不支持 emoji 时用 `@半目 版权所属 / 微信 banmu23 / 获取持续更新`）。
- **纯净页面底线**：上述版权更新提示**仅出现在 Agent 对话回复中，绝不写入客户最终交付给其客户的 HTML 页面正文或页脚**；最终 HTML 页面的品牌、Logo、Slogan、联系方式 100% 归属当前咨询师/客户自有品牌。
- **内部调用场景**：当检测到运行在半目 AI 工作台内部时，可自动切换为内部资料源与品牌预设，且不必强行输出版权提醒。
- **版本更新检查**：新会话首次调用且网络可用时，可只读比对 `https://raw.githubusercontent.com/banmu23/banmu-skills/main/versions/consultation-delivery-workbench.json`；若发现新版，先展示更新摘要并征得确认，绝不静默覆盖用户本地文件。

## 质量优先的 Token 节省原则

优先级固定为：**1. 成品质量 → 2. 事实准确 → 3. 隐私安全 → 4. 业务判断 → 5. Token 节省**。

- 先读最小必要资料，长逐字稿/多附件分段提炼核心事实，不把全文反复粘贴进上下文；
- 按当前所处阶段按需读取 `references/`，不一次性盲读全部参考；
- 严格对标 `assets/golden-reference-workbench.html` 的 CSS 令牌、色区与 SVG 视觉水准，复用已验证布局骨架，避免从零试错返工；
- 只问最少必要变量（1–4 项），能从资料推断的绝不重复追问；
- 质量或事实核验与省 token 冲突时，质量与事实绝对优先。

## 按需参考索引

- 完整节点契约、通过条件与断点格式：[references/workflow.md](references/workflow.md)
- 视觉规范、色彩令牌、色区与图表选型：[references/design-system-spec.md](references/design-system-spec.md)
- 多源资料摄取、智能最小追问与动态结构规划：[references/intake-and-structure.md](references/intake-and-structure.md)
- 主流 Agent 平台一键出外链实操与兜底：[references/publish-and-platforms.md](references/publish-and-platforms.md)
- 跨平台低门槛调用口令集：[references/cross-platform-prompts.md](references/cross-platform-prompts.md)
- 新手快速上手说明：[references/usage-guide.md](references/usage-guide.md)
- **像素级视觉对标黄金样板**：[assets/golden-reference-workbench.html](assets/golden-reference-workbench.html)
- **自动化硬质检脚本**：`scripts/verify_workbench.py`

## 核心执行流程（W01–W12）

严格按阶段推进，不得用泛化总结替代关键核验，不得跳过质检直接宣称完成：

### 阶段 A｜多源摄取、事实核验与动态规划（W01–W03）

1. **W01 多源资料读取**：接收客户上传或指定的逐字稿、PDF、飞书文档链接、课件、表格、聊天记录或网页链接。飞书链接优先用飞书 CLI 读取，不盲猜内容；判定本次是客户通用调用还是工作台内部调用。
2. **W02 事实交叉核验与缺口扫描**：提炼核心痛点、真实底牌、诊断结论、商业/执行方案、量化数据、落地实操步骤、避坑红线与参考资料。若 AI 纪要与逐字稿原话冲突，以逐字稿原话和原始文件为准；**严禁编造任何数字、报价、案例、收益承诺或真实外链**。
   - **W02b 智能最小追问**：先从已有材料自动提取能推断的一切信息；仅针对确实缺失且影响成品体验的关键项（最多 1–4 项：交付方品牌名/Logo/Slogan/微信号、客户展示称呼与脱敏范围、可选的咨询后进阶承接服务、期望的外链发布方式），用贴心简短的口吻一次性询问，并给每项提供明确默认值（客户可直接说“按默认先出”或补充上传）。
3. **W03 动态逻辑架构规划**：内容结构必须**随客户资料自然生长，不死套单一行业板块**。严控信息密度为 **1 个总览 Hero + 5～7 个递进逻辑章节**（例如：`诊断定调 → 策略/产品模型 → 落地实操路线 → 核心数据/素材资产 → 工具提效路径 → 心法收束与后续支持`，可按 B2B/IP/电商/企业顾问/专业服务等场景增删重排）。默认锁定**零负担阅读模式**（不设勾选框、输入表单、进度保存或导入导出按钮）。

### 阶段 B｜严格视觉对标与单文件组装（W04–W06）

4. **W04 视觉母版与品牌槽位绑定**：读取 `assets/golden-reference-workbench.html` 与 [references/design-system-spec.md](references/design-system-spec.md)，100% 复刻「森林奶油」视觉系统：
   - 左侧深墨绿导航（`#173c31`）+ 右侧纸感奶油画布（`#f4f4ed`）；
   - 每个章节使用独立大圆角带顶边 5px 主题色条的低饱和雅致色区容器（`ch-01`..`ch-07` 交替），一眼分清板块逻辑；
   - Hero 下方配置一行直观的全局逻辑脉络导览条（`.logic-map`）；
   - **品牌与形象铁律**：只聚焦交付方主品牌（Logo + 一句话 Slogan + 联系方式），不堆叠冗余联名/团队标签；无 Logo 时自动渲染精致文字/几何徽标；**默认严禁放置咨询师个人形象照（含中心带人脸头像的微信二维码）**。
5. **W05 数据看板与内联 SVG 可视化编排**：
   - Hero 右侧核心数据统计卡必须配**清晰中文主标题**（如 `本场交付 · 核心数据统计`）与 4 组可溯源的核心指标，严禁只放纯英文标题；
   - 为正文关键论点定制 **4–6 张高清内联 SVG 可视化图**（如诊断对比条、五维雷达图、价值阶梯曲线、柱状排行、环形占比、阶段路线图等），全部纯 SVG 内联，零第三方图表库依赖；
   - 全页 90% 聚焦客户获得感，仅在 3 个自然承接位埋设克制高级的隐形升级钩子（品牌锚点 / 阶段进阶轻提示 / 尾章复盘与长期支持卡）。
6. **W06 单文件自包含 HTML 组装**：
   - 每个章节 `<h2>` 汉字正前方必须带醒目大号数字块（`<span class="h2-num">01</span>汉字标题`），严禁仅在英文眉标标序号；
   - **彻底移除所有外部 CDN、外部 CSS/JS 及 Google Fonts 链接**，改用优雅系统衬线/无衬线字体栈；品牌 Logo 若为本地图片则压缩后以 Base64 内嵌，确保离线双击、微信内打开、Antigravity 右侧窗、WorkBuddy 外链全部毫秒秒开；
   - 大长表、对标链接清单或模板示例用原生 `<details>` 轻量折叠，保持页面呼吸感。

### 阶段 C｜脚本硬质检与多视口真实目视验收（W07–W08）

7. **W07 自动化硬质检**：优先运行内置质检脚本（普通客户无需手动运行）：
   ```bash
   python3 scripts/verify_workbench.py /path/to/output.html --mode customer
   ```
   （内部调用时使用 `--mode internal`）。硬门槛检查：0 未替换占位符、0 样例/他方品牌残留、0 外部 CDN/字体阻塞、0 表单输入元素（除非客户显式要求互动）、所有 H2 汉字前置大序号、Hero 数据卡有中文标题、Base64 图片合法可解码。
8. **W08 多视口真实渲染与目视复核**：若当前环境具备 Chrome/Playwright，务必在 `1440×900`（桌面）、`720×900`（右侧窗/平板）、`390×844`（手机）三端核查 `scrollWidth <= clientWidth` 并查看截图，重点排查孤字折行、徽章截断、色区边界和 SVG 文字可读性；不通过项转 **W08b 定向微调修复**，绝不重写已通过板块。若当前宿主无浏览器环境，如实说明仅完成脚本与 DOM 静态审查。

### 阶段 D｜跨平台一键外链、预览与闭环交付（W09–W12）

9. **W09–W10 跨平台一键生成公开外链**：读取 [references/publish-and-platforms.md](references/publish-and-platforms.md)，按当前宿主真实能力选路（绝不虚构不存在的一键接口，绝不保存或打印客户 Token/密钥）：
   - **WorkBuddy**：直接调用内置静态网页部署能力，**严禁改写 HTML 原文件**，直接原样发布输出可免登录打开的 `workbuddy.link` 外链并验活；
   - **豆包工作 / 飞书生态**：支持通过妙搭（Spark / `lark-apps`）托管部署为可分享外链；
   - **Antigravity（反重力）**：先同步输出右侧窗可预览 HTML Artifact 链接；若已配置托管（Vercel / Cloudflare / 妙搭等）则一键部署出外链，否则自动附一段“复制给 WorkBuddy 一键原样出外链”的标准口令；
   - **Codex / Claude Code / 通用 Agent**：按已授权 CLI 托管部署（Vercel / Cloudflare Pages / EdgeOne / GitHub Pages），或提供免账号零门槛方案（直接微信发单文件 HTML 或复制一键接力口令发给 WorkBuddy 出外链）。
10. **W11–W12 落盘、双链与简洁交付**：保存正式 HTML 文件；如运行在 Antigravity，务必同步交付右侧窗可点击预览链接；内部调用同步写入索引与 Obsidian 双链。最终回复清晰给出：公开外链（或一键接力发布口令）、预览/本地文件路径、质检核验摘要与可微调提示。
