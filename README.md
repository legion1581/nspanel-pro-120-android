# Android 13 for the Sonoff NSPanel Pro 120

![Android 13 on the Sonoff NSPanel Pro 120](docs/images/hero-v2.jpg)

A clean Android 13 (AOSP, no Google services) for the **Sonoff NSPanel Pro 120**, with every part
of the panel working: Zigbee radio, light and proximity sensors, speaker and microphones, and a
SIP phone built into Android's own dialer. Updates arrive over Wi-Fi from this repository's
releases.

| | |
|---|---|
| Device | Sonoff NSPanel Pro 120 (portrait 750×1334) |
| SoC | Rockchip RK3326-S, 4× Cortex-A35 @ 1.5 GHz, Mali-G31 @ 520 MHz |
| Memory | 2 GB LPDDR4X @ **1056 MHz** (Sonoff stock: 786), 8 GB eMMC |
| Radio | EFR32MG21 Zigbee / Thread |
| Build | Android 13 (`TQ3C.230805.001.B2`), userdebug |

> [!WARNING]
> Installing replaces Sonoff's firmware and erases the panel. Make a full backup first
> ([docs/INSTALL.md](docs/INSTALL.md)). Only for the **NSPanel Pro 120**: other NSPanel models use
> different hardware.

## What works

<p align="center"><img src="docs/images/home.gif" width="360" alt="Home screen, app drawer, status bar and Quick Settings"></p>

- **Zigbee:** radio status in the status bar and a Quick Settings tile. *Settings → Zigbee* shows
  the radio, runs a TCP bridge for Home Assistant ZHA / Zigbee2MQTT (`socket://<panel>:6638`) and
  flashes radio firmware: Zigbee router, NCP (EZSP), Multi-PAN RCP, OpenThread RCP, or Zigbee + Thread.
- **Sensors:** *Settings → Display → Light sensor* (auto-brightness, calibration) and
  *Proximity sensor* (wake the screen when someone comes close).
- **Phone:** a SIP account in *Settings → Phone* turns the panel into a real phone line: the
  Phone app dials, incoming calls ring and wake the screen, call log and contacts work. Built on
  Android Telecom and the Linphone SDK; runs as a system service that can't be swiped away.
- **Firmware updates:** *Settings → System → Firmware update* checks this repository's releases,
  downloads the update, verifies its signature and installs it. Apps and settings are kept.
- **Audio:** speaker volume raised to the codec's limit, and seven ringtones tuned to the
  speaker's measured response.
- **Performance:** memory at 1056 MHz (the top of Rockchip's validated range for the RK3326-S),
  GPU at 520 MHz, CPU at 1512 MHz.
- **Video:** H.264 is hardware-decoded up to 1080p. The RK3326 has no VP9 or AV1 decoder, so the
  image preinstalls NewPipe (a YouTube client that defaults to H.264) and Fennec (Firefox, set up
  to refuse VP9/AV1 so YouTube serves H.264). Both can be uninstalled.
- **Home screen:** the stock launcher with a clock widget top right, Fennec and NewPipe bottom
  left, and a cleaner search bar. Fennec is the default browser.
- **App stores:** F-Droid (open-source apps) and Aurora Store (Google Play apps, anonymous login)
  are preinstalled and can be uninstalled.
- **Full screen:** *Settings → Display → System bars* hides the status bar and/or the
  navigation bar in every app; a swipe from the screen edge shows them for a few seconds.
- **Recovery you can use on the wall:** a touch menu (tap to highlight, double-tap or hold to
  run). It opens by itself after 5 boots that never reach the home screen, or when Android
  crash-loops, and also from *Settings → System → Firmware update → Restart into recovery*.
- **Firmware backup:** a 1 GiB partition holds a copy of the installed firmware (filled by the
  USB image and after every update). *Restore firmware* in recovery reinstalls it, keeping apps
  and data.
- **Download-mode safety net:** holding the Loader contact at power-on always reaches download
  mode, even if a bad memory setting would hang the boot.

## Install and update

- **First install** (from Sonoff's firmware, or to recover): flash `update.img` over USB. See
  [docs/INSTALL.md](docs/INSTALL.md). The USB image comes with the full releases (v1.13 first);
  later releases may carry only an OTA package.
- **Updates:** *Settings → System → Firmware update* downloads the newest release's OTA package
  (`*-ota.zip`) and installs it with apps and data kept.
- **adb** is off. Turn on *USB debugging* or *Wireless debugging* in *Settings → System →
  Developer options* (tap *Build number* seven times to show it), then accept your computer's key on
  the panel.

## Known limitations

- `userdebug` build with SELinux in permissive mode.
- No Google Play services, so "Sign in with Google" inside apps does not work; use the app's own
  login.
- Memory speed stays pinned at 1056 MHz: switching between speeds at run time hung the panel.
- APEX modules keep AOSP's test signatures (only the system image and OTA use the release key).

## If something goes wrong

See [docs/INSTALL.md](docs/INSTALL.md#if-the-panel-does-not-boot): recovery, *Restore firmware*,
and the USB way back.

## More

[docs/MEMORY-SPEED.md](docs/MEMORY-SPEED.md) explains how the memory speed is set and what was
measured.

## Credits

Made by [RoboLegion](https://robolegion.com). Built on Rockchip's Android 13 SDK, AOSP, the
Linphone SDK and Silicon Labs' Simplicity SDK.

## Licenses

The firmware image is a bundle of software from many projects, each under its own license:

| Component | License |
|---|---|
| Android 13 (AOSP) | Apache 2.0, with some BSD/MIT parts |
| Linux kernel 5.10, U-Boot | GPL-2.0 |
| Linphone SDK 5.5 (used by the phone app) | GPL-3.0 |
| Fennec | MPL 2.0 |
| NewPipe, F-Droid, Aurora Store | GPL-3.0 |
| Rockchip boot loaders, DDR init, BL31/OP-TEE, Mali GPU driver | Rockchip, binary only |
| Zigbee/Thread radio firmware | Silicon Labs SDK license (the stock NCP image is Sonoff's) |

RoboLegion's own parts (the panel apps, scripts, tools and docs in this repo) are under the
[MIT License](LICENSE).
