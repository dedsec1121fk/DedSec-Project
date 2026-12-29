# DedSec Apps

[English](#english) · [Ελληνικά](#greek)

<a id="english"></a>

## English

[Ελληνική έκδοση](#greek)

Download these files directly from DedSec-Project. Compatibility varies by device, and some apps support only part of the original script’s functionality. The launcher uses a preview signing certificate.

[Release](https://github.com/dedsec1121fk/DedSec-Project/releases/tag/apps-v3.3.149-test-52614835104) · [SHA-256](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/SHA256SUMS.txt)

### Apps

[ARM64 APK](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DedSec-Launcher-3.3.149-ARM64.apk) · [ARMv7 APK](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DedSec-Launcher-3.3.149-ARMv7.apk) · [DedSec Terminal](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DedSec-Terminal-0.13.apk) · [Terminal guide](https://github.com/dedsec1121fk/Android-Apps/blob/7f3fb466785840e8e8acee5a4fdebc59e26ae622/Python-to-APK-AI-Toolkit/projects/AndroidAppLauncher/terminal/README.md) · [Portable Linux](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DedSecDesktop-Linux.tar.gz) · [Linux runtime](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-desktop-runtime_0.2.6_amd64.deb) · [Linux launcher](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-desktop_0.2.6_all.deb) · [Test coverage](https://github.com/dedsec1121fk/DedSec-Project/blob/main/Apps/Release-Notes/3.3.149-tests.md)

Signed preview for Android 8 and later. Choose ARM64 for 64-bit ARM Android or ARMv7 for 32-bit ARM Android. Check the operating system, even on a 64-bit phone. If Android reports an invalid package, compare the file size and SHA-256, check free space and make sure the installed app uses the same signing certificate. Back up your data before reinstalling.

Open Launcher Settings → Screen time and app pauses to pause launches for 15, 30 or 60 minutes or until midnight. Daily limits on installed apps use Android usage access. These controls cover launches through DedSec only. Running apps stay open. Terminal 0.13 keeps interpreter paths stable during updates and finds pip commands. Preview installations with pkg install --dry-run, check installed files with pkg check and repair a package with pkg reinstall. It comes with 42 offline packages such as Bash, Python, Git and tmux. Use Packages to install compatible tools from Termux Main. For an interactive window over other apps, choose Float and allow overlay access. The two editions have separate workspaces. Some packages and official plugins still require Termux. PDFs go to Downloads/DedSec Terminal. Linux can save the session and free RAM when idle. Keep Termux Family for its packages and plugins.

#### Android

[Launcher 3.3.149 release notes](https://github.com/dedsec1121fk/DedSec-Project/releases/tag/apps-v3.3.149-test-52614835104) · Signed ARM preview. [Optional F-Droid APKs](https://github.com/dedsec1121fk/DedSec-Project/tree/main/Apps/F-Droid) include Fennec, Thunderbird, HeliBoard, Unstoppable Wallet and five Termux packages.

Long-press a widget to move it. Drag one of the handles to resize it.

**Missing the Unstoppable Wallet shortcut?** Choose **Settings → Reset icon positions**. This resets icon positions and restores the shortcut in Favorites, Pre-Installed Apps and F-Droid Apps. It keeps your other favorites and folders. **Reset Home and drawer** also restores the shortcut, rebuilds the layout and makes hidden apps visible again. Neither option installs the wallet.

CELL shows download and upload rates in bytes per second. The five Termux shortcuts share **Termux Family**. **F-Droid Apps** contains F-Droid, Thunderbird, HeliBoard and Unstoppable Wallet. The wallet is an optional shortcut. Tap it to install from the repository or F-Droid, or choose **Uninstall** to remove the shortcut.

The launcher checks for updates on Sunday at 00:00 local time and retries missed checks. Choose Download, No or Later separately for the launcher, offline website and Save DedSec Project. Later reminds you in about 24 hours. Review pending downloads in Settings if notifications are off. Installing an APK still needs confirmation. Fennec, ButSystem and File Explorer stay outside the default folders. Uninstall on a gray icon removes the shortcut after confirmation. Restore it in launcher settings. If a standalone app has a different signature, back up your data before changing versions.

<details>
<summary>DedSec Launcher</summary>

**What It Helps With** — Customize your home screen, organize apps and download only the optional apps you choose.

**Description** — For 64-bit ARM Android 8+. Organize your home screen, set app pauses and open Terminal 0.13 with 42 offline packages and interactive Float. Shell commands use the permissions you grant Launcher.

**Platform Support** — Android — APK

**Version** — 3.3.149 — ARM64

**Download** — [DedSec-Launcher-3.3.149-ARM64.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DedSec-Launcher-3.3.149-ARM64.apk) · [ZIP](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DedSec-Launcher-3.3.149-ARM64.zip)

**SHA-256** — `5a10688d2bfbe43e048abc53723672f8437bac25eceb22604dc50d0238db1f8c`

</details>

<details>
<summary>DedSec Launcher · ARMv7</summary>

Customize your home screen, organize apps and download only the optional apps you choose.

For 32-bit ARM Android 8+ (armeabi-v7a), including phones with a 64-bit processor running a 32-bit system. Includes the same Terminal 0.13 tools as ARM64.

Android · 3.3.149 · [DedSec-Launcher-3.3.149-ARMv7.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DedSec-Launcher-3.3.149-ARMv7.apk)

**SHA-256** — `b96190fbff085a88572b879b3724da9855bed87e703be6305150527c109c578b`

</details>

<details>
<summary>DedSec Terminal</summary>

Run local Android shell commands and compatible scripts without root.

Run Bash, Git, Python and tmux offline. Preview package changes, check installed files or reinstall a damaged tool. Open a read-only copy of a workspace file with Android. Some packages and official plugins need Termux.

Android · 0.13 · [DedSec-Terminal-0.13.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DedSec-Terminal-0.13.apk)

**SHA-256** — `d23b93cf9144343bb620450a610c074fc6a6c0c211fab254789e6ac42ef8b665`

</details>

<details>
<summary>File Explorer</summary>

**What It Helps With** — Find, copy, move and organize files on Android.

**Description** — Create ZIP and 7z archives, browse and extract selected entries, and test TAR, GZIP, XZ and BZIP2 files without writing extracted files.

**Platform Support** — Android — APK

**Version** — 1.29

**Download** — [File-Explorer-1.29.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/File-Explorer-1.29.apk)

**SHA-256** — `851b04ae86063cb2570519667efe783add8020250e8e4e47c5cd2babde333ee0`

</details>

<details>
<summary>Android Savior</summary>

**What It Helps With** — Verify a backup before moving your files to another device.

**Description** — Back up selected files and folders, verify SHA-256 checksums and follow restore progress. Extraction uses a separate folder. APK installation remains manual. Ordinary backup ZIPs are unencrypted.

**Platform Support** — Android — APK

**Version** — 0.5

**Download** — [Android-Savior-0.5.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/Android-Savior-0.5.apk)

**SHA-256** — `7590f88ec7149957850c88737b3734a1e810dabbd14204b9c9969af6daf06f15`

</details>

<details>
<summary>DedSec Scripts Reader</summary>

**What It Helps With** — Keep reference material readable on a small screen.

**Description** — Read the included reference pages offline. Pinch to zoom or use the system font size. The reader blocks network requests.

**Platform Support** — Android — APK

**Version** — 1.3

**Download** — [DedSec-Scripts-Reader-1.3.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DedSec-Scripts-Reader-1.3.apk)

**SHA-256** — `b3b085d79dddbdf7cb1bc58576c5242771e1fd8824d399750a78dc20e9383cc5`

</details>

<details>
<summary>Anti-Virus</summary>

**What It Helps With** — See what was reviewed, skipped or flagged during a scan.

**Description** — Review visible app permissions and selected files locally. The progress indicator shows which file is being checked. Findings are indicators for review and cannot confirm that a device is malware-free.

**Platform Support** — Android — APK

**Version** — 0.2

**Download** — [Anti-Virus-0.2.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/Anti-Virus-0.2.apk)

**SHA-256** — `0c04001d71068832080c384372497f0ec9b0dd3c50ee6cf67e626a01e06e1660`

</details>

<details>
<summary>ButSystem</summary>

**What It Helps With:** Organize a local workspace and access its web tools without relying on an external workspace service.

**Description:** A local-first workspace for organizing content and using the project's integrated web utilities.

**Platform Support:** Android — APK

**Version:** Earlier standalone release

**Download:** [ButSystem.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/ButSystem.apk)

**SHA-256:** `f2d812f95ddfda646870bde85da53058839413afe43c23952e9fc127fbf7bb84`

</details>

<details>
<summary>Connections</summary>

**What It Helps With:** Communicate and share files within a self-hosted, authorized workspace.

**Description:** Local communication and file-sharing interface based on the Connections project. Use only with consenting participants and authorized networks.

**Platform Support:** Android — APK

**Version:** Earlier standalone release

**Download:** [Connections.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/Connections.apk)

**SHA-256:** `5bfd5fb3ba931ccf4a8c24ade187cf3d2062e13520079a47a552bd03bf1f247f`

</details>

<details>
<summary>Dead Man's Switch</summary>

**What It Helps With:** Prepare a configured fallback workflow for missed check-ins.

**Description:** A local helper for user-configured emergency workflows and trusted-contact arrangements. Requires careful configuration and testing; not a certified emergency service.

**Platform Support:** Android — APK

**Version:** Earlier standalone release

**Download:** [DeadMansSwitch.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DeadMansSwitch.apk)

**SHA-256:** `ac7f80d0d4bfb757b8e0e4daab1ddad416749977919ae8f80a184a414a5abf3f`

</details>

<details>
<summary>DedSec's Server</summary>

**What It Helps With:** Organize and share files through a local server you control.

**Description:** Local server and file-management utilities based on the original project. Use access controls and only share files you are authorized to distribute.

**Platform Support:** Android — APK

**Version:** Earlier standalone release

**Download:** [DedSecsServer.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DedSecsServer.apk)

**SHA-256:** `2bb35a02c60f5569a3d2afc444394e283543e26441c9e4ecc42088e35577bb86`

</details>

<details>
<summary>Devices Finder</summary>

**What It Helps With:** Identify devices on a local network you own or are authorized to inspect.

**Description:** Local network discovery and device identification to help understand the equipment connected to an authorized network.

**Platform Support:** Android — APK

**Version:** Earlier standalone release

**Download:** [DevicesFinder.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DevicesFinder.apk)

**SHA-256:** `cc1cb9136729bda68271593ac2897059eb7d6ce8f8e1381661281c31b6f571ea`

</details>

<details>
<summary>Digital Footprint Finder</summary>

**What It Helps With:** Organize public-source research and evidence in an authorized investigation.

**Description:** Public-source research utilities for reviewing publicly available information. Respect privacy, applicable law and permission boundaries.

**Platform Support:** Android — APK

**Version:** Earlier standalone release

**Download:** [DigitalFootprintFinder.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DigitalFootprintFinder.apk)

**SHA-256:** `21f94d7ec37640ca4a445a7b2747b953f96858987beb5807374e838b9355baf8`

</details>

<details>
<summary>Simple Websites Creator</summary>

**What It Helps With:** Create a simple website and preview its layout locally.

**Description:** Guided HTML authoring and local preview for personal websites, portfolios and other legitimate projects.

**Platform Support:** Android — APK

**Version:** Earlier standalone release

**Download:** [SimpleWebsitesCreator.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/SimpleWebsitesCreator.apk)

**SHA-256:** `bcd947fefca900032a3d85cd90c5faac819ba2378aac6404bc2e292bd0a804bd`

</details>

<details>
<summary>DedSec's Network</summary>

**What It Helps With:** Perform routine diagnostics on authorized networks.

**Description:** Network and connectivity diagnostics for understanding network behavior. Use exclusively on systems you own or have permission to test.

**Platform Support:** Android — APK

**Version:** Earlier standalone release

**Download:** [DedSecsNetwork-debug.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DedSecsNetwork-debug.apk)

**SHA-256:** `45e0c296cbf0877fe8b80180d42a50b29db57f7e342ef9507756391c2fb1676d`

</details>

<details>
<summary>Phone Specs</summary>

**What It Helps With:** Check the phone's hardware and operating-system information.

**Description:** Offline device information viewer for reviewing available hardware and OS properties.

**Platform Support:** Android — APK

**Version:** Earlier standalone release

**Download:** [PhoneSpecs-debug.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/PhoneSpecs-debug.apk)

**SHA-256:** `fd555ec3caa99f8cc7633b214867f82b528952e32218f9167e487c943fa38999`

</details>

<details>
<summary>ButSystem v1.0.0 — Legacy Universal APK</summary>

**Description:** The existing older APK was moved unchanged into Apps. It is not part of the current release.

[Download legacy APK](https://github.com/dedsec1121fk/DedSec-Project/raw/refs/heads/main/Apps/Android/Legacy/ButSystem-v1.0.0-universal.apk)

</details>

#### Linux

Individual DEB packages require the matching 0.2.6 amd64 runtime. The portable archive is available separately.

<details>
<summary>DedSec Desktop — portable</summary>

**What It Helps With:** Run the Linux desktop suite from one downloadable archive.

**Description:** Extract the portable amd64 suite to open 14 PC tools including Transfer, Savior Backup, Offline Survival and the script reader.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [DedSecDesktop-Linux.tar.gz](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DedSecDesktop-Linux.tar.gz)

**SHA-256:** `de498224271d927849490cd46a2dfaf18d9e01f960ad5beaa631d46417128fef`

</details>

<details>
<summary>Shared amd64 runtime</summary>

**What It Helps With:** Provide the shared components required by the individual Linux applications.

**Description:** Common runtime dependency for the 0.2.6 DEB packages. Install alongside the desired app packages; this is not a standalone user application.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-desktop-runtime_0.2.6_amd64.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-desktop-runtime_0.2.6_amd64.deb)

**SHA-256:** `b93fbf774adb2184fea5e8ce7345935c31847492c2cee0e6386d111f713008cf`

</details>

<details>
<summary>DedSec Desktop launcher</summary>

**What It Helps With:** Open the Linux tools from one desktop interface.

**Description:** Desktop entry point for the DedSec Linux suite. Requires the matching shared amd64 runtime.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-desktop_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-desktop_0.2.6_all.deb)

**SHA-256:** `da36576c9498013cd072d7c5ba8031c6ffc967890cc38ebeec812f7d8ce688cb`

</details>

<details>
<summary>DedSec's Network</summary>

**What It Helps With:** Perform routine diagnostics on authorized networks.

**Description:** Network and connectivity diagnostics for understanding network behavior. Use exclusively on systems you own or have permission to test.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-network_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-network_0.2.6_all.deb)

**SHA-256:** `720b146cd610a59d55803be6c7744a765d467cd6955cb389a7a8e53d1237b708`

</details>

<details>
<summary>ButSystem</summary>

**What It Helps With:** Organize a local workspace and access its web tools without relying on an external workspace service.

**Description:** A local-first workspace for organizing content and using the project's integrated web utilities.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-butsystem_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-butsystem_0.2.6_all.deb)

**SHA-256:** `394a457ff48b31379da1244369ecaf2e67185f239dd4a0365e3bd4a4e4f92010`

</details>

<details>
<summary>Connections</summary>

**What It Helps With:** Communicate and share files within a self-hosted, authorized workspace.

**Description:** Local communication and file-sharing interface based on the Connections project. Use only with consenting participants and authorized networks.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-connections_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-connections_0.2.6_all.deb)

**SHA-256:** `f4f0fb55d91899005d9e054bc0bfc96ecab7b7c01a130ab4b30e5c0b3a226cbd`

</details>

<details>
<summary>Dead Man's Switch</summary>

**What It Helps With:** Prepare a configured fallback workflow for missed check-ins.

**Description:** A local helper for user-configured emergency workflows and trusted-contact arrangements. Requires careful configuration and testing; not a certified emergency service.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-deadmansswitch_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-deadmansswitch_0.2.6_all.deb)

**SHA-256:** `bdf832cd0a54b352b19dc3c180a813119e37b336adbcbf17a2209a10cd05cd02`

</details>

<details>
<summary>DedSec's Server</summary>

**What It Helps With:** Organize and share files through a local server you control.

**Description:** Local server and file-management utilities based on the original project. Use access controls and only share files you are authorized to distribute.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-server_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-server_0.2.6_all.deb)

**SHA-256:** `a7b8cc25f0d5b0645b029a605f1dc2168cfe659a806249076d1ac22d540c6e59`

</details>

<details>
<summary>Devices Finder</summary>

**What It Helps With:** Identify devices on a local network you own or are authorized to inspect.

**Description:** Local network discovery and device identification to help understand the equipment connected to an authorized network.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-devices_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-devices_0.2.6_all.deb)

**SHA-256:** `506ca405b51ba43a088e7739f2aaf3bce77a53f909ca5aaebd5c4cf2f157b17f`

</details>

<details>
<summary>Digital Footprint Finder</summary>

**What It Helps With:** Organize public-source research and evidence in an authorized investigation.

**Description:** Public-source research utilities for reviewing publicly available information. Respect privacy, applicable law and permission boundaries.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-footprint_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-footprint_0.2.6_all.deb)

**SHA-256:** `267795e1d1074b0de72402df6dd5512f0f3bc5c868ba559480d8198e2bbb79e5`

</details>

<details>
<summary>Simple Websites Creator</summary>

**What It Helps With:** Create a simple website and preview its layout locally.

**Description:** Guided HTML authoring and local preview for personal websites, portfolios and other legitimate projects.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-webcreator_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-webcreator_0.2.6_all.deb)

**SHA-256:** `c06638c5c1c83dbcbfc0233158360aeb33e933ae320950c82ba2cb1d9f172634`

</details>

<details>
<summary>PC Specs</summary>

**What It Helps With:** Review computer hardware and operating-system information.

**Description:** View PC hardware details, identify common file formats and calculate SHA-256 locally.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-phonespecs_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-phonespecs_0.2.6_all.deb)

**SHA-256:** `620c0b7067cde67d36eb02b137a4b442baf935970bf66a33711421a7112a0fae`

</details>

<details>
<summary>FK Assistant</summary>

**What It Helps With:** Access the desktop suite's assistant interface.

**Description:** Local assistant interface for interacting with the DedSec desktop environment; do not assume full voice-assistant parity.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-fk_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-fk_0.2.6_all.deb)

**SHA-256:** `3f940e8ed8d2261bdbcaf3145f8cd1e80be5dd84710d6ce2611d3bdb7dd77c43`

</details>

<details>
<summary>DedSec Transfer</summary>

**What It Helps With:** Transfer files between authorized devices.

**Description:** File-transfer utility for sharing files between devices under the user's control or with the recipient's permission.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-transfer_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-transfer_0.2.6_all.deb)

**SHA-256:** `36596b076547d312ae4681962a8a92db90bada8cea07cf36f25523411aa79c1d`

</details>

<details>
<summary>Offline Survival Project</summary>

**What It Helps With:** Consult offline reference information when internet access is unavailable.

**Description:** Bilingual offline knowledge database and local Command Center with navigation and search. Reference material is not a substitute for professional emergency guidance.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-survival_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-survival_0.2.6_all.deb)

**SHA-256:** `95003d7a120d2a65f9c9282e88f73e29eb5900f8bfc653f742748421d364cfc2`

</details>

<details>
<summary>DedSec Scripts Reader</summary>

**What It Helps With:** Study DedSec script code and explanations on Linux.

**Description:** Desktop reader for the DedSec script catalogue and available offline source editions. Requires the matching 0.2.6 runtime.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-reader_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-reader_0.2.6_all.deb)

**SHA-256:** `cefee9bb1a9a3a2bac9dddac667612dba6fc8cb5821a015a03bbb2e0443ef669`

</details>

<details>
<summary>Savior Backup</summary>

**What It Helps With:** Verify or restore portable backups and prepare repeatable backup jobs.

**Description:** Desktop interface for portable backup operations and backup workflows. Requires the matching 0.2.6 runtime.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-savior_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-savior_0.2.6_all.deb)

**SHA-256:** `79156da1d9d3ffffb54e0ecea03320b5090f605e21277a47fa50fbe4842af404`

</details>

---

<a id="greek"></a>

## Ελληνικά

[English version](#english)

Κατέβασε τα αρχεία απευθείας από το DedSec-Project. Η συμβατότητα διαφέρει ανά συσκευή και ορισμένες εφαρμογές υποστηρίζουν μόνο μέρος των λειτουργιών του αρχικού script. Ο launcher χρησιμοποιεί πιστοποιητικό υπογραφής προέκδοσης.

[Εκδόσεις](https://github.com/dedsec1121fk/DedSec-Project/releases/tag/apps-v3.3.149-test-52614835104) · [SHA-256](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/SHA256SUMS.txt)

### Εφαρμογές

[ARM64 APK](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DedSec-Launcher-3.3.149-ARM64.apk) · [ARMv7 APK](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DedSec-Launcher-3.3.149-ARMv7.apk) · [DedSec Terminal](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DedSec-Terminal-0.13.apk) · [Οδηγός Terminal](https://github.com/dedsec1121fk/Android-Apps/blob/7f3fb466785840e8e8acee5a4fdebc59e26ae622/Python-to-APK-AI-Toolkit/projects/AndroidAppLauncher/terminal/README.md) · [Φορητό Linux](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DedSecDesktop-Linux.tar.gz) · [Linux runtime](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-desktop-runtime_0.2.6_amd64.deb) · [Linux launcher](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-desktop_0.2.6_all.deb) · [Τι ελέγχθηκε](https://github.com/dedsec1121fk/DedSec-Project/blob/main/Apps/Release-Notes/3.3.149-tests.md)

Υπογεγραμμένη δοκιμαστική έκδοση για Android 8 ή νεότερο. Επίλεξε ARM64 για λειτουργικό ARM 64 bit ή ARMv7 για λειτουργικό ARM 32 bit, ακόμη και σε κινητό 64 bit. Σε σφάλμα μη έγκυρου πακέτου, έλεγξε μέγεθος αρχείου, SHA-256, ελεύθερο χώρο και αν η εγκατεστημένη εφαρμογή έχει την ίδια υπογραφή. Κράτησε αντίγραφα πριν από επανεγκατάσταση.

Άνοιξε Ρυθμίσεις Launcher → Χρόνος οθόνης και παύση εφαρμογών για παύση 15, 30 ή 60 λεπτών ή μέχρι τα μεσάνυχτα. Τα ημερήσια όρια εγκατεστημένων εφαρμογών χρειάζονται πρόσβαση χρήσης. Ισχύουν μόνο για εκκινήσεις μέσω DedSec. Οι ανοιχτές εφαρμογές συνεχίζουν να λειτουργούν. Το Terminal 0.13 διατηρεί σταθερή τη διαδρομή του διερμηνέα στις ενημερώσεις και βρίσκει τις εντολές του pip. Δοκίμασε pkg install --dry-run για προεπισκόπηση, pkg check για έλεγχο και pkg reinstall για επανεγκατάσταση. Περιλαμβάνει 42 πακέτα για χρήση εκτός σύνδεσης, μεταξύ τους Bash, Python, Git και tmux. Από τα Πακέτα εγκαθιστάς συμβατά εργαλεία από το Termux Main. Για διαδραστικό παράθυρο πάνω από άλλες εφαρμογές επίλεξε Παράθυρο και δώσε άδεια επικάλυψης. Οι δύο εκδόσεις έχουν χωριστούς χώρους εργασίας. Ορισμένα πακέτα και τα επίσημα πρόσθετα χρειάζονται το Termux. Τα PDF αποθηκεύονται στις Λήψεις/DedSec Terminal. Το Linux μπορεί να αποθηκεύει και να αποδεσμεύει RAM σε αδράνεια. Ο φάκελος Termux Family παραμένει διαθέσιμος.

#### Android

[Αλλαγές στον Launcher 3.3.149](https://github.com/dedsec1121fk/DedSec-Project/releases/tag/apps-v3.3.149-test-52614835104) · Υπογεγραμμένη δοκιμαστική έκδοση ARM. Τα [προαιρετικά APK του F-Droid](https://github.com/dedsec1121fk/DedSec-Project/tree/main/Apps/F-Droid) περιλαμβάνουν Fennec, Thunderbird, HeliBoard, Unstoppable Wallet και πέντε πακέτα Termux.

Κράτησε πατημένο ένα widget για να το μετακινήσεις. Για αλλαγή μεγέθους σύρε μία από τις λαβές του.

**Λείπει η συντόμευση του Unstoppable Wallet;** Επίλεξε **Ρυθμίσεις → Επαναφορά θέσεων εικονιδίων**. Η συντόμευση επιστρέφει στα Αγαπημένα, στις Προεγκατεστημένες εφαρμογές και στον φάκελο F-Droid Apps. Τα εικονίδια αλλάζουν θέση, αλλά διατηρείς τα υπόλοιπα αγαπημένα και τους φακέλους σου. Η **Επαναφορά αρχικής και συρταριού** επαναφέρει επίσης τη συντόμευση, δημιουργεί ξανά τη διάταξη και εμφανίζει τις κρυφές εφαρμογές. Καμία επιλογή δεν εγκαθιστά το πορτοφόλι.

Το CELL δείχνει ταχύτητα λήψης και αποστολής σε byte ανά δευτερόλεπτο. Οι πέντε συντομεύσεις Termux βρίσκονται στο **Termux Family**. Στον φάκελο **F-Droid Apps** θα βρεις F-Droid, Thunderbird, HeliBoard και Unstoppable Wallet. Το πορτοφόλι είναι προαιρετικό. Πάτησε τη συντόμευση για εγκατάσταση από το αποθετήριο ή το F-Droid ή επίλεξε **Απεγκατάσταση** για να αφαιρέσεις τη συντόμευση.

Ο έλεγχος γίνεται κάθε Κυριακή στις 00:00 τοπική ώρα και επαναλαμβάνεται αν χαθεί. Επίλεξε Λήψη, Όχι ή Αργότερα χωριστά για launcher, τοπικό ιστότοπο και Save DedSec Project. Η υπενθύμιση έρχεται περίπου σε 24 ώρες. Αν έκλεισες τις ειδοποιήσεις, δες τις εκκρεμείς λήψεις στις ρυθμίσεις. Η εγκατάσταση APK χρειάζεται επιβεβαίωση. Τα Fennec, ButSystem και File Explorer παραμένουν έξω από τους προεπιλεγμένους φακέλους. Η απεγκατάσταση από γκρι εικονίδιο αφαιρεί τη συντόμευση μετά από επιβεβαίωση. Επαναφορά από τις ρυθμίσεις του launcher. Αν μια αυτόνομη εφαρμογή έχει διαφορετική υπογραφή, κράτησε αντίγραφο των δεδομένων σου πριν αλλάξεις έκδοση.

<details>
<summary>DedSec Launcher</summary>

**Τι Βοηθά Να Λύσετε** — Προσάρμοσε την αρχική οθόνη, οργάνωσε τις εφαρμογές και κατέβασε μόνο όσες επιλέγεις.

**Περιγραφή** — Για Android 8+ με ARM 64 bit. Οργάνωσε την αρχική οθόνη, όρισε παύσεις και άνοιξε το Terminal 0.13 με 42 πακέτα εκτός σύνδεσης και διαδραστικό αιωρούμενο παράθυρο. Οι εντολές χρησιμοποιούν τις άδειες που δίνεις στον Launcher.

**Υποστήριξη Πλατφόρμας** — Android — APK

**Έκδοση** — 3.3.149 — ARM64

**Λήψη** — [DedSec-Launcher-3.3.149-ARM64.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DedSec-Launcher-3.3.149-ARM64.apk) · [ZIP](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DedSec-Launcher-3.3.149-ARM64.zip)

**SHA-256** — `5a10688d2bfbe43e048abc53723672f8437bac25eceb22604dc50d0238db1f8c`

</details>

<details>
<summary>DedSec Launcher · ARMv7</summary>

Προσάρμοσε την αρχική οθόνη, οργάνωσε τις εφαρμογές και κατέβασε μόνο όσες επιλέγεις.

Για Android 8+ με ARM 32 bit (armeabi-v7a), ακόμη και σε κινητά με επεξεργαστή 64 bit και λειτουργικό 32 bit. Περιλαμβάνει τα ίδια εργαλεία του Terminal 0.13 με την έκδοση ARM64.

Android · 3.3.149 · [DedSec-Launcher-3.3.149-ARMv7.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DedSec-Launcher-3.3.149-ARMv7.apk)

**SHA-256** — `b96190fbff085a88572b879b3724da9855bed87e703be6305150527c109c578b`

</details>

<details>
<summary>DedSec Terminal</summary>

Εκτέλεσε τοπικές εντολές Android και συμβατά σενάρια χωρίς root.

Χρησιμοποίησε Bash, Git, Python και tmux χωρίς σύνδεση. Δες τις αλλαγές πριν από την εγκατάσταση, έλεγξε τα αρχεία ή εγκατέστησε ξανά ένα πακέτο. Άνοιξε αντίγραφο αρχείου μόνο για ανάγνωση. Ορισμένα πακέτα και τα επίσημα πρόσθετα χρειάζονται το Termux.

Android · 0.13 · [DedSec-Terminal-0.13.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DedSec-Terminal-0.13.apk)

**SHA-256** — `d23b93cf9144343bb620450a610c074fc6a6c0c211fab254789e6ac42ef8b665`

</details>

<details>
<summary>Εξερεύνηση αρχείων</summary>

**Τι Βοηθά Να Λύσετε** — Βρες, αντέγραψε, μετακίνησε και οργάνωσε αρχεία στο Android.

**Περιγραφή** — Δημιούργησε αρχεία ZIP και 7z, δες τα περιεχόμενα και εξήγαγε επιλεγμένα στοιχεία. Έλεγξε αρχεία TAR, GZIP, XZ και BZIP2 χωρίς αποθήκευση των περιεχομένων τους.

**Υποστήριξη Πλατφόρμας** — Android — APK

**Έκδοση** — 1.29

**Λήψη** — [File-Explorer-1.29.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/File-Explorer-1.29.apk)

**SHA-256** — `851b04ae86063cb2570519667efe783add8020250e8e4e47c5cd2babde333ee0`

</details>

<details>
<summary>Android Savior</summary>

**Τι Βοηθά Να Λύσετε** — Έλεγξε το αντίγραφο ασφαλείας πριν μεταφέρεις τα αρχεία σε άλλη συσκευή.

**Περιγραφή** — Κράτησε αντίγραφα επιλεγμένων αρχείων και φακέλων, έλεγξε τα αθροίσματα SHA-256 και παρακολούθησε την επαναφορά σε ξεχωριστό φάκελο. Η εγκατάσταση APK γίνεται χειροκίνητα. Τα απλά ZIP δεν είναι κρυπτογραφημένα.

**Υποστήριξη Πλατφόρμας** — Android — APK

**Έκδοση** — 0.5

**Λήψη** — [Android-Savior-0.5.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/Android-Savior-0.5.apk)

**SHA-256** — `7590f88ec7149957850c88737b3734a1e810dabbd14204b9c9969af6daf06f15`

</details>

<details>
<summary>Αναγνώστης script DedSec</summary>

**Τι Βοηθά Να Λύσετε** — Διάβασε το υλικό αναφοράς άνετα σε μικρή οθόνη.

**Περιγραφή** — Διάβασε τις ενσωματωμένες σελίδες χωρίς σύνδεση. Μεγέθυνε το κείμενο με δύο δάχτυλα ή άλλαξε το μέγεθος γραμματοσειράς του συστήματος. Ο αναγνώστης αποκλείει τα αιτήματα δικτύου.

**Υποστήριξη Πλατφόρμας** — Android — APK

**Έκδοση** — 1.3

**Λήψη** — [DedSec-Scripts-Reader-1.3.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DedSec-Scripts-Reader-1.3.apk)

**SHA-256** — `b3b085d79dddbdf7cb1bc58576c5242771e1fd8824d399750a78dc20e9383cc5`

</details>

<details>
<summary>Anti-Virus</summary>

**Τι Βοηθά Να Λύσετε** — Δες τι ελέγχθηκε, τι παραλείφθηκε και ποια στοιχεία χρειάζονται προσοχή.

**Περιγραφή** — Έλεγξε τοπικά δικαιώματα ορατών εφαρμογών και επιλεγμένα αρχεία. Η πρόοδος δείχνει ποιο αρχείο ελέγχεται. Τα ευρήματα αποτελούν ενδείξεις προς αξιολόγηση και δεν εγγυώνται απουσία κακόβουλου λογισμικού.

**Υποστήριξη Πλατφόρμας** — Android — APK

**Έκδοση** — 0.2

**Λήψη** — [Anti-Virus-0.2.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/Anti-Virus-0.2.apk)

**SHA-256** — `0c04001d71068832080c384372497f0ec9b0dd3c50ee6cf67e626a01e06e1660`

</details>

<details>
<summary>ButSystem</summary>

**Τι Βοηθά Να Λύσετε:** Οργάνωση τοπικού χώρου εργασίας και χρήση εργαλείων ιστού χωρίς εξάρτηση από εξωτερική υπηρεσία.

**Περιγραφή:** Τοπικός χώρος εργασίας για οργάνωση περιεχομένου και χρήση των ενσωματωμένων βοηθητικών εργαλείων ιστού του project.

**Υποστήριξη Πλατφόρμας:** Android — αυτόνομο APK

**Έκδοση:** Προηγούμενη έκδοση (αυτόνομο APK)

**Λήψη:** [ButSystem.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/ButSystem.apk)

**SHA-256:** `f2d812f95ddfda646870bde85da53058839413afe43c23952e9fc127fbf7bb84`

</details>

<details>
<summary>Connections</summary>

**Τι Βοηθά Να Λύσετε:** Επικοινωνία και κοινή χρήση αρχείων σε αυτοφιλοξενούμενο, εξουσιοδοτημένο χώρο.

**Περιγραφή:** Τοπικό περιβάλλον επικοινωνίας και κοινής χρήσης αρχείων που βασίζεται στο Connections. Χρήση μόνο με συναινούντες συμμετέχοντες και εξουσιοδοτημένα δίκτυα.

**Υποστήριξη Πλατφόρμας:** Android — αυτόνομο APK

**Έκδοση:** Προηγούμενη έκδοση (αυτόνομο APK)

**Λήψη:** [Connections.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/Connections.apk)

**SHA-256:** `5bfd5fb3ba931ccf4a8c24ade187cf3d2062e13520079a47a552bd03bf1f247f`

</details>

<details>
<summary>Dead Man's Switch</summary>

**Τι Βοηθά Να Λύσετε:** Προετοιμασία ρυθμισμένης εφεδρικής διαδικασίας για περίπτωση παράλειψης προγραμματισμένου ελέγχου.

**Περιγραφή:** Τοπικό εργαλείο για διαδικασίες έκτακτης ανάγκης που ρυθμίζει ο χρήστης και επαφές εμπιστοσύνης. Απαιτεί προσεκτική ρύθμιση και δοκιμή· δεν αποτελεί πιστοποιημένη υπηρεσία έκτακτης ανάγκης.

**Υποστήριξη Πλατφόρμας:** Android — αυτόνομο APK

**Έκδοση:** Προηγούμενη έκδοση (αυτόνομο APK)

**Λήψη:** [DeadMansSwitch.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DeadMansSwitch.apk)

**SHA-256:** `ac7f80d0d4bfb757b8e0e4daab1ddad416749977919ae8f80a184a414a5abf3f`

</details>

<details>
<summary>DedSec's Server</summary>

**Τι Βοηθά Να Λύσετε:** Οργάνωση και κοινή χρήση αρχείων μέσω τοπικού διακομιστή που ελέγχετε.

**Περιγραφή:** Βοηθητικά εργαλεία τοπικού διακομιστή και διαχείρισης αρχείων που βασίζονται στο αρχικό project. Χρησιμοποιείτε ελέγχους πρόσβασης και διανέμετε μόνο αρχεία για τα οποία έχετε άδεια.

**Υποστήριξη Πλατφόρμας:** Android — αυτόνομο APK

**Έκδοση:** Προηγούμενη έκδοση (αυτόνομο APK)

**Λήψη:** [DedSecsServer.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DedSecsServer.apk)

**SHA-256:** `2bb35a02c60f5569a3d2afc444394e283543e26441c9e4ecc42088e35577bb86`

</details>

<details>
<summary>Devices Finder</summary>

**Τι Βοηθά Να Λύσετε:** Εντοπισμός συσκευών σε τοπικό δίκτυο που σας ανήκει ή επιτρέπεται να ελέγξετε.

**Περιγραφή:** Ανακάλυψη και αναγνώριση συσκευών τοπικού δικτύου για την κατανόηση του εξοπλισμού που συνδέεται σε εξουσιοδοτημένο δίκτυο.

**Υποστήριξη Πλατφόρμας:** Android — αυτόνομο APK

**Έκδοση:** Προηγούμενη έκδοση (αυτόνομο APK)

**Λήψη:** [DevicesFinder.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DevicesFinder.apk)

**SHA-256:** `cc1cb9136729bda68271593ac2897059eb7d6ce8f8e1381661281c31b6f571ea`

</details>

<details>
<summary>Digital Footprint Finder</summary>

**Τι Βοηθά Να Λύσετε:** Οργάνωση έρευνας δημόσιων πηγών και τεκμηρίων σε εξουσιοδοτημένη έρευνα.

**Περιγραφή:** Εργαλεία έρευνας και εξέτασης δημόσια διαθέσιμων πληροφοριών. Σεβασμός στην ιδιωτικότητα, τη νομοθεσία και τα όρια εξουσιοδότησης.

**Υποστήριξη Πλατφόρμας:** Android — αυτόνομο APK

**Έκδοση:** Προηγούμενη έκδοση (αυτόνομο APK)

**Λήψη:** [DigitalFootprintFinder.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DigitalFootprintFinder.apk)

**SHA-256:** `21f94d7ec37640ca4a445a7b2747b953f96858987beb5807374e838b9355baf8`

</details>

<details>
<summary>Simple Websites Creator</summary>

**Τι Βοηθά Να Λύσετε:** Δημιουργία απλής ιστοσελίδας και τοπική προεπισκόπηση της διάταξής της.

**Περιγραφή:** Καθοδηγούμενη δημιουργία HTML και τοπική προεπισκόπηση για προσωπικές ιστοσελίδες, χαρτοφυλάκια και άλλα νόμιμα project.

**Υποστήριξη Πλατφόρμας:** Android — αυτόνομο APK

**Έκδοση:** Προηγούμενη έκδοση (αυτόνομο APK)

**Λήψη:** [SimpleWebsitesCreator.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/SimpleWebsitesCreator.apk)

**SHA-256:** `bcd947fefca900032a3d85cd90c5faac819ba2378aac6404bc2e292bd0a804bd`

</details>

<details>
<summary>DedSec's Network</summary>

**Τι Βοηθά Να Λύσετε:** Εκτέλεση συνηθισμένων διαγνωστικών σε εξουσιοδοτημένα δίκτυα.

**Περιγραφή:** Διαγνωστικά δικτύου και συνδεσιμότητας για την κατανόηση της συμπεριφοράς του δικτύου. Χρήση αποκλειστικά σε συστήματα που σας ανήκουν ή επιτρέπεται να ελέγξετε.

**Υποστήριξη Πλατφόρμας:** Android — αυτόνομο APK

**Έκδοση:** Προηγούμενη έκδοση (αυτόνομο APK)

**Λήψη:** [DedSecsNetwork-debug.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DedSecsNetwork-debug.apk)

**SHA-256:** `45e0c296cbf0877fe8b80180d42a50b29db57f7e342ef9507756391c2fb1676d`

</details>

<details>
<summary>Πληροφορίες κινητού</summary>

**Τι Βοηθά Να Λύσετε:** Έλεγχος πληροφοριών υλικού και λειτουργικού συστήματος του κινητού.

**Περιγραφή:** Προβολή πληροφοριών συσκευής εκτός σύνδεσης για εξέταση διαθέσιμων χαρακτηριστικών υλικού και λειτουργικού συστήματος.

**Υποστήριξη Πλατφόρμας:** Android — αυτόνομο APK

**Έκδοση:** Προηγούμενη έκδοση (αυτόνομο APK)

**Λήψη:** [PhoneSpecs-debug.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/PhoneSpecs-debug.apk)

**SHA-256:** `fd555ec3caa99f8cc7633b214867f82b528952e32218f9167e487c943fa38999`

</details>

<details>
<summary>ButSystem v1.0.0 — Παλαιότερο Universal APK</summary>

**Περιγραφή:** Το υπάρχον παλαιότερο αρχείο APK μεταφέρθηκε χωρίς αλλαγή από τον καταργημένο φάκελο στον νέο φάκελο Apps. Δεν αποτελεί μέρος της τρέχουσας έκδοσης.

[Λήψη παλαιότερου APK](https://github.com/dedsec1121fk/DedSec-Project/raw/refs/heads/main/Apps/Android/Legacy/ButSystem-v1.0.0-universal.apk)

</details>

#### Linux

Τα μεμονωμένα πακέτα DEB χρειάζονται το κοινό runtime amd64 έκδοσης 0.2.6. Η φορητή έκδοση παρέχεται χωριστά.

<details>
<summary>DedSec Desktop — φορητή έκδοση</summary>

**Τι Βοηθά Να Λύσετε:** Εκτέλεση της σουίτας Linux από ένα ενιαίο αρχείο λήψης.

**Περιγραφή:** Αποσυμπίεσε τη φορητή σουίτα amd64 για 14 εργαλεία υπολογιστή, όπως Transfer, Αντίγραφα Savior, Offline Survival και ανάγνωση σεναρίων.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [DedSecDesktop-Linux.tar.gz](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/DedSecDesktop-Linux.tar.gz)

**SHA-256:** `de498224271d927849490cd46a2dfaf18d9e01f960ad5beaa631d46417128fef`

</details>

<details>
<summary>Κοινό runtime amd64</summary>

**Τι Βοηθά Να Λύσετε:** Παροχή των κοινών στοιχείων που χρειάζονται οι μεμονωμένες εφαρμογές Linux.

**Περιγραφή:** Κοινή εξάρτηση των πακέτων DEB 0.2.6. Εγκατάσταση μαζί με τα επιθυμητά πακέτα εφαρμογών· δεν είναι αυτόνομη εφαρμογή χρήστη.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-desktop-runtime_0.2.6_amd64.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-desktop-runtime_0.2.6_amd64.deb)

**SHA-256:** `b93fbf774adb2184fea5e8ce7345935c31847492c2cee0e6386d111f713008cf`

</details>

<details>
<summary>DedSec Desktop Launcher</summary>

**Τι Βοηθά Να Λύσετε:** Άνοιγμα των εργαλείων Linux από ένα ενιαίο περιβάλλον επιφάνειας εργασίας.

**Περιγραφή:** Κεντρικό περιβάλλον εκκίνησης της σουίτας DedSec Linux. Απαιτεί το αντίστοιχο κοινό runtime amd64.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-desktop_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-desktop_0.2.6_all.deb)

**SHA-256:** `da36576c9498013cd072d7c5ba8031c6ffc967890cc38ebeec812f7d8ce688cb`

</details>

<details>
<summary>DedSec's Network</summary>

**Τι Βοηθά Να Λύσετε:** Εκτέλεση συνηθισμένων διαγνωστικών σε εξουσιοδοτημένα δίκτυα.

**Περιγραφή:** Διαγνωστικά δικτύου και συνδεσιμότητας για την κατανόηση της συμπεριφοράς του δικτύου. Χρήση αποκλειστικά σε συστήματα που σας ανήκουν ή επιτρέπεται να ελέγξετε.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-network_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-network_0.2.6_all.deb)

**SHA-256:** `720b146cd610a59d55803be6c7744a765d467cd6955cb389a7a8e53d1237b708`

</details>

<details>
<summary>ButSystem</summary>

**Τι Βοηθά Να Λύσετε:** Οργάνωση τοπικού χώρου εργασίας και χρήση εργαλείων ιστού χωρίς εξάρτηση από εξωτερική υπηρεσία.

**Περιγραφή:** Τοπικός χώρος εργασίας για οργάνωση περιεχομένου και χρήση των ενσωματωμένων βοηθητικών εργαλείων ιστού του project.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-butsystem_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-butsystem_0.2.6_all.deb)

**SHA-256:** `394a457ff48b31379da1244369ecaf2e67185f239dd4a0365e3bd4a4e4f92010`

</details>

<details>
<summary>Connections</summary>

**Τι Βοηθά Να Λύσετε:** Επικοινωνία και κοινή χρήση αρχείων σε αυτοφιλοξενούμενο, εξουσιοδοτημένο χώρο.

**Περιγραφή:** Τοπικό περιβάλλον επικοινωνίας και κοινής χρήσης αρχείων που βασίζεται στο Connections. Χρήση μόνο με συναινούντες συμμετέχοντες και εξουσιοδοτημένα δίκτυα.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-connections_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-connections_0.2.6_all.deb)

**SHA-256:** `f4f0fb55d91899005d9e054bc0bfc96ecab7b7c01a130ab4b30e5c0b3a226cbd`

</details>

<details>
<summary>Dead Man's Switch</summary>

**Τι Βοηθά Να Λύσετε:** Προετοιμασία ρυθμισμένης εφεδρικής διαδικασίας για περίπτωση παράλειψης προγραμματισμένου ελέγχου.

**Περιγραφή:** Τοπικό εργαλείο για διαδικασίες έκτακτης ανάγκης που ρυθμίζει ο χρήστης και επαφές εμπιστοσύνης. Απαιτεί προσεκτική ρύθμιση και δοκιμή· δεν αποτελεί πιστοποιημένη υπηρεσία έκτακτης ανάγκης.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-deadmansswitch_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-deadmansswitch_0.2.6_all.deb)

**SHA-256:** `bdf832cd0a54b352b19dc3c180a813119e37b336adbcbf17a2209a10cd05cd02`

</details>

<details>
<summary>DedSec's Server</summary>

**Τι Βοηθά Να Λύσετε:** Οργάνωση και κοινή χρήση αρχείων μέσω τοπικού διακομιστή που ελέγχετε.

**Περιγραφή:** Βοηθητικά εργαλεία τοπικού διακομιστή και διαχείρισης αρχείων που βασίζονται στο αρχικό project. Χρησιμοποιείτε ελέγχους πρόσβασης και διανέμετε μόνο αρχεία για τα οποία έχετε άδεια.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-server_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-server_0.2.6_all.deb)

**SHA-256:** `a7b8cc25f0d5b0645b029a605f1dc2168cfe659a806249076d1ac22d540c6e59`

</details>

<details>
<summary>Devices Finder</summary>

**Τι Βοηθά Να Λύσετε:** Εντοπισμός συσκευών σε τοπικό δίκτυο που σας ανήκει ή επιτρέπεται να ελέγξετε.

**Περιγραφή:** Ανακάλυψη και αναγνώριση συσκευών τοπικού δικτύου για την κατανόηση του εξοπλισμού που συνδέεται σε εξουσιοδοτημένο δίκτυο.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-devices_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-devices_0.2.6_all.deb)

**SHA-256:** `506ca405b51ba43a088e7739f2aaf3bce77a53f909ca5aaebd5c4cf2f157b17f`

</details>

<details>
<summary>Digital Footprint Finder</summary>

**Τι Βοηθά Να Λύσετε:** Οργάνωση έρευνας δημόσιων πηγών και τεκμηρίων σε εξουσιοδοτημένη έρευνα.

**Περιγραφή:** Εργαλεία έρευνας και εξέτασης δημόσια διαθέσιμων πληροφοριών. Σεβασμός στην ιδιωτικότητα, τη νομοθεσία και τα όρια εξουσιοδότησης.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-footprint_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-footprint_0.2.6_all.deb)

**SHA-256:** `267795e1d1074b0de72402df6dd5512f0f3bc5c868ba559480d8198e2bbb79e5`

</details>

<details>
<summary>Simple Websites Creator</summary>

**Τι Βοηθά Να Λύσετε:** Δημιουργία απλής ιστοσελίδας και τοπική προεπισκόπηση της διάταξής της.

**Περιγραφή:** Καθοδηγούμενη δημιουργία HTML και τοπική προεπισκόπηση για προσωπικές ιστοσελίδες, χαρτοφυλάκια και άλλα νόμιμα project.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-webcreator_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-webcreator_0.2.6_all.deb)

**SHA-256:** `c06638c5c1c83dbcbfc0233158360aeb33e933ae320950c82ba2cb1d9f172634`

</details>

<details>
<summary>Πληροφορίες υπολογιστή</summary>

**Τι Βοηθά Να Λύσετε:** Εξέταση πληροφοριών υλικού και λειτουργικού συστήματος του υπολογιστή.

**Περιγραφή:** Δες τα στοιχεία του υπολογιστή, αναγνώρισε τύπους αρχείων και υπολόγισε το SHA-256 τοπικά.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-phonespecs_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-phonespecs_0.2.6_all.deb)

**SHA-256:** `620c0b7067cde67d36eb02b137a4b442baf935970bf66a33711421a7112a0fae`

</details>

<details>
<summary>Βοηθός FK</summary>

**Τι Βοηθά Να Λύσετε:** Πρόσβαση στο περιβάλλον του βοηθού της σουίτας επιφάνειας εργασίας.

**Περιγραφή:** Τοπικό περιβάλλον βοηθού για αλληλεπίδραση με τη σουίτα DedSec· δεν πιστοποιείται πλήρης ισοδυναμία με άλλους φωνητικούς βοηθούς.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-fk_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-fk_0.2.6_all.deb)

**SHA-256:** `3f940e8ed8d2261bdbcaf3145f8cd1e80be5dd84710d6ce2611d3bdb7dd77c43`

</details>

<details>
<summary>DedSec Transfer</summary>

**Τι Βοηθά Να Λύσετε:** Μεταφορά αρχείων μεταξύ εξουσιοδοτημένων συσκευών.

**Περιγραφή:** Βοηθητικό εργαλείο μεταφοράς αρχείων μεταξύ συσκευών που ελέγχει ο χρήστης ή με την άδεια του παραλήπτη.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-transfer_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-transfer_0.2.6_all.deb)

**SHA-256:** `36596b076547d312ae4681962a8a92db90bada8cea07cf36f25523411aa79c1d`

</details>

<details>
<summary>Offline Survival Project</summary>

**Τι Βοηθά Να Λύσετε:** Πρόσβαση σε πληροφορίες αναφοράς χωρίς σύνδεση στο διαδίκτυο.

**Περιγραφή:** Δίγλωσση βάση γνώσεων εκτός σύνδεσης και τοπικό Command Center με πλοήγηση και αναζήτηση. Το υλικό αναφοράς δεν αντικαθιστά τις οδηγίες επαγγελματιών σε έκτακτες ανάγκες.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-survival_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-survival_0.2.6_all.deb)

**SHA-256:** `95003d7a120d2a65f9c9282e88f73e29eb5900f8bfc653f742748421d364cfc2`

</details>

<details>
<summary>DedSec Scripts Reader</summary>

**Τι Βοηθά Να Λύσετε:** Μελέτησε τον κώδικα και τις επεξηγήσεις DedSec σε Linux.

**Περιγραφή:** Εφαρμογή υπολογιστή για τον κατάλογο scripts DedSec και τις διαθέσιμες εκδόσεις πηγής εκτός σύνδεσης. Χρειάζεται το αντίστοιχο runtime 0.2.6.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-reader_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-reader_0.2.6_all.deb)

**SHA-256:** `cefee9bb1a9a3a2bac9dddac667612dba6fc8cb5821a015a03bbb2e0443ef669`

</details>

<details>
<summary>Αντίγραφα Savior</summary>

**Τι Βοηθά Να Λύσετε:** Επαλήθευσε ή επανάφερε φορητά αντίγραφα και ετοίμασε επαναλαμβανόμενες εργασίες.

**Περιγραφή:** Εφαρμογή υπολογιστή για φορητά αντίγραφα ασφαλείας και ροές εργασιών αντιγράφων. Χρειάζεται το αντίστοιχο runtime 0.2.6.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-savior_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.149-test-52614835104/dedsec-savior_0.2.6_all.deb)

**SHA-256:** `79156da1d9d3ffffb54e0ecea03320b5090f605e21277a47fa50fbe4842af404`

</details>

