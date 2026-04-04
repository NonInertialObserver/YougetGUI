# YougetGUI
![Latest Release](https://img.shields.io/github/v/release/NonInertialObserver/YougetGUI?color=76bad9"href="https://github.com/NonInertialObserver/YougetGUI/releases/latest")
![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python)
![GitHub License](https://img.shields.io/github/license/NonInertialObserver/YougetGUI)
<!-----
![GitHub last commit](https://img.shields.io/github/last-commit/NonInertialObserver/YougetGUI)
![GitHub Size](https://img.shields.io/github/repo-size/NonInertialObserver/YougetGUI)
![GitHub commit activity](https://img.shields.io/github/commit-activity/t/NonInertialObserver/YougetGUI)
----->
![GitHub Downloads (all assets, all releases)](https://img.shields.io/github/downloads/NonInertialObserver/YougetGUI/total)

YougetGUI 是一个基于 Tkinter 的 [you-get](https://github.com/soimort/you-get) 图形界面工具，目标是用更直观的方式完成视频下载。


## 功能概览

- 图形化输入视频链接并触发下载
- 实时显示下载进度（百分比、速度、分片信息）
- 下载目录可配置
- 支持常用下载选项（字幕、合并片段、m3u8、强制下载、跳过已存在、自动重命名等）
- 支持代理配置（HTTP / Socks5，含可选登录信息）
- 下载异常提示弹窗，并记录日志到项目根目录 `.log`

## 环境要求
最低
- Python 3.8+
- Windows 7 and above
  
推荐
- Python 3.11+
- Windows 10 and above

## 安装

1. 使用预编译版本(适用Windows, 推荐)
前往[最新的发行版地址](https://github.com/NonInertialObserver/YougetGUI/releases/latest)

2. 对于尚未支持的操作

```bash
git clone https://github.com/NonInertialObserver/YougetGUI.git
cd YougetGUI
```

2. 创建虚拟环境（可选但推荐）

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

macOS / Linux:

```bash
source .venv/bin/activate
```

3. 安装依赖

```bash
pip install -r requirements.txt
```

## 启动

```bash
python main.py
```

启动后可在主窗口输入 URL，点击“下载”开始任务。

## 日志与排障

- 启动后会在项目根目录生成（或覆盖）`.log`
- 下载失败时会弹出错误信息，建议同时检查 `.log`
- 常见问题：
	- 无法合并视频/音频：请确认 FFmpeg 已安装且可在命令行直接调用
	- 某些站点失败：可能是站点策略变化，可尝试更新 you-get 版本
	- 代理不生效：检查代理类型、地址和登录字段是否填写正确

## 已知状态（初版）

- 项目处于早期 Beta 阶段
- 当前以单任务下载流程为主
- 部分设置页预留功能（主题、批量下载、通知等）尚未完整启用

## 开发

如需贡献代码，欢迎提交 Issue 或 Pull Request。

## 许可证

本项目采用 [GPL-3.0 License](https://www.gnu.org/licenses/gpl-3.0.txt)
![GPLv3-logo](https://www.gnu.org/graphics/gplv3-with-text-136x68.png)