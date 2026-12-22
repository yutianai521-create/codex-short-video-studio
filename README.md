# Codex Short Video Studio

用 Codex 制作短视频，从拆解参考片、写分镜到制作 UI 动效和导出 MP4。适合真人开场接产品录屏、口播讲解、作品展示和剧情短片。

**第一次使用**，先用下方提示词安装并生成两条无声样片。无需准备真人素材、音乐或第三方生成服务账号。

![示例视频四个画面，依次为开场、聊天图片、回复和片尾](preview.jpg)

## 复制到 Codex 安装

在能运行本地命令的 Codex 中打开一个可写的项目目录，发送以下内容。安装目标是仓库中的 `short-video-studio` 子目录。

```text
请使用 $skill-installer 安装公开技能 https://github.com/yutianai521-create/codex-short-video-studio/tree/main/short-video-studio
若已有同名技能，请先核对来源和版本，不要直接覆盖。
安装后请直接读取已安装的 SKILL.md，检查 Python 3.10+，在当前项目使用独立虚拟环境安装 requirements.txt 里的依赖。
运行 scripts/demo.py 和 scripts/render.py，在新目录生成示例，完整解码检查 main.mp4 和 with-cta.mp4，确认分别为 6 秒和 7 秒。给我两个文件的路径和下一次调用方式。
```

安装后，在新会话输入 `$short-video-studio` 加制作要求。若技能未显示，重启 Codex 再试。也可以[下载 ZIP](https://github.com/yutianai521-create/codex-short-video-studio/archive/refs/heads/main.zip)，解压后按[本地使用说明](先读我.md)运行。

## 用自己的素材做第一条

把文件放到当前项目的 `media/`，将下面的文件名和需求替换成自己的。没有某类素材时，说明希望跳过还是需要 Codex 准备。

```text
使用 $short-video-studio 做一条 15 秒的 9:16 英文产品演示。
media/reference.mp4 只参考节奏，开场用 media/hook.mp4，产品界面按 media/screens/ 里的截图制作。
先展示问题，再演示操作，最后让观众看清结果。给关键操作加一次箭头引导。
配乐用 media/music.mp3，片尾用 media/cta.mp4。带片尾和不带片尾两版都保持 15 秒。
直接交付两条 MP4 和可修改的工程，列出还没有核验的项目。
```

## 工具能做什么

| 组件 | 用途 |
| --- | --- |
| [技能说明](short-video-studio/SKILL.md) | 指导 Codex 根据具体素材选流程、写定制代码和检查结果 |
| [通用 SOP](short-video-studio/references/workflow.md) | 分镜、拍摄、界面还原、字幕、配乐、交付清单 |
| [demo.py](short-video-studio/scripts/demo.py) | 生成原创开场、聊天动效、片尾和示例时间线 |
| [render.py](short-video-studio/scripts/render.py) | 按 JSON 拼接视频，可加背景音乐和片尾，导出 MP4 |

**声音与时长**　基础脚本会丢弃原片同期声，未配置音乐时输出无声视频。需要保留对白时，请明确要求 Codex 单独混音。基础脚本会追加片尾时长，固定总长需要另排时间线。字幕、音乐卡点和具体产品 UI 由 Codex 按任务制作。

## 手动试跑

需要 Python 3.10+ 和可安装 Pillow、imageio-ffmpeg 的环境。以下命令在仓库根目录、已激活的虚拟环境中执行。

```bash
python -m pip install -r short-video-studio/requirements.txt
python short-video-studio/scripts/demo.py outputs/demo
python short-video-studio/scripts/render.py outputs/demo/edit.json
```

打开 `outputs/demo/main.mp4` 和 `outputs/demo/with-cta.mp4`。再试一次请换新目录，避免覆盖已有成片。编辑 `edit.json` 时，素材路径相对于该文件。

## 隐私和许可

仓库不附带客户素材、音乐、账号或外部视频生成权限。请使用有权使用的素材，上传前检查画面和工程中的个人信息。模拟界面请标明演示性质。

本项目采用 [MIT 许可证](LICENSE)。第三方依赖和自行加入的素材按各自许可使用。
