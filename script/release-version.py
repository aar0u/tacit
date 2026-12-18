# SPDX-FileCopyrightText: 2026 Rime community
# SPDX-License-Identifier: GPL-3.0-or-later

import json
import re
import sys
from pathlib import Path

VERSION = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")
CODE_LINE = re.compile(r"^APK versionCode: ([0-9]+)$", re.MULTILINE)


def version_tuple(version):
    match = VERSION.fullmatch(version)
    if not match:
        raise SystemExit("Expected a numeric major.minor.patch APK version")
    return tuple(map(int, match.groups()))


def allocate(base, base_code, release):
    major, minor, patch = base
    code = base_code + 1
    state = "new"
    if release:
        title = release["name"]
        if isinstance(title, str) and title.startswith("Tacit v"):
            state = "versioned"
            previous = version_tuple(title.removeprefix("Tacit v"))
            previous_code = CODE_LINE.search(release.get("body") or "")
            if not previous_code:
                raise SystemExit("Missing APK versionCode in the rolling release notes")
            if (major, minor) < previous[:2]:
                raise SystemExit("The base version is older than the rolling release line")
            if (major, minor) == previous[:2]:
                patch = max(patch, previous[2] + 1)
            code = max(code, int(previous_code[1]) + 1)
        else:
            raise SystemExit("Unexpected rolling release title")
    else:
        patch += 1
    if not 1 <= base_code < code <= 2_100_000_000:
        raise SystemExit("APK versionCode is outside the supported range")
    return f"{major}.{minor}.{patch}", code, state


def main():
    props = dict(re.findall(r"^(appVersionName|appVersionCode)=(\S+)$", Path("gradle.properties").read_text(), re.MULTILINE))
    release = sys.stdin.read().strip()
    version, code, state = allocate(
        version_tuple(props["appVersionName"]), int(props["appVersionCode"]), json.loads(release) if release else None
    )
    print(f"name={version}\ncode={code}\nstate={state}")


if __name__ == "__main__":
    main()
