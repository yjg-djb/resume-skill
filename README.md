# onepage-resume

把用户提供的简历素材整理成“一页可投递简历”，并输出可编辑 HTML 与可提交 PDF。

## 本次增强

- **默认直出**：用户只说“做成一页简历”时，默认用 `compact` + 黑灰配色先出首稿，不再强依赖前置追问。
- **多文件合并**：支持“主简历 + 项目补充材料”模式，明确 primary / supplemental / dropped variant 规则。
- **中文压缩规则**：对中文技术简历增加单独的压缩与断行规范。
- **更透明的取舍说明**：每次都输出 change note，说明默认值、合并来源、压缩内容、折叠内容与冲突处理。
- **更稳的导出与校验**：新增 PDF 导出脚本与单页校验脚本。

## 适用场景

- 已有长简历，想压缩成一页投递版
- 只有零散经历，想快速整理成标准结构
- 主简历之外还有项目说明、面试准备稿、作品说明，想合并进一页版
- 中文技术简历内容很多，需要高密度压缩但又不能失真

## 风格建议

- `compact`：默认推荐，适合中文/内容多/赶时间
- `stripe`：更有视觉感，适合社招或希望版式更正式
- `sidebar`：适合内容中等、想强调视觉层次

## 风格预览

直接打开 `style-gallery.html` 对比三种风格。

## 典型流程

1. 收集素材（文本 / PDF / DOCX / 多文件）
2. 识别主来源与补充来源
3. 抽取结构化数据
4. 按优先级压缩为单页内容
5. 渲染 HTML
6. 导出 PDF
7. 校验单页与结构完整性
8. 返回成品与 change note

## 渲染命令

```bash
python3 scripts/render_onepage_resume.py \
  --input resume.json \
  --output resume.html \
  --style compact \
  --accent "#111111"
```

## 导出 PDF

```bash
python3 scripts/export_pdf.py \
  --input resume.html \
  --output resume.pdf
```

## 校验单页

```bash
python3 scripts/validate_onepage.py \
  --html resume.html \
  --pdf resume.pdf
```

## 目录说明

| 文件/目录 | 说明 |
|---|---|
| `SKILL.md` | 技能主流程与规则 |
| `scripts/render_onepage_resume.py` | HTML 渲染器 |
| `scripts/export_pdf.py` | PDF 导出脚本 |
| `scripts/validate_onepage.py` | 单页与结构校验脚本 |
| `references/source-merging.md` | 多文件合并规则 |
| `references/content-priority.md` | 内容压缩优先级 |
| `references/chinese-layout-rules.md` | 中文简历压缩与断行规则 |
| `style-gallery.html` | 风格预览页 |

## 事实与质量原则

- 不编造经历和数据
- 不改写时间、公司、学校、岗位
- 信息过长时优先压缩表达，而不是删掉关键事实
- 删除、折叠、冲突处理都要写进 change note
