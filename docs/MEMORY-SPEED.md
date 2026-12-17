# Memory speed

The panel's RAM is a CXMT **CXDB4ABAM-MK** LPDDR4X (2 GB, two dies, 32-bit), rated
**3733 MT/s (1866 MHz)**. Sonoff's firmware runs it at up to 786 MHz and Rockchip's default Android
configuration at 666 MHz. This build runs it at **1056 MHz** (2112 MT/s).

## How the speed is set on the RK3326-S

The RK3326-S (the SoC revision in this panel) trains LPDDR4 at a few fixed **frequency set
points**. They come from the `lpddr4_params` node of the kernel device tree:

| Property | Meaning |
|---|---|
| `freq_0` | final speed after boot |
| `freq_1` … `freq_3` | further speeds the memory may switch to |

U-Boot's `dmc_fsp` driver reads them from the kernel DTB and asks the trusted firmware (bl31) to
train each one. bl31 then only accepts speed changes to a trained set point (±25 MHz), so the
kernel's `dmc` OPP table must list exactly those speeds. Rockchip's `ddrbin_tool` cannot change the
speed on this SoC, and the LPDDR4-capable `ddr.bin` blobs in rkbin all initialise at 333 MHz; only the
set points matter.

This build uses set points 1056 / 194 / 328 / 1056 MHz and pins the memory at 1056 with the
`performance` governor. The memory controller rail runs at 1.0 V, as in Sonoff's firmware.

## Measurements

Copy bandwidth (`stressapptest`) scales almost linearly with the memory clock:

| Memory clock | Copy bandwidth |
|---|---|
| 194 MHz | 812 MB/s |
| 328 MHz | 1,534 MB/s |
| 1056 MHz | 4,650 MB/s |

Higher set points on one test unit:

| Set point | vdd_logic | Result |
|---|---|---|
| 1056 MHz | 1.0 V | trains; 40 min and 15 min `stressapptest`, 0 errors |
| 1200 MHz | 1.0 V | trains; 5 min `stressapptest`, 0 errors |
| 1260 MHz | 1.0 V | trains |
| 1296 MHz | 1.0 V | U-Boot hangs during training |
| 1333 MHz | 1.0 / 1.05 / 1.1 V | U-Boot hangs during training |

The limit is the SoC's memory interface and the board, not the RAM chip, and more voltage does not
move it. It differs from unit to unit, so this build stays at **1056 MHz**: the top of Rockchip's
validated table for the RK3326-S, about 18% below where the test unit failed.

## Why the speed is pinned

Letting the speed switch at run time (`dmc_ondemand` between 786 and 1056 MHz) hung the panel after
about half an hour idle: an RCU stall with the CPU frequency thread stuck. Both memory and CPU
frequency changes go through bl31. A 786 MHz set point also hung one boot during training. Pinned at
1056 MHz the panel has shown neither problem, and frame times are better (99th percentile 23–29 ms
against 40 ms with switching).

## The recovery safety net

U-Boot trains the set points in `board_init()`, before `board_late_init()` reads the Loader key.
A set point that cannot train therefore used to hang the panel before the key could rescue it. The
U-Boot in this firmware checks the key first and skips the training
while it is held, so download mode is always reachable.
