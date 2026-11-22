# Aasha – Flutter Development Environment Setup

This guide explains how to configure the Flutter development environment for the Aasha mobile application on Ubuntu Linux.

It covers Flutter and Dart installation, Android Studio, Android SDK configuration, project setup, and running/building the application.

## 1. System Requirements

Recommended development environment:

| Component | Version / Requirement |
|---|---|
| Operating System | Ubuntu 24.04 LTS (64-bit) |
| Flutter | Stable channel |
| Dart | Version bundled with Flutter |
| IDE | Visual Studio Code or Android Studio |
| Java JDK | Compatible with the project's Gradle configuration |
| Android SDK | Android API 36 or later, as supported by the project |
| Android SDK Build Tools | Version required by the project |
| Git | Latest available version |

**Development tools:**
- Flutter SDK
- Dart SDK (included with Flutter)
- Android Studio
- Android SDK Command-line Tools
- Android SDK Platform Tools (ADB)
- Android Emulator (optional)
- Visual Studio Code (recommended)

## 2. Install Git and Required Dependencies

Update the package repository:

```bash
sudo apt update && sudo apt upgrade -y
```

Install Git and basic dependencies:

```bash
sudo apt install -y git curl wget unzip zip xz-utils \
  libglu1-mesa ca-certificates
```

Check Git:

```bash
git --version
```

## 3. Install Flutter SDK

We recommend installing Flutter using the official Git repository.

Create a development directory:

```bash
mkdir -p ~/development
```

Clone the Flutter stable branch:

```bash
git clone https://github.com/flutter/flutter.git \
  -b stable ~/development/flutter
```

### Configure PATH

For Fish shell:

```fish
fish_add_path -U $HOME/development/flutter/bin
```

For Bash:

```bash
echo 'export PATH="$HOME/development/flutter/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

Verify the installation:

```bash
flutter --version
dart --version
```

Check Flutter's environment:

```bash
flutter doctor -v
```

## 4. Install Java JDK

Android builds require a compatible Java Development Kit.

Android Studio includes its own JDK, which Flutter can automatically detect.

Alternatively, install OpenJDK 17:

```bash
sudo apt install -y openjdk-17-jdk
```

Verify:

```bash
java -version
javac -version
```

Check which JDK Flutter uses:

```bash
flutter doctor -v
```

If necessary, configure Flutter to use a specific JDK:

```bash
flutter config --jdk-dir="/path/to/jdk"
```

Prefer the JDK bundled with Android Studio unless the project's Gradle configuration requires another version.

## 5. Install Android Studio

Download Android Studio from the official website:

https://developer.android.com/studio

For Ubuntu, download the Linux archive and extract it:

```bash
mkdir -p ~/development

tar -xzf ~/Downloads/android-studio-*.tar.gz \
  -C ~/development
```

Launch Android Studio:

```bash
~/development/android-studio/bin/studio
```

Complete the initial setup wizard and install the Android SDK.

### 5.1 Configure Android SDK

Open Android Studio:

1. Navigate to **More Actions → SDK Manager**.
2. Open the **SDK Platforms** tab.
3. Install an Android SDK platform supported by the project.
4. Open the **SDK Tools** tab.
5. Install the following components:

- Android SDK Build-Tools
- Android SDK Command-line Tools (latest)
- Android SDK Platform-Tools
- Android Emulator

Apply the changes and wait for the installation to finish.

The default Android SDK location is:

```text
~/Android/Sdk
```

### 5.2 Configure Android SDK Environment Variables

For Fish shell:

```fish
set -Ux ANDROID_HOME $HOME/Android/Sdk
set -Ux ANDROID_SDK_ROOT $HOME/Android/Sdk

fish_add_path -U $ANDROID_HOME/platform-tools
fish_add_path -U $ANDROID_HOME/cmdline-tools/latest/bin
fish_add_path -U $ANDROID_HOME/emulator
```

For Bash:

```bash
echo 'export ANDROID_HOME="$HOME/Android/Sdk"' >> ~/.bashrc
echo 'export ANDROID_SDK_ROOT="$ANDROID_HOME"' >> ~/.bashrc
echo 'export PATH="$ANDROID_HOME/platform-tools:$PATH"' >> ~/.bashrc
echo 'export PATH="$ANDROID_HOME/cmdline-tools/latest/bin:$PATH"' >> ~/.bashrc
echo 'export PATH="$ANDROID_HOME/emulator:$PATH"' >> ~/.bashrc

source ~/.bashrc
```

Configure Flutter to use the Android SDK:

```bash
flutter config --android-sdk "$HOME/Android/Sdk"
```

Verify:

```bash
adb version
```

### 5.3 Accept Android Licenses

Run:

```bash
flutter doctor --android-licenses
```

Follow the prompts if license acceptance is required.

Then verify:

```bash
flutter doctor -v
```

The Android toolchain should be marked as available.

## 6. Install Visual Studio Code

Download the official Debian package from:

https://code.visualstudio.com/download

Install it:

```bash
sudo apt install ./code_*.deb
```

Useful VS Code extensions:

- **Flutter** – Flutter development support.
- **Dart** – Dart language support.
- **GitLens** – Git history and repository insights.
- **Python** – Useful when working with the Aasha backend.

Verify:

```bash
code --version
```

## 7. Clone the Aasha Repository

Clone the project repository:

```bash
git clone <REPOSITORY_URL>
```

Navigate to the Flutter application:

```bash
cd aasha/app
```

Open the repository in VS Code:

```bash
code ..
```

The Flutter application is maintained inside the `app/` directory.

## 8. Install Flutter Dependencies

From the `app/` directory:

```bash
flutter pub get
```

This downloads the dependencies declared in `pubspec.yaml`.

Check the project:

```bash
flutter analyze
```

Run the tests:

```bash
flutter test
```

## 9. Run the Application

### Option A: Run in Chrome

Chrome can be used for developing and testing Flutter UI components and general application logic.

```bash
flutter devices
```

Run:

```bash
flutter run -d chrome
```

### Option B: Run on an Android Emulator

Create an Android Virtual Device (AVD) using Android Studio's Device Manager.

Alternatively, list configured emulators:

```bash
flutter emulators
```

Launch an emulator:

```bash
flutter emulators --launch <emulator_id>
```

Check connected devices:

```bash
adb devices
flutter devices
```

Run the application:

```bash
flutter run -d <device_id>
```

### Option C: Run on a Physical Android Device

1. Enable Developer Options on the Android phone.
2. Enable USB Debugging.
3. Connect the phone using a USB cable.
4. Accept the USB debugging authorization prompt.
5. Verify the connection:

```bash
adb devices
```

Run:

```bash
flutter run -d <device_id>
```

**Note:** Chrome is suitable for general UI development, but Android-specific functionality, camera access, native plugins, and ARCore features must be tested on Android devices.

## 10. Build Release APK

To generate a release APK:

```bash
flutter build apk --release
```

The generated APK will be available at:

```text
build/app/outputs/flutter-apk/app-release.apk
```

To generate an Android App Bundle (AAB):

```bash
flutter build appbundle --release
```

The generated AAB will be available at:

```text
build/app/outputs/bundle/release/app-release.aab
```

### Install the Release APK on a Connected Device

```bash
adb install -r build/app/outputs/flutter-apk/app-release.apk
```

**Release signing:** For distribution through Google Play or other production channels, configure a release signing key. Do not commit keystores, passwords, or signing credentials to Git.

## 11. Useful Flutter Commands

| Command | Description |
|---|---|
| `flutter doctor -v` | Check development environment |
| `flutter --version` | Display Flutter version |
| `flutter pub get` | Install project dependencies |
| `flutter pub upgrade` | Upgrade dependencies within allowed constraints |
| `flutter analyze` | Analyze Dart source code |
| `flutter test` | Run project tests |
| `flutter devices` | List connected devices |
| `flutter emulators` | List available emulators |
| `flutter clean` | Remove generated build files |
| `flutter run` | Run the application |
| `flutter build apk --release` | Generate release APK |
| `flutter build appbundle --release` | Generate release AAB |

## 12. Troubleshooting

### Android SDK not found

Check the SDK directory:

```bash
ls -la ~/Android/Sdk
```

Reconfigure Flutter:

```bash
flutter config --android-sdk "$HOME/Android/Sdk"
```

### Android SDK Command-line Tools not found

Open Android Studio → SDK Manager → SDK Tools.

Ensure **Android SDK Command-line Tools (latest)** is installed.

### No Android devices found

Check ADB:

```bash
adb devices
```

For an emulator, make sure it has finished booting.

For a physical device, verify USB debugging and authorization.

### Gradle download failure

The first Android build may require Gradle to download its distribution.

Check internet connectivity and ensure the machine can access:

```text
https://services.gradle.org/distributions/
```

If the download fails, inspect the Gradle error before deleting caches or changing Gradle versions.

### Clean and rebuild

If dependency or build issues occur:

```bash
flutter clean
flutter pub get
flutter run
```

## 13. Official Documentation

- Flutter installation: https://docs.flutter.dev/get-started/install
- Flutter Android setup: https://docs.flutter.dev/platform-integration/android/setup
- Flutter CLI: https://docs.flutter.dev/reference/flutter-cli
- Android Studio: https://developer.android.com/studio
- Android SDK: https://developer.android.com/tools
- Dart documentation: https://dart.dev/guides

---

**Aasha Development Team**

For project-specific dependency requirements and application architecture, refer to the main project documentation in the repository.