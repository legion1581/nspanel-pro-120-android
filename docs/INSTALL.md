# Installing

The first install is done over USB with the panel in Rockchip **Loader** mode. After that, updates
come over Wi-Fi (*Settings → System → Firmware update*).

Installing erases the panel. The per-device data in Rockchip's vendor storage (Wi-Fi/Bluetooth MAC,
serial number) is not touched.

## What you need

- The panel open, with USB data and the **Loader** pad (marked UBOOT) reachable.
- A computer with Rockchip's tools:
  - Linux: `rkdeveloptool` (backup and restore) and `upgrade_tool` (flashing `update.img`)
  - Windows: `RKDevTool` and Rockchip's `DriverAssistant`
- `nspanel-pro-120-android-vX.Y-update.img.zip` from the [releases](../../../releases), unzipped:
  the newest release that has one. Later releases may carry only an OTA package; the panel installs
  those itself after the first boot.

## 1. Enter Loader mode

U-Boot enters download mode when it sees the Loader key held at reset. On the NSPanel Pro 120
that key is the **Loader** pad (marked UBOOT): pulled to ground, it reads as a pressed button.

1. Connect the panel's USB to the computer.
2. Hold the Loader pad to ground and power the panel on (or reset it with the NRST pad). Keep the
   pad grounded for about two more seconds.
3. `rkdeveloptool ld` now lists a *Loader* device (USB `2207:330d`).

If the panel already runs this firmware, `adb reboot loader` does the same without opening it.

## 2. Back up Sonoff's firmware

Make a complete image of the eMMC before anything else, and keep it safe. It is the only way back
to the stock firmware.

Loader mode can only read the first 32 MB (everything beyond comes back as `0xCC` bytes), so the
backup is read in **Maskrom** mode with the loader from
[`tools/loader-noreadlimit`](../tools/loader-noreadlimit). Loader mode can send the panel there:

```sh
sudo rkdeveloptool rd 3                                    # Loader -> Maskrom
sudo rkdeveloptool ld                                      # now lists a Maskrom device
sudo rkdeveloptool db tools/loader-noreadlimit/rk3326_loader_v2.12.140-noreadlimit.bin
sudo rkdeveloptool rl 0 15269888 nspanel-stock-full.img    # 7.8 GB, about 15 min
sudo rkdeveloptool rd                                      # restart
```

If `db` reports a failure, run it again: the first try sometimes comes a moment too early. If
`rd 3` does not bring up Maskrom, ground the **D0** pad at reset instead
([Loader and Maskrom pads](https://robolegion.com/sonoff-nspanel-pro-120-loader-and-maskrom-mode-2/)).

Then enter Loader mode again as in step 1.

## 3. Flash

Linux:

```sh
sudo upgrade_tool uf update.img
```

Windows: in `RKDevTool` open *Upgrade Firmware*, choose *Firmware* → `update.img`, then *Upgrade*.

The tool writes all partitions, including a copy of the firmware for recovery's *Restore
firmware*, and restarts the panel. The first boot takes about three minutes; the apps (Fennec,
NewPipe, F-Droid, Aurora Store) are installed during the first minute after the home screen
appears.

## 4. First start

1. Connect to Wi-Fi.
2. Optional: *Settings → Phone* for a SIP account, *Settings → Zigbee* for the radio.
3. *Settings → System → Firmware update* shows the installed version and checks for newer ones.

## Going back to stock

Enter Loader mode as in step 1, switch to Maskrom with `rkdeveloptool rd 3`, then write the backup back:

```sh
sudo rkdeveloptool db tools/loader-noreadlimit/rk3326_loader_v2.12.140-noreadlimit.bin
sudo rkdeveloptool wl 0 nspanel-stock-full.img
sudo rkdeveloptool rd
```

## If the panel does not boot

1. **Recovery opens by itself** after 5 boots that never reach the home screen, or when Android
   keeps crashing. You can also force it: power-cycle the panel 5 times, each time before the home
   screen appears. In the menu, tap a row to highlight it and double-tap or hold it to run it.
2. **Restore firmware** reinstalls the copy of the firmware kept on the panel (the version that
   was installed last). Apps and data are kept. Then choose *Reboot system now*.
3. **Wipe data/factory reset** if the firmware is fine but your data is the problem. This erases
   apps and settings.
4. **Over USB:** *Apply update from ADB*, then `adb sideload nspanel-pro-120-android-vX.Y-ota.zip`
   from a computer.

If even recovery does not start, hold the Loader pad at reset as in step 1. U-Boot then skips its memory training and goes straight
to download mode, so this works even if a boot hangs with stripes on the screen. Flash `update.img`
again from there.
