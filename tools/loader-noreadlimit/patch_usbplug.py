#!/usr/bin/env python3
"""Remove the 32 MB read limit from Rockchip's RK3326 usbplug (rkbin rk3326_usbplug_v1.42.bin).

The usbplug is the code `rkdeveloptool db` / `upgrade_tool` run in Maskrom. At init it sets a
read limit of 0x10000 sectors (32 MB); any rockusb read at or past it is answered with 0xCC
(memsets at 0x92c4 / 0x94f4, guarded by `cmp lba, limit; b.hs`). This patches the init
`mov w13, #0x10000` at file offset 0x8734 into `mov w13, #0xffffffff`.

usage: patch_usbplug.py rk3326_usbplug_v1.42.bin out.bin
then:  boot_merger RK3326MINIALL-noreadlimit.ini   (rkbin/tools; ini points at out.bin)
"""
import struct, sys
src, out = sys.argv[1:3]
b = bytearray(open(src, "rb").read())
OFF, OLD, NEW = 0x8734, 0x52A0002D, 0x1280000D
cur = struct.unpack_from("<I", b, OFF)[0]
if cur != OLD:
    sys.exit(f"unexpected instruction {cur:#010x} at {OFF:#x} (not usbplug v1.42?)")
struct.pack_into("<I", b, OFF, NEW)
open(out, "wb").write(b)
print("patched", out)
