# Living Word (Christian app)

- Flutter app: `christian_front_end` (package `e_radio`).
- Laravel back end: `christian_back_end`, runs as Docker Compose project `eradio`.

### Mandatory Emulator Testing Protocol

- Always use the running Android emulator when testing UI/UX changes, features, and bug fixes.
- Detect the active emulator using ADB and the project's development tools.
- Build, install, and launch the latest version of the application.
- Interact with the actual application using ADB or appropriate UI automation tools.
- Simulate real user behavior, including tapping, swiping, scrolling, typing, navigation, and screen rotation.
- Capture and inspect screenshots to verify visual appearance.
- Validate layouts, animations, transitions, gestures, responsiveness, and functionality.
- Monitor runtime errors, crashes, and performance issues.
- Fix detected issues and repeat emulator testing.
- Do not rely solely on static analysis, unit tests, or widget tests.
- Do not mark a task as successfully completed until the affected functionality has been verified on the emulator.
- If emulator testing is unavailable, explicitly report the limitation instead of claiming success.

Emulator notes for this project:

- Detect: `adb devices`. If none is running, start `~/Library/Android/sdk/emulator/emulator -avd flutter_emulator -no-snapshot-load -no-boot-anim` (arm64, Android 14).
- Install the arm64 APK; x86_64 builds fail with NO_MATCHING_ABIS. Launch activity: `com.christianity.prumny/com.eradio.ams_e_radio.MainActivity`.
- Drive with `adb shell input tap|swipe|text`, screenshot with `adb exec-out screencap -p`, watch `adb logcat` for Flutter errors and crashes.

Physical device (preferred when connected): Samsung Galaxy S26 Ultra, serial `R5KL20LTDHB`, 1080x2340. Use it over the emulator for UI, video and performance checks (`flutter run -d R5KL20LTDHB`, or `adb -s R5KL20LTDHB install -r` the arm64 APK). Rules learned there:

- Before every tap or swipe, confirm the app owns the screen: `adb shell dumpsys window | grep mCurrentFocus` must name `com.christianity.prumny`. If another app or the keyguard is in front, the person is using the phone: send nothing and wait.
- Back (keyevent 4) on Home with no tab history puts the app behind the launcher; after that, taps land in other apps. Only send it when testing that case, then relaunch with `am start` before any other input. Close screens with their own buttons otherwise.
- Do not change device settings (rotation, stay-awake, etc.) without asking; if the screen locks, wait for the person to unlock it.
