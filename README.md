# DirectorKit · 剪辑导演工具箱

**把剪辑师的判断写成可以复用、可以验证的规则。**

同一句「我还是想试试」，放在开头可能制造悬念，接在一段沉默之后却可能是整条片子的转折。DirectorKit 让 AI 助手先看懂说话人为什么停顿，再决定要不要切镜头、加花字或让音乐退下去。

DirectorKit 是面向中文口播、访谈和知识解说的开源 AI 剪辑工具箱。支持本地语音转写、带时间码的剪辑方案和可编辑的剪映草稿交付。欢迎一起贡献剪辑节奏、动态花字、音效与封面的实战经验。

[一条命令安装](#一条命令安装) · [客户端支持](#客户端支持) · [剪映导入图解](#剪映导入图解) · [投稿素材](https://github.com/littlegrass003-cwz/director-kit/issues/new?template=reference.yml) · [贡献剪法](https://github.com/littlegrass003-cwz/director-kit/issues/new?template=editing-rule.md) · [MIT](LICENSE)

## 一条命令安装

在终端运行，安装 **剪辑端 + 内置知识库**。需要 Node.js 22.20+ 和 Git。命令使用 [Skills CLI](https://github.com/vercel-labs/skills) 安装到当前用户，指定 Claude Code、Codex 和 Grok Build。WorkBuddy 可直接打开下方所列的同一份技能目录。

```sh
npx -y skills@1.9.1 add littlegrass003-cwz/director-kit --skill director-auto-editing -a claude-code codex grok -g -y
```

命令会跳过安装确认。请先检查来源，备份自行改过的同名技能。只用一个客户端时，可将 `-a` 后的三个名称缩减为一个。安装后新开会话。**这一步安装 Skill 文件**，首次处理视频时按[环境自检](#环境自检)提示安装 Python、FFmpeg 和 Whisper。

<details>
<summary>一起安装剪辑端和学习端</summary>

维护者、贡献者希望整理素材和起草剪辑规则时，可直接选这条命令。

```sh
npx -y skills@1.9.1 add littlegrass003-cwz/director-kit --skill director-auto-editing director-auto-learning -a claude-code codex grok -g -y
```

</details>

### 客户端支持

| 使用入口 | 如何调用 | 适用范围 |
| --- | --- | --- |
| Claude · Claude Code | 新会话输入 `/director-auto-editing`，或按名称要求使用 | 本地文件与终端已授权时，可执行脚本 |
| ChatGPT · OpenAI Codex | 在本地 Codex 中输入 `$director-auto-editing` | 通过 Codex 执行本地任务，可使用符合条件的 ChatGPT 账号登录 |
| Grok · Grok Build | 新会话按名称调用 `director-auto-editing`，必要时指定技能目录 | Skills CLI 提供 `grok` 目标，完整剪辑流程待实机验证 |
| WorkBuddy | 打开下方的技能目录，发送「请读取当前文件夹的 SKILL.md 并执行环境自检」 | 使用可执行本机命令的模式，支持直接指定文件夹或按客户端版本导入 |

Skills CLI 的共享技能目录在 Windows 为 `%USERPROFILE%\.agents\skills\director-auto-editing`，在 Mac 为 `~/.agents/skills/director-auto-editing`。若客户端未自动发现技能，手动打开该目录。WorkBuddy 这里使用本地目录方式。

**普通 Claude、ChatGPT 和 Grok 网页对话**可以依据提供的文稿或截图讨论选题、剪法和封面。运行本机命令、读取本地视频与交付草稿需要额外的本地执行能力。安装命令不会安装 AI 客户端、购买模型服务或授予目录访问权。

### WorkBuddy 快速安装（含视频环境）

**直接发给 WorkBuddy 的一句话**（需要支持本地命令的模式）

> 请从 https://github.com/littlegrass003-cwz/director-kit.git 安装 DirectorKit。先让我选存放位置，在新目录中下载并检查源码，按 director-auto-editing/SKILL.md 的步骤执行自检。我授权安装缺少的 Python、FFmpeg 和 Whisper，完成后报告 [READY] 状态和技能位置，先不处理视频。

**也可以自己运行终端命令**

不使用 Node.js 时，以下方式只需预装 Git。在希望存放项目的位置打开终端，按系统**任选一条**。命令会克隆完整仓库并运行剪辑端的安装和自检脚本。首次下载模型约 461 MiB，建议预留 5 GB 环境空间。已有同名文件夹时请直接按[环境自检](#环境自检)操作。

**Windows 10/11 x64 · PowerShell**

```powershell
git clone --depth 1 https://github.com/littlegrass003-cwz/director-kit.git director-kit; if ($LASTEXITCODE -eq 0) { & ".\director-kit\director-auto-editing\scripts\koubo.cmd" setup }
```

**Apple 芯片 Mac · 终端**

```sh
git clone --depth 1 https://github.com/littlegrass003-cwz/director-kit.git director-kit && sh director-kit/director-auto-editing/scripts/koubo.sh setup
```

看到 `[READY]` 后，在 WorkBuddy 打开刚创建的 `director-kit/director-auto-editing` 文件夹。需要学习端时打开旁边的 `director-auto-learning`。

没有 Git 或 Node.js 也可以[下载完整源码 ZIP](https://github.com/littlegrass003-cwz/director-kit/archive/refs/heads/main.zip)，完整解压后选择需要的 Skill 子目录。

## 两个 Skill，一份知识库

| 我想做什么 | 从这里开始 | 当前能力 |
| --- | --- | --- |
| 分析原片，交给剪辑同事 | [director-auto-editing](director-auto-editing/SKILL.md) | 环境自检、项目位置预览、Whisper 中文转写、剪辑指导、动效事件检查、已制作草稿的检查与交付整理 |
| 整理参考，提出改进 | [director-auto-learning](director-auto-learning/SKILL.md) | 从本地文本批量提取链接、增量去重、维护待分析队列，引导助手依据可见素材起草规则提案 |
| 查阅或改进现有方法 | [knowledge](director-auto-editing/knowledge/) | 剪辑与声音、动效事件、封面与人物画面。知识库随剪辑端发行 |

日常剪辑只需安装 **director-auto-editing**。学习工具和原始参考资料不进入剪辑发行包。任何人都可以贡献方案，由维护者审核后合并。团队成员可按当片需要调整剪法，调整不会自动写回公共规则。

## 快速开始

### 其他安装方式

- **拿到团队发行包**　将 `director-auto-editing.zip` 解压到任意盘，或通过支持本地 Skill 的客户端导入。
- **从 GitHub 下载源码**　解压后单独打开 `director-auto-editing/`，确认能看到 `SKILL.md`、`scripts/`、`knowledge/`、`assets/` 和 `references/`。整个仓库包含两个 Skill，导入时选择需要的子目录。

使用支持读取本地文件和执行命令的 AI 客户端，例如 WorkBuddy 或 Codex。仅需查看剪辑经验时，直接阅读知识库即可。首装支持 Windows 10/11 x64 与 Apple 芯片 Mac。建议预留 5 GB 环境空间，视频工作文件另计。

### 环境自检

在客户端打开剪辑端目录，发送下面的消息。

> 使用 director-auto-editing。先告诉我技能和运行环境的位置，检查 Python、FFmpeg 和 Whisper small。我同意在当前用户目录安装缺少的依赖并运行本地推理测试。先不要处理视频。

也可以在剪辑端目录执行对应命令。首次安装需要联网。看到 `[READY]` 表示环境和本地推理通过。

| 平台 | 安装或补齐依赖 | 仅自检 |
| --- | --- | --- |
| Windows PowerShell | `.\scripts\koubo.cmd setup` | `.\scripts\koubo.cmd check` |
| Apple 芯片 Mac | `sh scripts/koubo.sh setup` | `sh scripts/koubo.sh check` |

安装器会下载 uv、必要的 Python 运行时、FFmpeg、PyTorch 和 Whisper 等依赖。安装前请审阅脚本并确认来源。[安装说明与常见问题](director-auto-editing/references/workbuddy.md)

### 拿一段短片试剪

先在客户端选中一段有清晰对白的本地视频。

> 使用 director-auto-editing。先告诉我原片、工作文件和最终交付的位置。确认后请看画面、听原声，给出核心观点、带时间码的开头候选、原话与整理稿对照、发布文案和剪辑建议。等我选择后再剪。

确认方案后继续。

> 用第一个开头，保留转折前的停顿。竖屏 9∶16，目标 60 fps，不美颜、不提亮。保留分段主轨、可编辑对白和花字。沿用上一步的位置，告诉我哪些效果还需在剪映复核。

## 剪映导入图解

**只需导入一个文件。** 打开 `最终交付 → 02 快速搭建 → 1-视频`，找到扩展名为 `.otioz` 的剪映外部草稿包。保留压缩包原样，无需解压或单独导入字幕。

<img src="docs/images/delivery.png" width="548" alt="交付目录包含内容分析、快速搭建和剪映使用说明，红框标出了 1-视频 中的 .otioz 外部草稿">

### 第一步　打开外部草稿入口

在剪映专业版电脑端首页，点击草稿列表右上角的 **「…」**，选择黄框里的 **「导入外部剪映草稿」**。注意菜单中相邻的两个选项，选带「外部」的那一项。

<img src="docs/images/import-menu.png" width="310" alt="剪映草稿列表右上角更多菜单，黄框标出导入外部剪映草稿">

### 第二步　选择 .otioz 文件

在文件选择窗口中选中本片的草稿包，点击「打开」。下图红框标出的是示例文件，片名以实际交付为准。

<img src="docs/images/choose-otioz.png" width="420" alt="红框内为选中的 .otioz 文件">

### 第三步　打开新草稿，逐条修改

回到首页「全部」，按片名和导入时间找到新项目。打开后选中时间线上的对白或花字，在「文本」面板修改字句、字体和字号。主轨可以按剪点逐段调整。

<img src="docs/images/open-draft.png" width="360" alt="红框标出新导入的草稿，人物缩略图已打码">

**导出前**，检查花字动画、音效和片尾口型。若目标为 60 fps，请同时核对草稿和导出帧率。封面从 `02 快速搭建 → 2-封面` 选取。随片交付的 `03 剪映使用说明.html` 内嵌以上三张操作截图，可以离线打开。不同版本的菜单和字体资源可能有差异。

**当前边界**　这是给 AI 助手使用的工作流程和工具集。方案判断、选段、具体效果和工程制作需要客户端具备相应能力。仓库中的 `deliver.py` 检查并整理已经制作好的 .otioz，不会单独将原片生成草稿。环境自检通过也不代表剪映兼容性已经验证。

## 人人都可以投稿

**[投稿素材](https://github.com/littlegrass003-cwz/director-kit/issues/new?template=reference.yml)**　·　**[分享剪辑经验或反例](https://github.com/littlegrass003-cwz/director-kit/issues/new?template=editing-rule.md)**　·　[浏览社区投稿](https://github.com/littlegrass003-cwz/director-kit/issues?q=is%3Aissue%20%22%E7%B4%A0%E6%9D%90%E6%8A%95%E7%A8%BF%22%20in%3Atitle)

不用写代码。给出公开链接、时间段和你观察到的一个细节，其他创作者就能跟着看。也欢迎提交有权公开的自制片段、截图和纯文字示例。

> **举例**　00:08–00:13，讲到第二个价格时，第一个数字留在画面上，第二个数字跟敲击声一起出现。这样能让观众少回看一次吗？

投稿会公开出现在 Issues。维护者核对素材授权和实际片段，贡献者用学习端提出剪辑建议，再通过 PR 讨论和测试。经审核合并的规则才会随新版剪辑包分发。**投稿不会自动进入知识库，也不会触发自动下载。** 第三方作品仅贴公开原始链接。请勿上传私人聊天、客户原片或未授权的音乐和视频。[查看投稿与审核流程](CONTRIBUTING.md#素材投稿与审核)

## 从参考到规则

例如，看到一条访谈在回答前停了半秒，可以先问「这段停顿让观众看到了犹豫，还是只留下了等提词的空白？」记录原话、动作和时间码，再试剪一个保留停顿的版本和一个删掉停顿的版本。能说明何时有效、何时会误导，就是一条值得贡献的经验。

学习端可以单独使用。以下命令在仓库根目录执行，使用 Python 3.9+ 标准库。将路径替换为自己的本地文件，私人资料建议存放在仓库外。

```sh
python director-auto-learning/scripts/collect.py --queue "../我的参考/queue.json" "../我的参考/收藏.txt"
```

支持 UTF-8 TXT、Markdown、CSV 和文件夹。重复使用同一队列会跳过相同网址，保留既有状态。不同短链即使指向同一视频也可能分别入队。脚本不访问链接或下载视频。自动抓取平台视频、批量声画分析与自动发布尚未实现。

> 使用 director-auto-learning。只分析我提供且你能实际查看的片段，重点看重音、文字入场和声音的配合。把有证据的观察整理成候选规则，标出反例和验证方法，先交给我审核。

## 欢迎一起更新知识库

**欢迎剪辑师、创作者和开发者把反复用过的好方法写进来。** 不会写代码也可以在 Issues 里描述一个剪辑难题、一段容易误剪的对话，或一个现有规则失效的反例。

| 想贡献的内容 | 修改位置 |
| --- | --- |
| 开头、节奏、补镜、情绪、音乐与音效 | [剪辑判断与声音设计](director-auto-editing/knowledge/direction.md) |
| 花字、关键帧、数字强调与声画同步 | [动效事件约定](director-auto-editing/knowledge/events.md) |
| 封面、字体、背景与人物画面 | [封面与真人画面](director-auto-editing/knowledge/cover-portrait.md) |

每次建议尽量写清 **什么情况下用、具体怎么做、什么时候别用、如何知道有效**。参考 [贡献指南与示例](CONTRIBUTING.md)，提交 Issue 或 Pull Request。维护者合并、更新知识库版本后，在仓库根目录运行 `python package.py`，即可生成内置知识库的 `dist/director-auto-editing.zip`。脚本只在本地打包，不会自动上传。

## 隐私与许可

本地转写、链接整理脚本不会上传原片。AI 客户端可能按其设置将文本、画面等发送给模型服务。处理客户素材前请确认使用权限和客户端的数据设置。不要提交私人链接、聊天记录、真实项目文件、模型权重或无授权的字体、音乐和视频。

项目原创代码和文档采用 [MIT 许可证](LICENSE)。外部依赖、模型权重与素材遵循各自的许可。DirectorKit 是独立社区项目，与剪映、WorkBuddy 等产品无官方隶属关系。
