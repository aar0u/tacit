<!--
SPDX-FileCopyrightText: 2015 - 2024 Rime community

SPDX-License-Identifier: GPL-3.0-or-later
-->

# Tacit

注重隐私的安卓拼音输入法，从 [Trime（同文）](https://github.com/osfans/trime) 分叉而来，基于 [RIME](https://rime.im) 引擎。

[English](README.md) | 简体中文

[![License: GPL v3](https://img.shields.io/badge/License-GPL%20v3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)

## 功能

- **只做拼音：** 使用[雾凇拼音](https://github.com/iDvel/rime-ice)词库，不含五笔等形码方案。
- **不联网：** 应用不声明 `INTERNET` 权限，由 Android 系统阻止它（包括原生库）的一切网络访问。
- **注重隐私：** 无统计上报，无云功能，不备份应用数据（`allowBackup=false`）。唯一的敏感权限是语音输入用的 `RECORD_AUDIO`。
- **离线语音输入：** 内置在键盘里，使用 sherpa-onnx、X-ASR 和 Silero VAD。
- **六套配色：** 薰衣草紫、柔和蓝、纯黑、薄荷绿、樱花粉、奶油米，每套带深色版（快捷菜单：配色、深色模式）。
- **编辑工具：** 光标与选择键盘、剪贴板、单手模式（符号键盘上长按逗号或问号键）。

首次安装后，Rime 需要几分钟部署词库，期间工具栏会显示提示。

## 切换方案

长按键盘底部的「中 / EN」，或点工具栏左侧的九宫格 →「方案」。Tacit 默认禁用 Rime 原版方案选单的快捷键，以免选单拦住正常输入。如果你已有自定义的 `default.custom.yaml`，可在原有的 `patch:` 下添加 `"switcher/hotkeys": []`，然后重新部署。

## 语音输入

两种用法：

- 按住空格键说话，松手后停顿一下就会出字。
- 点底行的麦克风键（录音时亮起）开始，再点一次停止。

第一次使用时，键盘会请求麦克风权限。文字在停顿之后出现，不是边说边出。

首次使用需要加载模型，可能要等几秒到十几秒。之后模型留在内存里（约半个 GB），可以立刻录音，直到系统回收内存。

## 下载

CI 在 [`rolling`](../../releases/tag/rolling) 发布已签名的 arm64-v8a 发布版 APK，自动递增补丁版本号和 Android `versionCode`。后续使用同一密钥签名的版本可覆盖安装。如果旧调试版使用不同签名，请先备份 Rime 数据，再卸载旧版。

## 构建

需要 JDK 25、带 CMake 4.1.2 和对应 NDK 的 Android SDK、Python 3 和 `onnxruntime` 包。

```sh
git clone --recursive https://github.com/aar0u/tacit.git
cd tacit
python3 script/fetch_voice_models.py
make debug
```

语音模型约 175 MB，不放进 git。脚本负责下载、校验 SHA-256 并预优化编码器。

正式版签名读取 `keystore.properties`（`storePassword`、`keyPassword`、`keyAlias`、`storeFile`），执行 `make release`。

## 与 Trime 上游同步

```sh
script/sync-upstream.sh v3.3.14
```

脚本会拉取 `upstream`（osfans/trime）、启用 `ours` 合并驱动，再合并指定的 tag。`README*.md` 和 `.github/workflows/*` 始终保留本项目的版本。GitHub 网页上的 "Sync fork" 按钮不支持合并驱动，请用脚本，不要用按钮。

`app/build.gradle.kts`（`applicationId`、版本号）和应用名字符串可能需要手动解决小冲突。

## 致谢与许可

Tacit 是 osfans 及贡献者的 [Trime](https://github.com/osfans/trime) 的分叉，与原项目一样使用 GPL-3.0-or-later 许可。使用 [librime](https://github.com/rime/librime) 等库，完整列表见上游 README。
