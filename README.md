# Pose

给 Codex 一张人像锚点和几张动作参考图，每个动作得到一张独立的白棚人像 PNG。适合对照转头、抓发、提发喷雾和手持工具等姿态。文件名沿用动作编号，便于选片。

**v1.2.1** 使用 **TapNow MCP · Seedream 5.5 · 4K · 3:4**，交付 **2496 × 3312 像素**。已有视频仍可完全在本地选帧。

## 第一次安装

把下面一段直接发给 Codex。已有旧版也可以用这段升级。

```text
请用 $skill-installer 从 https://github.com/GuaAha/Pose/tree/v1.2.1/skills/pose 安装 Pose。已有 pose 时先安装到临时目录，备份旧版到技能目录之外并保留本地修改，再升级。读取 pose/references/tapnow-setup.md，帮我检查 TapNow MCP，缺失时引导我安装并授权。只做连接和参数检查，不上传素材、不生成图片。
```

1. 打开「插件 / Plugins」，搜索 **TapNow**，安装并连接。浏览器打开后，用自己的 TapNow 账号登录并授权。
2. 返回 Codex，新建对话，发送 `用 $pose 自检 TapNow 的 Seedream 5.5、4K、3:4 和本地导出环境，不上传、不生成。`
3. 如果没有插件入口，按 [TapNow MCP 安装指引](skills/pose/references/tapnow-setup.md) 选择对应站点，在「设置 → MCP 服务器」手动添加。两种方式任选一种。

[手动下载 Pose-v1.2.1.zip](https://github.com/GuaAha/Pose/releases/download/v1.2.1/Pose-v1.2.1.zip) · [安装、升级和常见问题](skills/pose/references/tapnow-setup.md)

## 生成分镜静帧

先附上清晰的正脸锚点，再附动作参考图。需要指定产品时，另附清晰产品图并说明编号。

```text
用 $pose。图 1 锁定身份、发型、服装、配饰和光线。其余图片各自提供动作、视线、道具关系与取景，保持每张参考的景别、人物占比、构图和身体裁切位置。按动作编号各出一张 2496 × 3312 PNG。先报总费用，确认后再生成，只出静帧。
```

**取景按每个动作单独确定。** 优先遵循你本次的明确要求，其次看该动作预设的特殊要求，其余部分严格跟随该张动作参考图。人像锚点决定人物造型和光线，不决定取景。

例如，两张动作参考都是全身照，只有第一张的预设要求头肩近景。第一张就拍头肩，第二张仍保留全身和脚下空间。如果你明确要求第一张也拍全身，两张就都按全身取景。

参考图和生成结果会保存在 TapNow 画布上，项目成员可能看到。生图消耗 Tapies，请核对项目与报价。未连接或模型不可用时，Pose 会提示排查，不会自动切换平台。

## 生成与交付尺寸

| 环节 | 规格 |
| --- | --- |
| TapNow 请求 | `seedream-5.5` · `resolution=4K` · `aspect_ratio=3:4` · 每个动作单独请求一张 |
| 原图 | 独立保留并核对实际像素，生成接口按档位和比例出图 |
| 交付 | 宽 2496 × 高 3312 的 PNG，实际比例 52:69 |

指定像素与严格 3:4 略有差异。标准 3:4 原图等比缩至 2484 × 3312，左右各补 6 像素白边。原图已是交付尺寸时不改大小。脚本拒绝放大低分辨率图或覆盖已有文件。

如需手动导出，在技能目录用 Python 3.11+ 运行以下命令。Windows 可用 `py`，macOS 或 Linux 可用 `python3`。

```sh
python -m pip install "Pillow>=10"
python scripts/finish_still.py originals/A01.jpg final/A01.png
```

## 可选的 10 秒视频与选帧

Seedream 5.5 负责静帧。连续视频需另选可用的 TapNow 视频模型并确认费用。已有视频仅选帧时，无需连接 TapNow，导出保留视频原始像素。

```sh
python -m pip install Pillow av
python scripts/frames.py review casting.mp4 review-01
python scripts/frames.py export casting.mp4 review-01 F0012 F0088 6.25s
```

首次运行使用新目录。打开 `review-01/选帧.html` 选图，将示例中的帧号或时间换成你的选择。导出的原尺寸 PNG 位于 `review-01/selected/`。
