# Pose

用一张人像锚点图和多张动作参考图，在 Codex 里制作白棚人像分镜。适合测试模特转头、抓发、提发喷雾、手持造型工具等姿态。每张分镜保留动作编号，方便对照和选片。

## 安装

把下面一段发给 Codex 即可。

```text
请用 $skill-installer 从 https://github.com/GuaAha/Pose/tree/v1.1.0/skills/pose 安装 Pose 到我的 Codex 用户技能目录。若已存在 pose，请先检查版本，保留本地修改。安装后验证技能文件，并告诉我如何使用 $pose。
```

也可以手动把 [skills/pose](skills/pose) 整个目录放到 `$CODEX_HOME/skills/` 下，默认路径是 `~/.codex/skills/pose/SKILL.md`。确保没有嵌套两层同名文件夹。下一轮对话可通过 `$pose` 调用。

## 从 v1.0.0 迁移

旧版名为 `sticker-headshots`。新版本安装到独立的 `pose` 目录，原有技能不会被覆盖。请将提示词中的 `$sticker-headshots` 改为 `$pose`。确认新版本可用后，如需避免重复显示，可将旧版文件夹备份到技能目录之外。

## 生成分镜静帧

第一张放清晰的正脸照，后面按顺序附上动作参考图。需要指定产品时，另附清晰产品图并说明哪张是产品参考。

```text
使用 $pose。图 1 是人像锚点，保留五官、发型、发色、配饰和服装。其余图只参考动作、眼神和道具。用 Codex 内置图像模型，白棚柔光、3∶4 竖版、头肩入镜。每个动作单独输出一张 PNG，按动作图编号，只出静帧，不做视频。
```

静帧需要当前 Agent 可用的图像生成能力，无需安装视频依赖。两轮测试各生成了六张独立静帧。建议逐张检查侧脸特征、手指与发束的接触、道具方向和包装小字。

## 可选的 10 秒视频与选帧

视频生成需要另有可用且获授权的视频模型。此仓库提供动作编排说明和本地选帧工具，不含生成模型。仅有图片能力时可做静帧测试，不能验证动作连续性。

已有 10 秒视频时，在技能目录内使用 Python 3.11 或以上版本运行下列命令。Windows 可把 `python` 换成 `py`。

```sh
python -m pip install Pillow av
python scripts/frames.py review casting.mp4 review-01
python scripts/frames.py export casting.mp4 review-01 F0012 F0088 6.25s
```

首次运行使用新目录。打开 `review-01/选帧.html` 选图，将示例中的帧号或时间替换成你的选择。导出的原尺寸 PNG 位于 `review-01/selected/`。示例中的视频由使用者提供。
