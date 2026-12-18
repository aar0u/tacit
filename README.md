<!--
SPDX-FileCopyrightText: 2015 - 2024 Rime community

SPDX-License-Identifier: GPL-3.0-or-later
-->

# Tacit

A private Pinyin input method for Android, forked from [Trime](https://github.com/osfans/trime) and built on the [RIME](https://rime.im) engine.

English | [简体中文](README_sc.md)

[![License: GPL v3](https://img.shields.io/badge/License-GPL%20v3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)

## Features

- **Pinyin only:** uses the [rime-ice](https://github.com/iDvel/rime-ice) dictionary, with no Wubi or other shape-based schemes.
- **No network access:** the app declares no `INTERNET` permission, so Android blocks all network traffic from it, including from native libraries.
- **Private by design:** no telemetry, no cloud features, no backup of app data (`allowBackup=false`). The only sensitive permission is `RECORD_AUDIO`, used for voice input.
- **Offline voice input:** built into the keyboard, using sherpa-onnx, X-ASR and Silero VAD.
- **Six palettes:** lavender, blue, black, mint, sakura and cream, each with a dark variant (quick menu: Colors, Dark mode).
- **Editing tools:** cursor and selection keyboard, clipboard, and one-hand mode (long press the comma or question mark key on the symbols keyboard).

After the first install, Rime takes a few minutes to deploy the dictionary. The toolbar shows a notice until it finishes.

## Voice input

There are two ways to use it:

- Hold the space bar and speak. The text is typed after you let go and pause.
- Tap the microphone key (bottom row, lit while recording) to start, and tap again to stop.

The keyboard asks for the microphone permission the first time. Text appears after you pause, not while you speak.

The first use loads the model, which can take several seconds. The model then stays in memory (about half a gigabyte) so recording starts at once, until Android asks for the memory back.

## Download

CI publishes a signed arm64-v8a release APK at [`rolling`](../../releases/tag/rolling), incrementing the patch version and Android `versionCode` automatically. Future builds signed with the same key can update in place. When switching from a debug build signed with a different key, back up your Rime data before uninstalling the old build.

## Build

Requirements: JDK 25, Android SDK with CMake 4.1.2 and the NDK version used by the build, Python 3 with the `onnxruntime` package.

```sh
git clone --recursive https://github.com/aar0u/tacit.git
cd tacit
python3 script/fetch_voice_models.py
make debug
```

The voice models (about 175 MB) are not in git. The script downloads them, checks SHA-256 hashes and pre-optimizes the encoder.

Release signing reads `keystore.properties` (`storePassword`, `keyPassword`, `keyAlias`, `storeFile`); run `make release`.

## Staying in sync with Trime

```sh
script/sync-upstream.sh v3.3.14
```

The script fetches `upstream` (osfans/trime), enables the `ours` merge driver, and merges the given tag. `README*.md` and `.github/workflows/*` always keep this fork's version. GitHub's "Sync fork" button ignores merge drivers, so use the script instead of the button.

Expect small manual conflicts in `app/build.gradle.kts` (`applicationId`, version) and the app name strings.

## Credits and license

Tacit is a fork of [Trime](https://github.com/osfans/trime) by osfans and contributors, and is licensed under GPL-3.0-or-later like the original. It uses [librime](https://github.com/rime/librime) and other libraries listed in the upstream README.
