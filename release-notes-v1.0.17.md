### Performance update

- Faster lossless card artwork decoding. Full-card imagery and the compressed artwork format are unchanged.
- Faster low-level graphics transfers and comparisons. No card effects, card pool or AI logic changed.
- Updated title screen version to 1.0.17.

In standard mGBA tests, the first visible card preview moved from a median of 13 to 10 frames. Measured decoder cycle use fell roughly 38–40% in the tested preview and full-card-view workloads. Graphics routines also use fewer cycles. These are workload-specific improvements, not a change to the display refresh rate or a device-wide FPS guarantee.

Existing saves are compatible; back up your save before patching. Timing-sensitive input or random draws can differ after the performance update. The 32 MiB ROM does not require a modified emulator.

- **New install:** apply the one-stop BPS to the original USA ROM.
- **Updating v1.0.16:** apply the incremental BPS to your already-patched ROM.

Only patches and the installer are distributed.
