# 在 Codex 里安装 Pose 并连接 TapNow

Pose 提供分镜流程，TapNow MCP 负责生图。已有 Pose 可直接做第 2 步。只在本地从已有视频选帧时可跳过 TapNow。

## 1. 安装或升级 Pose

把下面这段发给 Codex。若首次安装后当前对话还找不到 `$pose`，重启 Codex 并新建对话。

```text
请用 $skill-installer 从 https://github.com/GuaAha/Pose/tree/v1.2.1/skills/pose 安装 Pose。已有 pose 时先安装到临时目录，备份旧版到技能目录之外并保留本地修改，再升级。读取 pose/references/tapnow-setup.md，帮我检查 TapNow MCP，缺失时引导我安装并授权。只做连接和参数检查，不上传素材、不生成图片。
```

手动安装可下载 [Pose-v1.2.1.zip](https://github.com/GuaAha/Pose/releases/download/v1.2.1/Pose-v1.2.1.zip)，把解压出的 `pose` 文件夹放到 `$CODEX_HOME/skills/`，默认应能找到 `~/.codex/skills/pose/SKILL.md`。使用旧版 `sticker-headshots` 的用户改用 `$pose` 调用，确认新版可用后再将旧版移出技能目录。

## 2. 连接 TapNow，任选一种方式

先让 Codex 查找 TapNow 的 `list_models`。若能查到 Seedream 5.5 且生图、上传和查询结果工具可用，就直接做第 3 步。已经连接的用户无需再添加同名服务器。

### 方式一 · 官方插件

打开桌面端的「插件 / Plugins」，搜索 **TapNow**，核对开发者为 **Tamar AI Inc.**，点击安装或加号，再点击连接。用自己的 TapNow 账号在浏览器里登录、授权，返回 Codex 新建对话。Codex CLI 可通过 `/plugins` 搜索。参见 [OpenAI 插件说明](https://developers.openai.com/codex/plugins/)。

### 方式二 · 手动配置 MCP

如果找不到插件，先看平时登录 TapNow 的网址，按 [TapNow 官方连接说明](https://docs.tapnow.ai/zh/docs/mcp/add-a-custom-connector) 选一行。技能元数据使用 .ai 地址。使用其他站点时请核对实际连接，避免登录到不同账户。

| 你登录的网站 | 复制这个服务器 URL |
| --- | --- |
| `app.tapnow.ai` | `https://mcp.tapnow.ai/api/agent-gateway/mcp/general/mcp` |
| `app.tapnow.media` 或 `app.tapnow.tv` | `https://mcp.tapnow.media/api/agent-gateway/mcp/general/mcp` |

1. 在 Codex 打开「设置 → MCP 服务器 → 添加服务器」，名称填 `tapnow`，类型选 **Streamable HTTP**。
2. 粘贴表中对应 URL，保存并启用。点击「Authenticate / 认证」，由本人在浏览器完成 TapNow 授权。无需把密码、验证码、令牌或回调链接发到聊天里。
3. 回到 Codex，新建对话，输入 `/mcp` 查看连接。若只有命令行，下面是 .ai 用户的等效操作。.media 或 .tv 用户先把 URL 换成表中第二行。已在添加时完成授权可跳过 login。

```sh
codex mcp add tapnow --url https://mcp.tapnow.ai/api/agent-gateway/mcp/general/mcp
codex mcp login tapnow
codex mcp list
```

入口与命令见 [Codex MCP 说明](https://developers.openai.com/codex/mcp/)。如果工作区限制第三方连接，请联系管理员启用。已有同名服务器时检查地址和登录状态，不覆盖其他服务配置。

## 3. 验收连接和本地环境

在新对话里粘贴以下内容。

```text
用 $pose 自检。仅调用 TapNow list_models(model="seedream-5.5")，核对 4K、3:4 和参考图能力，检查 upload_image、create_image、get_production_result 是否可用。检查 Python 3.11+、Pillow 和 scripts/finish_still.py。逐项列出结果和缺失项。不要上传、生成或扣费。
```

若工具名带前缀，以 TapNow 服务下的实际名称为准。连接成功但缺少模型时，核对站点、账号和模型权限，优先尝试官方插件。若显示未认证，重新授权并新开对话。若工具被禁用，先在设置中启用。不要换模型做测试。

本地输出 PNG 使用 Python 3.11+ 和 Pillow 10+。在同一 Python 环境中运行 `python -m pip install "Pillow>=10"`。Windows 可将 `python` 换成 `py`，macOS 或 Linux 可换成 `python3`。本地视频选帧才需另装 `av`。

## 4. 第一次出图

附一张正脸锚点和一张动作图，发送以下内容。

```text
用 $pose，图 1 锁定身份、发型、服装和光线。跟随图 2 的动作、景别、人物占比、构图和身体裁切位置，不复制图 2 的人物造型或灯光。用 TapNow 的 Seedream 5.5，4K、3:4，交付 2496 × 3312 PNG。先告诉我参考图会保存到哪里和预计费用，等我确认后再生成一张。
```

生成会消耗 Tapies。参考图和输出会保存到 TapNow 画布，项目成员可能看见。请使用有权上传的图片并确认项目可见范围。
