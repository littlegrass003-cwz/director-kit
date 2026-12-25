# 口播导演使用说明 · Windows 与 WorkBuddy

## 从 GitHub 安装

[一条命令安装与客户端说明](https://github.com/littlegrass003-cwz/director-kit#一条命令安装) 包含 Claude Code、ChatGPT 对应的本地 Codex、Grok Build 和 WorkBuddy 的操作方式。通过 Skills CLI 或 Git 安装过的用户可直接打开剪辑端目录，跳到下面的自检环节。需要按客户端设置允许执行本地命令。

## 安装和更新只用一个包

同事只需负责人发出的 `director-auto-editing.zip`。剪辑、声音、花字和封面规则已经放在包内的 `knowledge` 目录。日常仍然调用 `director-auto-editing`。当前项目的修改仅对当片生效，团队规则由负责人审核和发布。

收到新版后，先完成手头的项目。通过客户端的本地更新入口导入新版，或将新 ZIP 解压到新位置并打开新版文件夹。避免同时启用两份同名技能。沿用原有运行环境，先自检，有缺项时再补装。保留项目文件。想核对版本时可说「读取当前 director-auto-editing 的 knowledge/version.json，告诉我版本和加载位置」。只换包不会自动改动剪映已有草稿。

## 第一次使用

**把 director-auto-editing.zip 完整解压到任意盘。** 在 WorkBuddy 中打开同时包含 `SKILL.md`、`scripts`、`references`、`knowledge` 和 `assets` 的文件夹，或通过客户端支持的本地 Skill 入口导入。不要在 ZIP 预览窗口运行。支持 Windows 10/11 x64 和 Apple 芯片 Mac，Windows ARM 和 Intel Mac 暂未适配。

1. 使用支持本地文件读写与命令执行的模式。打开解压后的文件夹即可按下方话术调用。无需手输安装路径。若有多个版本，请明确选择本次使用的文件夹。
2. 将以下消息发给 WorkBuddy。若希望把 Python 和模型也装到别的盘，先在 WorkBuddy 里选好要用的运行环境文件夹，发消息时补一句「把运行环境装到我选的文件夹」。

   > 使用 director-auto-editing。若尚未导入，请读取当前打开文件夹里的 SKILL.md。先告诉我 Skill 和运行环境各在什么位置。我授权你检查并自动安装缺少的 Python、FFmpeg、Whisper small 及依赖，运行本地推理测试并报告结果。暂时不要处理或上传任何视频。

3. 看到 **[READY]** 才算环境通过。若 WorkBuddy 无法执行命令，在解压后的 `scripts` 文件夹双击 **koubo.cmd** 即可启动安装。等出现成功或错误提示后再关闭窗口。若客户端完全不支持本地命令，手动安装也不会让它自动获得剪辑能力。
4. 使用同一个 Windows 用户时，后续直接给素材即可。首次需要联网，建议预留 5 GB 可用空间，另计视频工作空间。脚本会下载并校验 uv，在隔离环境中复用或安装 Python 3.12，安装带 FFmpeg 可执行文件的 imageio-ffmpeg、Whisper、PyTorch CPU 等依赖。Whisper small 权重约 461 MiB，已有且校验通过时会复用。无需手动配 PATH，通常不需要管理员权限或独显。

## 新任务先看文件会放在哪里

选中本地视频后，助手应先在对话里显示本机实际路径。以下用相对位置说明结构。假设原片叫「试拍.mp4」，你选择放在原片旁边。

```text
原片所在文件夹/
  试拍.mp4
  试拍_剪辑/
    工作文件/       转写、抽帧、试听和中间素材
    最终交付/       给剪辑同事的文件夹
      01 内容分析.md
      02 快速搭建/
        1-视频/
        2-封面/
      03 剪映使用说明.html
```

**未指定位置时，助手会先问「放在原片旁边，还是另选存放文件夹？」** 选「另选」后，用文件选择器指明任意盘上的可写文件夹即可。在这里建立「试拍_剪辑」，原片留在原处。若直接指定了全新的最终交付路径，就使用该路径。已有文件夹作为存放位置时会在其下新建项目，不改已有内容。遇到同名项目使用「试拍_剪辑_02」等新名称，并先告知你。

同一任务后续沿用已选位置。只分析时，转写和分析初稿放在工作文件中。确认初剪且完成制作后才生成最终交付，在对话中再次给出可打开或可复制的位置。只需要把 **最终交付** 文件夹给同事。

## 先用 15–30 秒真人说话的短片测试

在 WorkBuddy 中选择本机测试视频，或引用它在本机的位置。需要保留本地素材时避免使用会上传视频的附件入口。

**第一条消息，验证本地转写和内容判断**

> 使用 director-auto-editing，先告诉我选中的原片、工作文件和最终交付会放在哪里。确认存放位置后，检查环境，在本地转写并抽帧。给我前两句原声时间码、核心观点、1–3 个开头、原话与整理稿对比、发布标题与话题、可拆的选题和剪辑建议。受众是小生意经营者，多平台发布，目标是建立信任。不虚构、不美颜、不提亮、不增强清晰度。先不要剪。

核对首句、说话人、时间码和画面。转写是机器初稿，专名、方言和数字需要回听。若片子太短，按实际给出能成立的选项。

**第二条消息，确认后进入初剪**

> 用第一个开头开始剪，保留原声和主轨切点，竖屏 9∶16，目标 60 fps。对白和花字分别可编辑。沿用刚才选定的位置，完成后给我最终交付文件夹和草稿的实际位置。交付前检查草稿包和素材引用，说明哪些在剪映里还没验证。

**第三步，在剪映验收**

打开交付目录中的 `03 剪映使用说明.html`。按图示从剪映专业版首页「…」选择「导入外部剪映草稿」，选择 `02 快速搭建\1-视频` 中的 .otioz。回到首页打开新草稿，检查主轨能分段选择、对白和花字能分别改字、样式和动画可见、封面在 `2-封面`。检查草稿及导出时的帧率、片尾同步和声音。保留 `01 内容分析.md` 供复核。

**能力边界**　[READY] 只证明安装、FFmpeg 音频处理和本地模型推理通过。[TRANSCRIBED] 表示该片已输出转写。剪辑方案和工程制作依赖客户端的模型、命令执行能力和可用素材。deliver.py 只整理已经制作的草稿，不能从一条原片直接生成完整工程。客户端是否会把对话、文本或抽帧发给模型服务取决于其设置，安装和转写脚本本身不上传原片。

## 给执行助手的命令

先从客户端实际加载的 SKILL.md 定位 Skill 根目录，或在用户选中的文件夹及其 director-auto-editing 直接子目录下核对入口。在该目录运行以下命令。不要假定盘符、账户名、桌面或下载目录。若客户端限制工作区，只申请读取 Skill、在运行环境内读写和执行程序所需的权限，首次安装需要联网。试片时另需素材读取权和工作及交付位置的写入权。

以下命令按需分别执行。只检查时用 check，得到安装授权且有缺项时才用 setup。check、plan 与 transcribe 不下载。首次 check 即使报告缺少环境也会打印当前 Skill 与环境位置。Windows 双击无参数 koubo.cmd 等同于 setup。

变量 Source 指向实际选中的主片，Root 是另选的已有父文件夹，OutputDir 是用户明确指定的全新交付路径，WorkDir 取自本次预览。执行前将所用变量赋为实际完整路径，不将示例变量或空值原样传给命令。三个 plan 示例按需选一个。plan 只查看路径，必须把输出转告用户。选择后记住此次路径，转写开始后不为同一任务重新分配编号。

**Windows PowerShell**

```powershell
.\scripts\koubo.cmd check
.\scripts\koubo.cmd setup
.\scripts\koubo.cmd plan "$Source"
.\scripts\koubo.cmd plan "$Source" --root "$Root"
.\scripts\koubo.cmd plan "$Source" --output "$OutputDir"
.\scripts\koubo.cmd transcribe "$Source" (Join-Path $WorkDir '转写')
.\scripts\koubo.cmd ffmpeg -version
.\scripts\koubo.cmd python --version
```

**Apple 芯片 Mac**

```sh
sh scripts/koubo.sh check
sh scripts/koubo.sh setup
sh scripts/koubo.sh plan "$Source"
sh scripts/koubo.sh plan "$Source" --root "$Root"
sh scripts/koubo.sh plan "$Source" --output "$OutputDir"
sh scripts/koubo.sh transcribe "$Source" "$WorkDir/转写"
sh scripts/koubo.sh ffmpeg -version
sh scripts/koubo.sh python --version
```

- 多文件素材以主片为定位依据。多个来源位置、临时附件、只读来源或空间不足时，先请用户选择可写位置。检查可用空间和客户端权限。若位置变化先更新对话里的路径，再继续。
- transcribe 默认识别第一条音轨的中文，在工作文件中创建新的转写子目录，输出带秒数的 transcript.txt 与 transcript.json。重试请换新子目录。只把正式的三项交给 deliver.py 整理，勿提前创建它的目标目录。
- 使用同一入口的 ffmpeg、python 子命令运行私有环境中的程序，例如 `.\scripts\koubo.cmd python scripts\check_cues.py "$WorkDir\cues.json"`。
- 运行环境与项目分开。默认运行环境位于当前用户的本地应用数据目录下的 KouboDirector，Mac 使用用户资源库的 Application Support。另选环境时，执行 check 之前将 KOUBO_HOME 设为所选目录的完整路径，此后每次调用都传入同一值。PowerShell 使用 `$env:KOUBO_HOME = $EnvDir`，Mac 使用 `export KOUBO_HOME="$EnvDir"`，EnvDir 取自用户选择。当前终端的变量只在该会话有效，换电脑后重新定位。不要自动改系统环境变量。

## 首次失败怎么处理

| 现象 | 操作 |
|---|---|
| 找不到脚本或只有文字回复 | 确认完整解压，选择正确的 Skill 根目录，核对 WorkBuddy 本地读写和执行权限。 |
| [MISSING] | 此用户尚无专用环境，执行 setup。安装时不要同时开两个窗口。 |
| 下载 uv、Python 或依赖失败 | 检查 PyPI、files.pythonhosted.org、GitHub 及其发布文件的访问限制。若仅 Python 下载被拦，可从 python.org 安装 64 位 Python 3.12 再重试。不要关闭证书或系统防护。 |
| Whisper 模型下载失败 | 检查 openaipublic.azureedge.net 和 openaipublic.blob.core.windows.net。也可将可信的 small.pt 复制到 当前运行环境下的 `models/small.pt` 再执行 setup，脚本会检查 SHA-256。 |
| 提示 VCRUNTIME、MSVCP 或 torch DLL 加载失败 | 在微软官网检查 Visual C++ 2015–2022 x64 运行库，确认系统架构和安全策略。需要管理员权限时联系设备管理人员。 |
| 已能转写，无法导入剪映 | 检查客户端是否能制作工程，导入入口是否带「外部」，以及剪映版本是否支持。保留首条错误和失败阶段，勿用 SRT 冒充可编辑样式。 |

安装失败后保留首条报错、系统架构和失败步骤，在修复原因后再试。分享日志前遮住用户名、敏感路径和私人内容。
