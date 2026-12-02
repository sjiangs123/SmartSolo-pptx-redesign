---
name: pptx-redesign
description: 把用户已有的 PowerPoint（.pptx）重新排版成美观、统一的企业风格演示文稿（保留公司 logo、页眉页脚和品牌主色），并在不编造数据的前提下补充内容。当用户说“帮我把这个 PPT 排版做得更美观 / 重新设计 / 美化 PPT / 按公司风格整理 PPT / 用上次那种排版”，或给出一个 .pptx 并希望改善版式时使用。
---

# PPT 重新排版（企业品牌风格）

目标：读取用户的 .pptx，提取文字、图片和品牌元素（logo、主色、页眉页脚文字），重建为一份版式统一的演示文稿。优先做成 Slides 类型的 Artifact（可下载为 .pptx / PDF）；用户明确只要 .pptx 文件时，改用 `pptx` 技能，但设计规则不变。

## 工作流程

1. **提取原稿**（脚本在本技能目录 `scripts/` 下，输出放到 scratchpad）：
   ```
   python <skill>/scripts/extract_pptx.py "<原稿.pptx>" "<scratch>/src"
   ```
   得到 `src/dump.txt`（每页文字、图片、位置、表格、母版/版式元素）和 `src/img/`（去重后的原图）。Windows 控制台是 GBK，脚本已写 UTF-8 文件，不要直接 print 中文。
2. **找品牌元素**：在 dump.txt 末尾的 MASTERS 段找 logo 图片（通常在母版左上角）、页眉标语、页脚文字（网址、邮箱、口号）。主色：解压 pptx，对 `ppt/slideMasters/*.xml` 和前几页 slide xml 做 `grep -o 'srgbClr val="[0-9A-F]*"' | sort | uniq -c`，出现最多的非黑白色即主色。用 Read 看一眼 logo 图确认。
3. **压缩图片并做缩略总览**：
   ```
   python <skill>/scripts/prep_images.py "<scratch>"
   ```
   生成 `<scratch>/up/`（长边 ≤1800px；不透明图转 JPEG；透明图保留 PNG；>8MB 的 GIF 取首帧）和 `<scratch>/sheets/sheet*.jpg`（每张 20 图带文件名）。逐张 Read 总览图，了解每张图的内容，再决定放哪页、用 cover 还是 contain。纯装饰线条、纯文字截图（可改写成 HTML 文字的）不要上传。
4. **规划大纲**（一句话说明假设即可，不必先问用户）：
   - 封面 → 目录 → 每个章节一张深色分隔页 → 内容页 → 总结 → 致谢。
   - 合并重复页（同主题多张图的页合成一页网格）；把截图里的文字（尤其黑底红字等难看的图）重写为 HTML 卡片/列表。
   - 视频不能放入 Slides：在该页 `<aside>` 备注里提醒从原文件播放。
5. **补充内容的规则**：可以加目录、章节导语、架构/流程图（用原文已有的信息重组）、核心价值总结、大数字统计页、图片中文说明、按时间排序的表格。**绝不编造统计数字、型号参数或引用**；物理常识（如“震动波 km/s 量级、泥石流 m/s 量级”）可写；不确定的写成占位符 `[__]` 并在回复中列出。完成后告诉用户哪些是你补写的，请其核对。
6. **上传图片**：Artifact publish `asset:true` + `file_paths`（每次 ≤25 个）。偶尔 `store_unavailable` 超时：只重试失败和未尝试的那几个。记下每个文件 → `/_blob/<id>` 的映射。
7. **建 deck**：按 Slides 类型的说明，先写 `project/deck.json`（完整 `order`）+ `project/deck.css`（以 `templates/deck.css` 为底，替换品牌变量）+ 封面，一次发布；再每批 5–9 页写入并发布。页面结构参考 `templates/slide-patterns.md`。
8. **自查高度与宽度**（每写完一批就算一遍，超了立刻改尺寸，见下方“版面预算”）。

## 设计系统

**画布** 1920×1080。内容页 `section { padding:150px 128px 104px }` → 内容区 1664×826（y 150–976）。

**品牌外框（每个内容页都放，位置固定）**
- logo：`position:absolute; left:64px; top:40px; width:224px; height:56px; object-fit:contain`
- 右上标语：`right:64px; top:50px; width:820px; text-align:right; 24px; 灰色`
- 底部品牌色通栏：`left:0; bottom:0; width:1920px; height:56px`，里面三段文字（口号 / 网址 / 邮箱）+ 页码（`.pg::after{content:counter(page)}`，section 上 `counter-increment:page`）。
- 品牌色较亮（如绿色、黄色）时，通栏上用深色文字（#12201A 一类），不要白字，保证对比度。
- 封面/致谢页的底栏可改为公司三句口号。

**配色**（从品牌主色派生，全部写成 CSS 变量）
- `--brand` 主色（色块、底栏、强调条、徽章）
- `--brand-ink` 主色加深到与浅底对比 ≥4.5:1，用于浅底上的强调文字和大数字
- `--brand-soft` 主色极浅底（高亮卡片、表头）
- `--ink` 深色标题、`--body` 正文、`--muted` 说明文字
- `--paper` 浅底（偏主色色相的米白，不用纯白）、`--card` 卡片底、`--line` 描边
- `--night` 深底（封面、分隔页、深色提示条），`--mist` 深底上的正文
- 状态色（红/橙/黄/蓝预警等）只在内容需要时使用，并且文字里也写明等级，不靠颜色单独表达。

**字体**：中文 `Noto Sans SC` + 西文/数字 `Inter`（同一个 Google Fonts 链接：`family=Inter:wght@400;600;700&family=Noto+Sans+SC:wght@400;500;700`）。`font-family:'Inter','Noto Sans SC',Arial,sans-serif`。

**字号阶梯**（只用这几档）：112 大标题/大数字 · 52 页标题 h2 · 34 小标题 h3 · 28 正文 · 24 说明/标签/页脚。统计页可用 160–240 的超大数字。

**统一组件**（见 templates/deck.css）：`.head`（kicker + h2）、`.card` / `.card.hl`、`.panel`、`.note`（深色结论条）、`.photo`（cover 圆角）、`.fig`（contain + 白底描边，用于图表/截图）、`.num` + `.num-label`、`.badge`（圆形序号）、`.pill` / `.pills`、`ul.dots` / `ul.dots.sm`、`.cap`。

**节奏**
- 每页标题位置一致：kicker（“02 · 章节名”）+ h2，下方 40px 进入内容。
- 一页一个观点；列表尽量变成卡片、表格、步骤、大数字或结论条。
- 结论/要点放在页底深色 `.note` 条里，关键词用 `.em`（深色条里显示为主色）。
- 章节分隔页：深底、`PART 0X`、112px 标题、主色短横条、一句副标题，带轻微上浮动画。
- 至少一张主色满底的“成果/统计”宣言页。

## 版面预算（避免溢出，必须算）

- 标题区 `.head` ≈ 147px；内容可用高度 ≈ 826 − 147 ≈ 679px。
- 文字行高 ≈ 字号 × 1.5；中文每行字数 ≈ 可用宽度 / 字号。
- 卡片高 = 上下 padding + 各行高度之和（不要写死比内容小的高度）。
- 横排 n 个元素：宽度和 + (n−1)×gap ≤ 1664；有 padding/边框的盒子内宽要减去它们。
- 网格图片：两行 ≈ 2×300 + 24；三列宽 538。
- 超出时：先缩图片高度，再减少文字，最后拆页；不要把字号降到 24 以下。

## Slides 格式的坑（已踩过）

- 行内 `<span>` 改字号无效 → 数字与单位要分成两个 `<p>`，放在 `display:flex; align-items:baseline` 的行里。
- `<li>` 上的字号会被丢弃 → 字号写在 `<ul>` 上（`ul.dots` / `ul.dots.sm`）。
- 背景图 + 渐变遮罩这类绝对定位的背景要写在最前面（先于任何流式内容）。
- 箭头用 `<x-shape kind="arrow-right|arrow-down">`；图标用 `<x-icon name="...">`（Activity Chart Check CheckCircle Clock Cloud Database Globe Lightning Link Search Settings Verified 等）。
- 不能用 `url()` 背景图、`z-index`、`float`。
- 写文件用 Write 工具；小范围数值调整可用 `sed 's/old/new/g'`（old 写完整的 `width:..px; height:..px;`）。

## 交付

给出 Artifact 链接，说明：做了哪些合并、补充了哪些内容（请用户核对）、哪些没能带过来（视频、超大 GIF 变静图），以及链接默认私有、需在 Share 菜单分享。
