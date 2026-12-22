# Codex Short Video Studio

通用短视频制作技能。包含中文制作 SOP、界面动效示例、视频拼接和背景音乐工具。适用于 Windows、macOS 或 Linux 上有本地命令执行能力的 Codex 环境。需要 Python 3.10+。私有仓库需先获得读取权限。

## 复制到 Codex

```text
请使用 $skill-installer 安装私有仓库 https://github.com/yutianai521-create/codex-short-video-studio/tree/main/short-video-studio 中的 short-video-studio 技能。优先使用我本机已有的 GitHub 授权。若无权限，提示我用自己的账号接受邀请或登录，不要让我在聊天中发送令牌。已有同名技能时不要覆盖，先核对版本。
安装后读取技能的 SKILL.md，在当前项目建立独立 Python 虚拟环境，安装 requirements.txt 中的依赖，运行 demo.py 和 render.py，输出到新的测试目录。检查两个 MP4 能否完整解码、时长是否分别为 6 秒和 7 秒，给我文件链接和下一步调用方式。
```

安装后可在新会话里输入 `$short-video-studio` 并附上制作要求。若只想在单个项目中使用，下载 ZIP 解压后用 Codex 打开包含 AGENTS.md 的目录，参见[本地使用说明](先读我.md)。

## 能力范围

- [制作流程](short-video-studio/references/workflow.md)包括任务单、分镜、UI 还原、剪辑与验收。
- 示例输出是无声演示。基础合成脚本按时间线拼接，可添加 BGM 或尾片，不保留输入视频的同期声。对白、字幕及定制 UI 交由 Codex 按项目另行处理。
- 不附带真实客户素材、账号、音乐或外部视频生成权限。实际制作请提供相应素材。
