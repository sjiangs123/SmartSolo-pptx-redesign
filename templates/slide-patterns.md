# 页面模板（Slides 格式，配合 templates/deck.css）

`LOGO` = 上传后的 logo 地址 `/_blob/<id>`。品牌文字（标语、口号、网址、邮箱）按客户原稿替换。

## 0. 每个内容页的品牌外框（放在 section 最前面）

```html
<img class="logo" src="LOGO" alt="公司名">
<p class="tagline">The leading manufacturer in serving geoscience</p>
<div class="foot"><p>The pioneer in serving science</p><p>www.example.com</p><p>Email: marketing@example.com</p><div class="pg"></div></div>
<div class="head"><p class="kicker">02 · 章节名</p><h2>页标题</h2></div>
```

## 1. 封面（深底 + 右侧照片渐隐）

```html
<section id="cover" class="dark" data-transition="fade" style="padding:128px 128px 104px; justify-content:center;">
<img src="PHOTO" alt="..." style="position:absolute; left:880px; top:0px; width:1040px; height:1080px; object-fit:cover;">
<div style="position:absolute; left:880px; top:0px; width:1040px; height:1080px; background:linear-gradient(90deg, #12201A 0%, rgba(18,32,26,0.55) 45%, rgba(18,32,26,0) 100%);"></div>
<img class="logo" src="LOGO" alt="公司名">
<div class="col" style="width:1100px;">
<p style="font-size:28px; font-weight:700; color:#7FBE26; letter-spacing:4px; margin-bottom:28px;">品牌 · 方案类别</p>
<h1 style="margin:0; font-size:96px; line-height:1.2; font-weight:700; color:#F3F7EE;">主标题第一行<br>主标题第二行</h1>
<div style="width:160px; height:8px; background:#7FBE26; margin:48px 0 40px;"></div>
<p style="font-size:34px; line-height:1.5; color:#C9D8CC;">副标题一行<br>副标题二行</p>
<p style="font-size:28px; color:#F3F7EE; margin-top:64px;">汇报人　|　日期</p>
</div>
<div class="foot"><p>口号一</p><p>口号二</p><p>口号三</p></div>
</section>
```

## 2. 目录（左大字 + 右编号列表）

每行：`<div class="row" style="align-items:center; gap:40px; padding:22px 0; border-top:2px solid #D5DECB;"><p style="font-size:52px; font-weight:700; color:#3E7A0C; width:110px;">01</p><div class="col"><h3>章节名</h3><p class="small">一句话说明</p></div></div>`，最后一行再加 `border-bottom`。5 行约 620px。

## 3. 章节分隔页

```html
<section id="sec2" class="dark divider" data-transition="fade">
（品牌外框，不要 .head）
<p class="secno">PART 02</p>
<h1>章节标题</h1>
<div class="bar"></div>
<p class="sub">一句话副标题</p>
</section>
```

## 4. 产品/要点卡片网格（3×2）

`<div style="display:grid; grid-template-columns:1fr 1fr 1fr; gap:24px;">`，每个卡片：浅主色图片框（`height:190px; display:flex; center`，产品图 contain）+ `h3`（28px）+ `.small` 一句说明。卡片约 320px 高，两行约 664px。

## 5. 左文右图（文字列 500–600 宽，竖排 3 张照片撑满 826 高）

文字列：kicker、h2、`.lead`、`ul.dots` 或 3 行 `badge + p`。照片：`class="photo"`，宽 ≈ (剩余宽 − 间距)/3。

## 6. 大图 + 侧栏要点

`.fig` 图宽 1100–1240，侧栏 3–4 个 `.card`（`.small.em` 标签 + 正文）或 `x-icon + p` 行。

## 7. 三栏对比 + 底部结论条

三个 `.card.grow`：图片（480×220）+ h3 + `ul.dots.sm`；下方 `<div class="note" style="margin-top:32px;"><p>结论…<span class="em">重点</span></p></div>`。

## 8. 步骤流程（左编号步骤 + 右示意图）

```html
<div class="row" style="gap:24px;"><div class="badge">1</div><div class="col"><h3 style="font-size:28px;">步骤名</h3><p class="small">说明</p></div></div>
```
竖向流程用卡片 + `<x-shape kind="arrow-down" style="width:36px; height:44px; background:#7FBE26; align-self:center; margin:6px 0;"></x-shape>`。

## 9. 大数字统计卡（数字与单位分开写）

```html
<div class="card grow"><div class="row" style="gap:12px; align-items:baseline;"><p class="num">5–45</p><p style="font-size:52px; font-weight:700; color:#3E7A0C;">Hz</p></div><p class="num-label">说明</p></div>
```

## 10. 主色满底宣言页

`<section style="background:#7FBE26; justify-content:center; padding:128px 160px;">`，深色文字，两个 240px 大数字 + 52px 单位 + 34px 说明。不放底栏。

## 11. 分层架构图

每层一行：左侧 300px 色块（由深到主色渐变：#12201A / #2C4A36 / #4E7A1E / 品牌色）写层号和层名，右侧 `.pills`（每行 ≤5 个 pill 以免换行）。

## 12. 表格

```html
<table style="width:100%; font-size:24px; color:#3B4A40;">
<tr style="background:#EAF1DE;"><th style="width:36%; text-align:left;">列名</th>…</tr>
<tr><td>…</td>…</tr>
</table>
```
需要强调的行整行加 `background:#EAF1DE`。每行约 53px 高。

## 13. 致谢页

与封面同结构：深底 + 右侧照片渐隐 + “THANK YOU” + 160px “谢谢” + 网址/邮箱 + 口号底栏。
