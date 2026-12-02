# pptx-redesign

Claude Code 技能：把已有的 PowerPoint 重新排版成统一的企业品牌风格（保留 logo、页眉页脚、品牌主色），并在不编造数据的前提下补充内容。

## 安装

把本仓库克隆到 Claude Code 的个人技能目录：

```powershell
git clone https://github.com/sjiangs123/SmartSolo-pptx-redesign.git "$env:USERPROFILE\.claude\skills\pptx-redesign"
```

更新：

```powershell
git -C "$env:USERPROFILE\.claude\skills\pptx-redesign" pull
```

## 使用

在任意项目中给 Claude 一个 .pptx，并说“帮我把这个 PPT 排版做得更美观”或“使用 pptx-redesign 技能”。

## 文件

| 文件 | 作用 |
|---|---|
| `SKILL.md` | 技能说明：流程、设计系统、版面预算、格式注意事项 |
| `scripts/extract_pptx.py` | 提取每页文字、表格、图片及母版 logo / 页脚 |
| `scripts/prep_images.py` | 压缩图片并生成缩略总览图 |
| `templates/deck.css` | 样式模板（换品牌只改顶部颜色变量） |
| `templates/slide-patterns.md` | 13 种页面模板 |

依赖：Python 3、`python-pptx`、`Pillow`。
