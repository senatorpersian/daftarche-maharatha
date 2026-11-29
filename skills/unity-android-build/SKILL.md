---
name: unity-android-build
description: Configure a Unity project for Android and build a .apk/.aab — player settings, keystore, build via Editor GUI or command line. Assumes Unity 6.5 (6000.5.6f1) with the full Android toolchain already installed (see unity-install-setup memory).
metadata:
  type: workflow
  domain: unity, android
  triggers: build apk, android build, unity android, sideload, keystore, build and run, il2cpp, gradle
  related-skills: unity-character-import
---

# Unity Android Build

Build a Unity project to an Android `.apk` (or `.aab` for Play Store). Prereq: Unity 6.5 editor + full Android toolchain (SDK platforms 34/36/37, NDK r27c, OpenJDK, build-tools 36.0.0) — already installed on this machine (see `unity-install-setup` memory).

## Step 1 — Switch platform
File → Build Settings → Platform **Android** → **Switch Platform** (first switch is slow; reimports all assets under the new backend).

## Step 2 — Player Settings (Edit → Project Settings → Player → Android)
- **Other Settings → Identification:** Package Name `com.<yourname>.<gamename>` (reverse-DNS, lowercase, no underscores).
- **Minimum API Level:** API 24 (Android 7.0) covers ~99% of devices.
- **Scripting Backend:** **IL2CPP** (required for 64-bit / Play Store). **Target Architectures:** ARM64 (ARMv7 optional for old devices).
- **Color Space:** Linear. **API Compatibility Level:** .NET Standard 2.1.
- **Compression Method:** LZ4 (fast iteration) / LZ4HC (release).
- **Install Location:** Prefer External (saves phone internal storage).

## Step 3 — Add scenes
Build Settings → Scenes In Build → Add Open (gameplay scene at index 0).

## Step 4 — Keystore (signing)
- First time: Player → **Publishing Settings** → **Keystore** → **Create New...** → `D:\UnityKeystores\<game>.keystore`, set password + alias + alias password. **Save these — needed for every future update and Play Store.**
- For a quick test build, use Unity's **debug keystore** (no setup) — fine for sideloading, NOT for Play Store.

## Step 5 — Build
- **Build** → `.apk` output to `D:\Builds\<game>.apk` (keep off the full C: drive). **Build and Run** also installs to a connected device.
- First build: ~10–20 min (IL2CPP C#→C++, Gradle pulls Android deps). Subsequent: a few minutes.

## Step 6 — Get it on the phone
- **USB:** enable Developer Options (Settings → About → tap Build Number 7×) → enable USB Debugging → plug in → Build and Run installs directly. Or `adb install <path>.apk` (adb at `...\AndroidPlayer\SDK\platform-tools\adb.exe`).
- **Sideload:** copy the `.apk` to the phone, open with a file manager, allow "install from unknown sources."

## Troubleshooting
- **Gradle hang / download-manager hang:** this Hub has hung on downloads before on this machine. If a build's Gradle step hangs, kill it, delete `<Project>/Library/` and retry (clean Gradle resolve). Gradle's cache is separate from the Hub download manager.
- **"SDK not found":** Unity auto-detects `...\AndroidPlayer\SDK`. If not, Edit → Preferences → External Tools → set SDK/NDK/JDK paths under the editor install.
- **C: full:** output to `D:\Builds\`; intermediate temp stays on D: (TEMP already redirected to `D:\Temp` here).

## What I can automate vs you
- I write C# scripts, place files in `Assets/`, and can drive Player Settings via UI automation if needed (heavier).
- The **Build** button + **keystore creation dialog** are best done by you in the Editor (one-time, fast), though I can attempt UI automation.