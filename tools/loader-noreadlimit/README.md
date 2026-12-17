# RK3326 loader without the 32 MB read limit

`rk3326_loader_v2.12.140-noreadlimit.bin` is Rockchip's `rk3326_loader_v2.12.140.bin`
(DDR init v2.12 at 333 MHz, miniloader v1.40) with a patched **usbplug** v1.42.

In Maskrom mode the stock usbplug answers every read at or beyond sector 0x10000 (32 MB) with
`0xCC` bytes. One instruction sets that limit; `patch_usbplug.py` changes it to `0xFFFFFFFF`, so the
whole eMMC can be read.

The loader only runs in RAM (`rkdeveloptool db`). Nothing is written to the panel unless you
flash a loader yourself (`rkdeveloptool ul` / `upgrade_tool ul`).

```sh
# panel in Maskrom mode: from Loader mode `rkdeveloptool rd 3`, or the D0 pad grounded at reset
sudo rkdeveloptool db rk3326_loader_v2.12.140-noreadlimit.bin
sudo rkdeveloptool rl 0 15269888 nspanel-stock-full.img
sudo rkdeveloptool rd
```

U-Boot's own download mode (Loader mode) keeps its 32 MB read limit; use Maskrom for backups.
