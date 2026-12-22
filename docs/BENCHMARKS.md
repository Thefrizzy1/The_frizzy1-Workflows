# Benchmarks: the same workflows on a 4 GB laptop and a 12 GB desktop

Every number here was measured on the creator's own machines with the bench-suite harness (one job at a time, wall
time from queue to output, VRAM from nvidia-smi in MiB, system RAM and swap in GB). Quality isn't scored here: the
outputs are in the videos.

- **Laptop:** ASUS Zephyrus M16 · RTX 3050 Ti Laptop **4 GB** · i7-12700H · 16 GB RAM
- **Desktop:** RTX 3060 **12 GB** · Ryzen 5 5600X · 32 GB RAM
- **Server (round 4 only):** RTX PRO 4000 Blackwell **24 GB** · 64 GB RAM

## Round 8 (2026-12-06): MiniMax H3 Ultimate v2.7.0 (Speed dropdown), the pi-H3 beta and Pika H3 Flex v3.0.0 on the RTX 3060, models on the NVMe
Desktop: RTX 3060 12 GB, Ryzen 5 5600X, 32 GB RAM, ComfyUI 0.47.0 portable, `--use-ck-attention --cache-classic`,
**every model file read from the NVMe SSD**. Every job is the saved workflow file loaded in the ComfyUI frontend and
exported from there (`graphToPrompt`), with only the settings in the row changed. Seed 42, and for some settings seed 43
straight after ("again"). The jobs ran one after another without unloading, so a first run often found H3 and the text
encoder loaded from the job before. Time = ComfyUI execution start to finish; VRAM = whole GPU, highest `nvidia-smi`
reading per second; RAM = the ComfyUI process. 5 s clips, 24 fps with sound; every output checked for 124 frames,
24 fps, sound and size. Outputs compared frame by frame (`framemd5`) and by the decoded sound: Ultimate v2.7.0's
default = v2.6.0, its Pika choices = Pika H3 Flex v2.1.0; the pi-H3 beta's pi-H3 choices = pi-H3 v1.2.0, its MiniMax turbo and Pika choices = Ultimate v2.7.0; Pika H3 Flex v3.0.0 = Ultimate v2.7.0's Pika choices.

| Workflow | Job | Output | Time | Peak VRAM | Peak RAM |
|---|---|---|---|---|---|
| minimax/h3-ultimate-12gb v2.6.0 | T2V, Megapixels 0.9, RelayVSR 2x, Turbo on, seed 42 | 1280x736, 124 frames | 1:52 | 11619 MiB | 19.25 GB |
| minimax/h3-ultimate-12gb v2.6.0 | R2V, 2 pictures, 0.9, RelayVSR 2x, Turbo on, seed 42 | 1280x736, 124 frames | 1:23 | 11648 MiB | 19.8 GB |
| minimax/h3-ultimate-12gb v2.7.0 | T2V, Megapixels 0.9, RelayVSR 2x (the default), MiniMax turbo, seed 42 | 1280x736, 124 frames | 1:50 | 11605 MiB | 19.22 GB |
| minimax/h3-ultimate-12gb v2.7.0 | T2V, Megapixels 0.9, RelayVSR 2x (the default), MiniMax turbo, seed 43, again | 1280x736, 124 frames | 1:39 | 11607 MiB | 19.7 GB |
| minimax/h3-ultimate-12gb v2.7.0 | T2V, Megapixels 0.9, RelayVSR 2x (the default), Pika Flex, seed 42 | 1280x736, 124 frames | 1:30 | 11607 MiB | 18.84 GB |
| minimax/h3-ultimate-12gb v2.7.0 | T2V, Megapixels 0.9, RelayVSR 2x (the default), Pika Flex, seed 43, again | 1280x736, 124 frames | 1:21 | 11629 MiB | 19.21 GB |
| minimax/h3-ultimate-12gb v2.7.0 | T2V, Megapixels 0.9, RelayVSR 2x (the default), Pika Flex Turbo, seed 42 | 1280x736, 124 frames | 1:12 | 11585 MiB | 19.14 GB |
| minimax/h3-ultimate-12gb v2.7.0 | T2V, Megapixels 0.9, RelayVSR 2x (the default), Pika Flex Turbo, seed 43, again | 1280x736, 124 frames | 1:02 | 11584 MiB | 19.76 GB |
| minimax/h3-ultimate-12gb v2.7.0 | T2V, Megapixels 0.9, RelayVSR 2x (the default), None (20 steps), seed 42 | 1280x736, 124 frames | 2:59 | 11619 MiB | 17.46 GB |
| minimax/h3-ultimate-12gb v2.7.0 | T2V, Megapixels 0.4, Upscale Off, MiniMax turbo, seed 42 | 864x480, 124 frames | 2:33 | 11634 MiB | 17.34 GB |
| minimax/h3-ultimate-12gb v2.7.0 | T2V, Megapixels 0.4, Upscale Off, MiniMax turbo, seed 43, again | 864x480, 124 frames | 2:23 | 11601 MiB | 17.32 GB |
| minimax/h3-ultimate-12gb v2.7.0 | T2V, Megapixels 0.4, Upscale Off, Pika Flex, seed 42 | 864x480, 124 frames | 2:02 | 11614 MiB | 16.79 GB |
| minimax/h3-ultimate-12gb v2.7.0 | T2V, Megapixels 0.4, Upscale Off, Pika Flex, seed 43, again | 864x480, 124 frames | 1:53 | 11725 MiB | 16.77 GB |
| minimax/h3-ultimate-12gb v2.7.0 | T2V, Megapixels 0.4, Upscale Off, Pika Flex Turbo, seed 42 | 864x480, 124 frames | 1:31 | 11622 MiB | 16.34 GB |
| minimax/h3-ultimate-12gb v2.7.0 | T2V, Megapixels 0.4, Upscale Off, Pika Flex Turbo, seed 43, again | 864x480, 124 frames | 1:20 | 11613 MiB | 16.34 GB |
| minimax/h3-ultimate-12gb v2.7.0 | I2V, a square picture as first frame, 0.9, RelayVSR 2x, MiniMax turbo, seed 42 | 960x960, 124 frames | 1:52 | 11630 MiB | 17.89 GB |
| minimax/h3-ultimate-12gb v2.7.0 | I2V, a square picture as first frame, 0.9, RelayVSR 2x, MiniMax turbo, seed 43, again | 960x960, 124 frames | 1:39 | 11611 MiB | 17.57 GB |
| minimax/h3-ultimate-12gb v2.7.0 | I2V, a square picture as first frame, 0.9, RelayVSR 2x, Pika Flex, seed 42 | 960x960, 124 frames | 1:23 | 11612 MiB | 17.38 GB |
| minimax/h3-ultimate-12gb v2.7.0 | I2V, a square picture as first frame, 0.9, RelayVSR 2x, Pika Flex, seed 43, again | 960x960, 124 frames | 1:22 | 11609 MiB | 17.35 GB |
| minimax/h3-ultimate-12gb v2.7.0 | I2V, a square picture as first frame, 0.9, RelayVSR 2x, Pika Flex Turbo, seed 42 | 960x960, 124 frames | 1:05 | 11638 MiB | 17.82 GB |
| minimax/h3-ultimate-12gb v2.7.0 | I2V, a square picture as first frame, 0.9, RelayVSR 2x, Pika Flex Turbo, seed 43, again | 960x960, 124 frames | 1:07 | 11624 MiB | 17.49 GB |
| minimax/h3-ultimate-12gb v2.7.0 | Last frame, 0.9, RelayVSR 2x, MiniMax turbo, seed 42 | 1280x736, 124 frames | 1:59 | 11607 MiB | 17.66 GB |
| minimax/h3-ultimate-12gb v2.7.0 | Last frame, 0.9, RelayVSR 2x, MiniMax turbo, seed 43, again | 1280x736, 124 frames | 1:40 | 11601 MiB | 17.87 GB |
| minimax/h3-ultimate-12gb v2.7.0 | Last frame, 0.9, RelayVSR 2x, Pika Flex, seed 42 | 1280x736, 124 frames | 1:23 | 11604 MiB | 17.89 GB |
| minimax/h3-ultimate-12gb v2.7.0 | Last frame, 0.9, RelayVSR 2x, Pika Flex Turbo, seed 42 | 1280x736, 124 frames | 1:04 | 11623 MiB | 18.78 GB |
| minimax/h3-ultimate-12gb v2.7.0 | First + last frame (a 16:9 first frame), 0.9, RelayVSR 2x, MiniMax turbo, seed 42 | 1312x736, 124 frames | 2:06 | 11638 MiB | 17.99 GB |
| minimax/h3-ultimate-12gb v2.7.0 | First + last frame (a 16:9 first frame), 0.9, RelayVSR 2x, MiniMax turbo, seed 43, again | 1312x736, 124 frames | 1:54 | 11613 MiB | 17.91 GB |
| minimax/h3-ultimate-12gb v2.7.0 | First + last frame (a 16:9 first frame), 0.9, RelayVSR 2x, Pika Flex, seed 42 | 1312x736, 124 frames | 1:33 | 11630 MiB | 17.71 GB |
| minimax/h3-ultimate-12gb v2.7.0 | First + last frame (a 16:9 first frame), 0.9, RelayVSR 2x, Pika Flex Turbo, seed 42 | 1312x736, 124 frames | 1:13 | 11608 MiB | 17.48 GB |
| minimax/h3-ultimate-12gb v2.7.0 | R2V, 2 reference pictures, 0.9, RelayVSR 2x, MiniMax turbo, seed 42 | 1280x736, 124 frames | 1:23 | 11631 MiB | 17.78 GB |
| minimax/h3-ultimate-12gb v2.7.0 | R2V, 2 reference pictures, 0.9, RelayVSR 2x, MiniMax turbo, seed 43, again | 1280x736, 124 frames | 1:08 | 11602 MiB | 18.53 GB |
| minimax/h3-ultimate-12gb v2.7.0 | R2V, 2 reference pictures, 0.9, RelayVSR 2x, Pika Flex, seed 42 | 1280x736, 124 frames | 1:27 | 11580 MiB | 19.49 GB |
| minimax/h3-ultimate-12gb v2.7.0 | R2V, 2 reference pictures, 0.9, RelayVSR 2x, Pika Flex, seed 43, again | 1280x736, 124 frames | 1:28 | 11582 MiB | 18.66 GB |
| minimax/h3-ultimate-12gb v2.7.0 | R2V, 2 reference pictures, 0.9, RelayVSR 2x, Pika Flex Turbo, seed 42 | 1280x736, 124 frames | 1:07 | 11597 MiB | 18.62 GB |
| minimax/h3-ultimate-12gb v2.7.0 | R2V, 2 reference pictures, 0.9, RelayVSR 2x, Pika Flex Turbo, seed 43, again | 1280x736, 124 frames | 1:07 | 11630 MiB | 18.33 GB |
| minimax/h3-ultimate-12gb v2.7.0 | R2V, 2 reference pictures, 0.4, Upscale Off, MiniMax turbo, seed 42 | 864x480, 124 frames | 1:45 | 11621 MiB | 15.74 GB |
| minimax/h3-ultimate-12gb v2.7.0 | R2V, 2 reference pictures, 0.4, Upscale Off, Pika Flex, seed 42 | 864x480, 124 frames | 2:06 | 11789 MiB | 15.81 GB |
| minimax/h3-ultimate-12gb v2.7.0 | R2V, 2 reference pictures, 0.4, Upscale Off, Pika Flex Turbo, seed 42 | 864x480, 124 frames | 1:30 | 11699 MiB | 16.15 GB |
| minimax/h3-ultimate-12gb v2.7.0 | Multiframe, 3 guide frames, 0.9, RelayVSR 2x, MiniMax turbo, seed 42 | 1280x736, 124 frames | 1:20 | 11591 MiB | 17.61 GB |
| minimax/h3-ultimate-12gb v2.7.0 | Multiframe, 3 guide frames, 0.9, RelayVSR 2x, MiniMax turbo, seed 43, again | 1280x736, 124 frames | 1:07 | 11630 MiB | 18.15 GB |
| minimax/h3-ultimate-12gb v2.7.0 | Multiframe, 3 guide frames, 0.9, RelayVSR 2x, Pika Flex, seed 42 | 1280x736, 124 frames | 1:25 | 11598 MiB | 18.35 GB |
| minimax/h3-ultimate-12gb v2.7.0 | Multiframe, 3 guide frames, 0.9, RelayVSR 2x, Pika Flex Turbo, seed 42 | 1280x736, 124 frames | 1:06 | 11629 MiB | 18.17 GB |
| minimax/h3-ultimate-12gb v2.7.0 | ControlNet (pose), 0.9, RelayVSR 2x, MiniMax turbo, seed 42 | 1280x736, 124 frames | 3:24 | 11580 MiB | 17.9 GB |
| minimax/h3-ultimate-12gb v2.7.0 | ControlNet (pose), 0.9, RelayVSR 2x, MiniMax turbo, seed 43, again | 1280x736, 124 frames | 1:31 | 11593 MiB | 7.73 GB |
| minimax/h3-ultimate-12gb v2.7.0 | ControlNet (pose), 0.9, RelayVSR 2x, Pika Flex, seed 42 | 1280x736, 124 frames | 1:50 | 11672 MiB | 7.95 GB |
| minimax/h3-ultimate-12gb v2.7.0 | ControlNet (pose), 0.9, RelayVSR 2x, Pika Flex Turbo, seed 42 | 1280x736, 124 frames | 1:29 | 11602 MiB | 8.0 GB |
| minimax/h3-ultimate-12gb v2.7.0 | Extend a 5 s clip, 0.9, RelayVSR 2x, MiniMax turbo, seed 42 | 1280x736, 124 frames | 2:25 | 11632 MiB | 17.99 GB |
| minimax/h3-ultimate-12gb v2.7.0 | Extend a 5 s clip, 0.9, RelayVSR 2x, MiniMax turbo, seed 43, again | 1280x736, 124 frames | 1:51 | 11621 MiB | 18.84 GB |
| minimax/h3-ultimate-12gb v2.7.0 | Extend a 5 s clip, 0.9, RelayVSR 2x, Pika Flex, seed 42 | 1280x736, 124 frames | 1:30 | 11592 MiB | 18.85 GB |
| minimax/h3-ultimate-12gb v2.7.0 | Extend a 5 s clip, 0.9, RelayVSR 2x, Pika Flex Turbo, seed 42 | 1280x736, 124 frames | 1:09 | 11626 MiB | 19.21 GB |
| minimax/pi-h3-12gb v2.0.0-beta | T2V, Megapixels 0.9, RelayVSR 2x (the default), pi-H3 4 steps, seed 42 | 1280x736, 124 frames | 1:19 | 11720 MiB | 20.12 GB |
| minimax/pi-h3-12gb v2.0.0-beta | T2V, Megapixels 0.9, RelayVSR 2x (the default), pi-H3 4 steps, seed 43, again | 1280x736, 124 frames | 0:59 | 11834 MiB | 13.59 GB |
| minimax/pi-h3-12gb v2.0.0-beta | T2V, Megapixels 0.9, RelayVSR 2x (the default), pi-H3 2 steps, seed 42 | 1280x736, 124 frames | 1:02 | 11611 MiB | 16.82 GB |
| minimax/pi-h3-12gb v2.0.0-beta | T2V, Megapixels 0.9, RelayVSR 2x (the default), pi-H3 2 steps, seed 43, again | 1280x736, 124 frames | 0:39 | 11615 MiB | 13.85 GB |
| minimax/pi-h3-12gb v2.0.0-beta | T2V, Megapixels 0.9, RelayVSR 2x (the default), MiniMax turbo, seed 42 | 1280x736, 124 frames | 1:53 | 11647 MiB | 23.13 GB |
| minimax/pi-h3-12gb v2.0.0-beta | T2V, Megapixels 0.9, RelayVSR 2x (the default), Pika Flex, seed 42 | 1280x736, 124 frames | 1:20 | 11598 MiB | 21.65 GB |
| minimax/pi-h3-12gb v2.0.0-beta | T2V, Megapixels 0.9, RelayVSR 2x (the default), Pika Flex Turbo, seed 42 | 1280x736, 124 frames | 1:02 | 11616 MiB | 22.43 GB |
| minimax/pi-h3-12gb v2.0.0-beta | T2V, Megapixels 0.4, Upscale Off, pi-H3 4 steps, seed 42 | 864x480, 124 frames | 1:22 | 11725 MiB | 20.01 GB |
| minimax/pi-h3-12gb v2.0.0-beta | T2V, Megapixels 0.4, Upscale Off, pi-H3 4 steps, seed 43, again | 864x480, 124 frames | 1:01 | 11617 MiB | 20.06 GB |
| minimax/pi-h3-12gb v2.0.0-beta | T2V, Megapixels 0.4, Upscale Off, pi-H3 2 steps, seed 42 | 864x480, 124 frames | 0:46 | 11610 MiB | 13.33 GB |
| minimax/pi-h3-12gb v2.0.0-beta | T2V, Megapixels 0.4, Upscale Off, pi-H3 2 steps, seed 43, again | 864x480, 124 frames | 0:34 | 11621 MiB | 13.76 GB |
| minimax/pi-h3-12gb v2.0.0-beta | T2V, Megapixels 0.4, Upscale Off, MiniMax turbo, seed 42 | 864x480, 124 frames | 2:34 | 11675 MiB | 14.47 GB |
| minimax/pi-h3-12gb v2.0.0-beta | T2V, Megapixels 0.4, Upscale Off, Pika Flex, seed 42 | 864x480, 124 frames | 1:53 | 11653 MiB | 13.41 GB |
| minimax/pi-h3-12gb v2.0.0-beta | T2V, Megapixels 0.4, Upscale Off, Pika Flex Turbo, seed 42 | 864x480, 124 frames | 1:22 | 11615 MiB | 12.32 GB |
| minimax/pi-h3-12gb v2.0.0-beta | I2V, a square picture as first frame, 0.9, RelayVSR 2x, pi-H3 4 steps, seed 42 | 960x960, 124 frames | 1:28 | 11668 MiB | 21.41 GB |
| minimax/pi-h3-12gb v2.0.0-beta | I2V, a square picture as first frame, 0.9, RelayVSR 2x, pi-H3 4 steps, seed 43, again | 960x960, 124 frames | 0:58 | 11781 MiB | 10.06 GB |
| minimax/pi-h3-12gb v2.0.0-beta | I2V, a square picture as first frame, 0.9, RelayVSR 2x, pi-H3 2 steps, seed 42 | 960x960, 124 frames | 1:09 | 11643 MiB | 17.07 GB |
| minimax/pi-h3-12gb v2.0.0-beta | I2V, a square picture as first frame, 0.9, RelayVSR 2x, pi-H3 2 steps, seed 43, again | 960x960, 124 frames | 0:44 | 11604 MiB | 17.54 GB |
| minimax/pi-h3-12gb v2.0.0-beta | I2V, a square picture as first frame, 0.9, RelayVSR 2x, MiniMax turbo, seed 42 | 960x960, 124 frames | 1:52 | 11592 MiB | 13.19 GB |
| minimax/pi-h3-12gb v2.0.0-beta | I2V, a square picture as first frame, 0.9, RelayVSR 2x, Pika Flex, seed 42 | 960x960, 124 frames | 1:21 | 11608 MiB | 13.03 GB |
| minimax/pi-h3-12gb v2.0.0-beta | I2V, a square picture as first frame, 0.9, RelayVSR 2x, Pika Flex Turbo, seed 42 | 960x960, 124 frames | 1:04 | 11601 MiB | 13.54 GB |
| minimax/pi-h3-12gb v2.0.0-beta | I2V, a square picture as first frame, 0.4, Upscale Off, pi-H3 4 steps, seed 42 | 640x640, 124 frames | 1:18 | 11619 MiB | 19.19 GB |
| minimax/pi-h3-12gb v2.0.0-beta | I2V, a square picture as first frame, 0.4, Upscale Off, pi-H3 2 steps, seed 42 | 640x640, 124 frames | 0:38 | 11593 MiB | 17.17 GB |
| minimax/pi-h3-12gb v2.0.0-beta | I2V, a square picture as first frame, 0.4, Upscale Off, MiniMax turbo, seed 42 | 640x640, 124 frames | 2:25 | 12000 MiB | 16.65 GB |
| minimax/pi-h3-12gb v2.0.0-beta | I2V, a square picture as first frame, 0.4, Upscale Off, Pika Flex, seed 42 | 640x640, 124 frames | 1:50 | 11605 MiB | 14.72 GB |
| minimax/pi-h3-12gb v2.0.0-beta | I2V, a square picture as first frame, 0.4, Upscale Off, Pika Flex Turbo, seed 42 | 640x640, 124 frames | 1:16 | 11602 MiB | 13.83 GB |
| minimax/pi-h3-12gb v2.0.0-beta | Last frame, 0.9, RelayVSR 2x, pi-H3 4 steps, seed 42 | 1280x736, 124 frames | 1:30 | 11621 MiB | 17.57 GB |
| minimax/pi-h3-12gb v2.0.0-beta | Last frame, 0.9, RelayVSR 2x, pi-H3 4 steps, seed 43, again | 1280x736, 124 frames | 1:00 | 11794 MiB | 16.77 GB |
| minimax/pi-h3-12gb v2.0.0-beta | Last frame, 0.9, RelayVSR 2x, pi-H3 2 steps, seed 42 | 1280x736, 124 frames | 0:51 | 11585 MiB | 13.08 GB |
| minimax/pi-h3-12gb v2.0.0-beta | First + last frame (a 16:9 first frame), 0.9, RelayVSR 2x, pi-H3 4 steps, seed 42 | 1312x736, 124 frames | 1:22 | 11722 MiB | 17.05 GB |
| minimax/pi-h3-12gb v2.0.0-beta | First + last frame (a 16:9 first frame), 0.9, RelayVSR 2x, pi-H3 4 steps, seed 43, again | 1312x736, 124 frames | 1:05 | 11770 MiB | 18.3 GB |
| minimax/pi-h3-12gb v2.0.0-beta | First + last frame (a 16:9 first frame), 0.9, RelayVSR 2x, pi-H3 2 steps, seed 42 | 1312x736, 124 frames | 0:56 | 11595 MiB | 16.98 GB |
| minimax/pi-h3-12gb v2.0.0-beta | R2V, 2 reference pictures, 0.9, RelayVSR 2x, pi-H3 4 steps, seed 42 | 1280x736, 124 frames | 1:31 | 11679 MiB | 20.46 GB |
| minimax/pi-h3-12gb v2.0.0-beta | R2V, 2 reference pictures, 0.9, RelayVSR 2x, pi-H3 4 steps, seed 43, again | 1280x736, 124 frames | 1:05 | 11865 MiB | 17.48 GB |
| minimax/pi-h3-12gb v2.0.0-beta | R2V, 2 reference pictures, 0.9, RelayVSR 2x, pi-H3 2 steps, seed 42 | 1280x736, 124 frames | 0:50 | 11622 MiB | 21.45 GB |
| minimax/pi-h3-12gb v2.0.0-beta | R2V, 2 reference pictures, 0.9, RelayVSR 2x, pi-H3 2 steps, seed 43, again | 1280x736, 124 frames | 0:43 | 11623 MiB | 20.07 GB |
| minimax/pi-h3-12gb v2.0.0-beta | R2V, 2 reference pictures, 0.9, RelayVSR 2x, Pika Flex, seed 42 | 1280x736, 124 frames | 1:41 | 11619 MiB | 21.11 GB |
| minimax/pi-h3-12gb v2.0.0-beta | R2V, 2 reference pictures, 0.4, Upscale Off, pi-H3 4 steps, seed 42 | 864x480, 124 frames | 1:30 | 11603 MiB | 19.47 GB |
| minimax/pi-h3-12gb v2.0.0-beta | R2V, 2 reference pictures, 0.4, Upscale Off, pi-H3 4 steps, seed 43, again | 864x480, 124 frames | 1:12 | 11625 MiB | 16.09 GB |
| minimax/pi-h3-12gb v2.0.0-beta | R2V, 2 reference pictures, 0.4, Upscale Off, pi-H3 2 steps, seed 42 | 864x480, 124 frames | 0:41 | 11598 MiB | 18.16 GB |
| minimax/pi-h3-12gb v2.0.0-beta | R2V, 2 reference pictures, 0.4, Upscale Off, pi-H3 2 steps, seed 43, again | 864x480, 124 frames | 0:40 | 11615 MiB | 18.08 GB |
| minimax/pi-h3-12gb v2.0.0-beta | Multiframe, 3 guide frames, 0.9, RelayVSR 2x, pi-H3 4 steps, seed 42 | 1280x736, 124 frames | 1:08 | 11621 MiB | 18.53 GB |
| minimax/pi-h3-12gb v2.0.0-beta | Multiframe, 3 guide frames, 0.9, RelayVSR 2x, pi-H3 4 steps, seed 43, again | 1280x736, 124 frames | 1:00 | 11615 MiB | 18.46 GB |
| minimax/pi-h3-12gb v2.0.0-beta | Multiframe, 3 guide frames, 0.9, RelayVSR 2x, pi-H3 2 steps, seed 42 | 1280x736, 124 frames | 0:43 | 11588 MiB | 8.56 GB |
| minimax/pi-h3-12gb v2.0.0-beta | ControlNet (pose), 0.9, RelayVSR 2x, pi-H3 4 steps, seed 42 | 1280x736, 124 frames | 3:26 | 11590 MiB | 17.27 GB |
| minimax/pi-h3-12gb v2.0.0-beta | ControlNet (pose), 0.9, RelayVSR 2x, pi-H3 4 steps, seed 43, again | 1280x736, 124 frames | 1:21 | 11680 MiB | 16.25 GB |
| minimax/pi-h3-12gb v2.0.0-beta | ControlNet (pose), 0.9, RelayVSR 2x, pi-H3 2 steps, seed 42 | 1280x736, 124 frames | 1:10 | 11640 MiB | 16.69 GB |
| minimax/pi-h3-12gb v2.0.0-beta | Extend a 5 s clip, 0.9, RelayVSR 2x, pi-H3 4 steps, seed 42 | 1280x736, 124 frames | 1:17 | 11590 MiB | 17.59 GB |
| minimax/pi-h3-12gb v2.0.0-beta | Extend a 5 s clip, 0.9, RelayVSR 2x, pi-H3 4 steps, seed 43, again | 1280x736, 124 frames | 1:02 | 11606 MiB | 17.64 GB |
| minimax/pi-h3-12gb v2.0.0-beta | Extend a 5 s clip, 0.9, RelayVSR 2x, pi-H3 2 steps, seed 42 | 1280x736, 124 frames | 0:58 | 11693 MiB | 17.64 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | T2V, Megapixels 0.9, RelayVSR 2x, Pika Flex, seed 42 | 1280x736, 124 frames | 1:29 | 11625 MiB | 15.05 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | T2V, Megapixels 0.9, RelayVSR 2x, Pika Flex, seed 43, again | 1280x736, 124 frames | 1:20 | 11629 MiB | 14.59 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | T2V, Megapixels 0.9, RelayVSR 2x, Pika Flex Turbo, seed 42 | 1280x736, 124 frames | 1:11 | 11600 MiB | 14.56 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | T2V, Megapixels 0.9, RelayVSR 2x, Pika Flex Turbo, seed 43, again | 1280x736, 124 frames | 1:02 | 11607 MiB | 14.16 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | T2V, Megapixels 0.4, Upscale Off, Pika Flex, seed 42 | 864x480, 124 frames | 2:13 | 11668 MiB | 14.14 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | T2V, Megapixels 0.4, Upscale Off, Pika Flex, seed 43, again | 864x480, 124 frames | 1:51 | 11604 MiB | 12.84 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | T2V, Megapixels 0.4, Upscale Off, Pika Flex Turbo, seed 42 | 864x480, 124 frames | 1:31 | 11613 MiB | 12.78 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | T2V, Megapixels 0.4, Upscale Off, Pika Flex Turbo, seed 43, again | 864x480, 124 frames | 1:20 | 11599 MiB | 12.85 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | I2V, a square picture as first frame, Megapixels 0.9, RelayVSR 2x, Pika Flex, seed 42 | 960x960, 124 frames | 1:32 | 11618 MiB | 13.94 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | I2V, a square picture as first frame, Megapixels 0.9, RelayVSR 2x, Pika Flex Turbo, seed 42 | 960x960, 124 frames | 1:15 | 11574 MiB | 14.59 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | I2V, a square picture as first frame, Megapixels 0.4, Upscale Off, Pika Flex, seed 42 | 640x640, 124 frames | 2:00 | 11629 MiB | 12.13 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | I2V, a square picture as first frame, Megapixels 0.4, Upscale Off, Pika Flex Turbo, seed 42 | 640x640, 124 frames | 1:28 | 11601 MiB | 12.53 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | Last frame, Megapixels 0.9, RelayVSR 2x, Pika Flex, seed 42 | 1280x736, 124 frames | 1:36 | 11629 MiB | 13.79 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | Last frame, Megapixels 0.9, RelayVSR 2x, Pika Flex Turbo, seed 42 | 1280x736, 124 frames | 1:14 | 11607 MiB | 14.92 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | Last frame, Megapixels 0.4, Upscale Off, Pika Flex, seed 42 | 864x480, 124 frames | 2:09 | 11605 MiB | 11.93 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | Last frame, Megapixels 0.4, Upscale Off, Pika Flex Turbo, seed 42 | 864x480, 124 frames | 1:44 | 11631 MiB | 12.39 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | First + last frame (a 16:9 first frame), Megapixels 0.9, RelayVSR 2x, Pika Flex, seed 42 | 1312x736, 124 frames | 1:44 | 11619 MiB | 13.96 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | First + last frame (a 16:9 first frame), Megapixels 0.9, RelayVSR 2x, Pika Flex Turbo, seed 42 | 1312x736, 124 frames | 1:26 | 11630 MiB | 15.15 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | First + last frame (a 16:9 first frame), Megapixels 0.4, Upscale Off, Pika Flex, seed 42 | 864x480, 124 frames | 2:17 | 11630 MiB | 11.98 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | First + last frame (a 16:9 first frame), Megapixels 0.4, Upscale Off, Pika Flex Turbo, seed 42 | 864x480, 124 frames | 1:49 | 11619 MiB | 12.43 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | R2V, 2 reference pictures, Megapixels 0.9, RelayVSR 2x, Pika Flex, seed 42 | 1280x736, 124 frames | 1:38 | 11627 MiB | 18.23 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | R2V, 2 reference pictures, Megapixels 0.9, RelayVSR 2x, Pika Flex Turbo, seed 42 | 1280x736, 124 frames | 1:19 | 11697 MiB | 18.67 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | R2V, 2 reference pictures, Megapixels 0.4, Upscale Off, Pika Flex, seed 42 | 864x480, 124 frames | 2:28 | 11617 MiB | 15.73 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | R2V, 2 reference pictures, Megapixels 0.4, Upscale Off, Pika Flex Turbo, seed 42 | 864x480, 124 frames | 1:44 | 11640 MiB | 16.09 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | Multiframe, 3 guide frames, Megapixels 0.9, RelayVSR 2x, Pika Flex, seed 42 | 1280x736, 124 frames | 1:34 | 11666 MiB | 17.54 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | Multiframe, 3 guide frames, Megapixels 0.9, RelayVSR 2x, Pika Flex Turbo, seed 42 | 1280x736, 124 frames | 1:15 | 11645 MiB | 18.06 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | Multiframe, 3 guide frames, Megapixels 0.4, Upscale Off, Pika Flex, seed 42 | 864x480, 124 frames | 2:12 | 11677 MiB | 16.07 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | Multiframe, 3 guide frames, Megapixels 0.4, Upscale Off, Pika Flex Turbo, seed 42 | 864x480, 124 frames | 1:38 | 11610 MiB | 15.77 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | ControlNet (pose), Megapixels 0.9, RelayVSR 2x, Pika Flex, seed 42 | 1280x736, 124 frames | 2:00 | 11672 MiB | 17.58 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | ControlNet (pose), Megapixels 0.9, RelayVSR 2x, Pika Flex Turbo, seed 42 | 1280x736, 124 frames | 1:40 | 11669 MiB | 16.54 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | ControlNet (pose), Megapixels 0.4, Upscale Off, Pika Flex, seed 42 | 864x480, 124 frames | 4:48 | 11621 MiB | 18.57 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | ControlNet (pose), Megapixels 0.4, Upscale Off, Pika Flex Turbo, seed 42 | 864x480, 124 frames | 2:36 | 11689 MiB | 15.72 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | Extend a 5 s clip, Megapixels 0.9, RelayVSR 2x, Pika Flex, seed 42 | 1280x736, 124 frames | 1:43 | 11634 MiB | 18.35 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | Extend a 5 s clip, Megapixels 0.9, RelayVSR 2x, Pika Flex Turbo, seed 42 | 1280x736, 124 frames | 1:23 | 11615 MiB | 19.3 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | Extend a 5 s clip, Megapixels 0.4, Upscale Off, Pika Flex, seed 42 | 864x480, 124 frames | 2:46 | 11662 MiB | 16.34 GB |
| minimax/pika-h3-flex-i2v-12gb v3.0.0 | Extend a 5 s clip, Megapixels 0.4, Upscale Off, Pika Flex Turbo, seed 42 | 864x480, 124 frames | 1:58 | 11645 MiB | 16.82 GB |

## Round 7 (2026-12-06): pi-H3 1.0 vs 1.5 adapters and pi-H3 v1.2.0 on the RTX 3060, models on the NVMe
Desktop: RTX 3060 12 GB, Ryzen 5 5600X, 32 GB RAM, ComfyUI 0.47.0 portable, `--use-ck-attention --cache-classic`,
**every model file read from the NVMe SSD** (every model path resolved to the NVMe copies; Windows' disk counters: 0.03
GB read from the hard disk over these runs). Every job is the saved workflow file loaded in the ComfyUI frontend and
exported from there, with only the settings in the row changed; the same prompt and seeds for 1.0 and 1.5. For every
setting: everything unloaded (ComfyUI's `/free`), an untimed job that loads the text encoder and encodes the prompt,
then seed 42 (first run: loads H3, the adapter and RelayVSR) and seed 43 straight after (warm); 1.0 first, then 1.5,
then the v1.2.0 runs, then two repeats per adapter. The 1.0 and 1.5 adapter files hold the same tensors, so a step costs
the same. Time = ComfyUI execution start to finish; VRAM = whole GPU, highest `nvidia-smi` reading per second; RAM = the
ComfyUI process. 5 s clips, 24 fps with sound.

| Workflow | Job | Output | Time | Peak VRAM | Peak RAM |
|---|---|---|---|---|---|
| minimax/pi-h3-12gb v1.1.0 (pi-H3 1.0) | 2 steps, 0.4, Upscale off, seed 42, first run (includes loading) | 864x480, 124 frames | 0:46 | 11588 MiB | 20.97 GB |
| minimax/pi-h3-12gb v1.1.0 (pi-H3 1.0) | 2 steps, 0.4, Upscale off, seed 43, warm | 864x480, 124 frames | 0:34 | 11615 MiB | 21.12 GB |
| minimax/pi-h3-12gb v1.1.0 (pi-H3 1.0) | 2 steps, 0.4, Upscale off, repeat, seed 42, first run | 864x480, 124 frames | 0:47 | 11578 MiB | 20.7 GB |
| minimax/pi-h3-12gb v1.1.0 (pi-H3 1.0) | 2 steps, 0.4, Upscale off, repeat, seed 43, warm | 864x480, 124 frames | 0:36 | 11627 MiB | 20.74 GB |
| pi-H3 1.5 adapters (v1.2.0's graph) | 2 steps, 0.4, Upscale off, seed 42, first run (includes loading) | 864x480, 124 frames | 0:59 | 11594 MiB | 21.21 GB |
| pi-H3 1.5 adapters (v1.2.0's graph) | 2 steps, 0.4, Upscale off, seed 43, warm | 864x480, 124 frames | 0:34 | 11637 MiB | 21.23 GB |
| pi-H3 1.5 adapters (v1.2.0's graph) | 2 steps, 0.4, Upscale off, repeat, seed 42, first run | 864x480, 124 frames | 0:47 | 11627 MiB | 20.91 GB |
| pi-H3 1.5 adapters (v1.2.0's graph) | 2 steps, 0.4, Upscale off, repeat, seed 43, warm | 864x480, 124 frames | 0:36 | 11628 MiB | 20.84 GB |
| minimax/pi-h3-12gb v1.1.0 (pi-H3 1.0) | 4 steps, 0.4, Upscale off, seed 42, first run (includes loading) | 864x480, 124 frames | 1:14 | 11601 MiB | 20.88 GB |
| minimax/pi-h3-12gb v1.1.0 (pi-H3 1.0) | 4 steps, 0.4, Upscale off, seed 43, warm | 864x480, 124 frames | 1:03 | 11603 MiB | 21.1 GB |
| pi-H3 1.5 adapters (v1.2.0's graph) | 4 steps, 0.4, Upscale off, seed 42, first run (includes loading) | 864x480, 124 frames | 1:14 | 11633 MiB | 20.93 GB |
| pi-H3 1.5 adapters (v1.2.0's graph) | 4 steps, 0.4, Upscale off, seed 43, warm | 864x480, 124 frames | 1:04 | 11625 MiB | 21.11 GB |
| minimax/pi-h3-12gb v1.1.0 (pi-H3 1.0) | 4 steps, 0.9, RelayVSR 2x (640x384 draft), seed 42, first run (includes loading) | 1280x736, 124 frames | 1:06 | 11609 MiB | 21.13 GB |
| minimax/pi-h3-12gb v1.1.0 (pi-H3 1.0) | 4 steps, 0.9, RelayVSR 2x (640x384 draft), seed 43, warm | 1280x736, 124 frames | 1:04 | 11624 MiB | 21.26 GB |
| pi-H3 1.5 adapters (v1.2.0's graph) | 4 steps, 0.9, RelayVSR 2x (640x384 draft), seed 42, first run (includes loading) | 1280x736, 124 frames | 1:07 | 11633 MiB | 20.79 GB |
| pi-H3 1.5 adapters (v1.2.0's graph) | 4 steps, 0.9, RelayVSR 2x (640x384 draft), seed 43, warm | 1280x736, 124 frames | 0:56 | 11716 MiB | 22.42 GB |
| minimax/pi-h3-12gb v1.1.0 (pi-H3 1.0) | 4 steps, start frame, 0.9, RelayVSR 2x, seed 42, first run (includes loading) | 960x960, 124 frames | 1:04 | 11593 MiB | 20.64 GB |
| minimax/pi-h3-12gb v1.1.0 (pi-H3 1.0) | 4 steps, start frame, 0.9, RelayVSR 2x, seed 43, warm | 960x960, 124 frames | 0:56 | 11619 MiB | 20.56 GB |
| minimax/pi-h3-12gb v1.1.0 (pi-H3 1.0) | 4 steps, start frame, 0.9, RelayVSR 2x, repeat, seed 42, first run | 960x960, 124 frames | 1:06 | 11601 MiB | 21.33 GB |
| minimax/pi-h3-12gb v1.1.0 (pi-H3 1.0) | 4 steps, start frame, 0.9, RelayVSR 2x, repeat, seed 43, warm | 960x960, 124 frames | 0:57 | 11620 MiB | 23.13 GB |
| pi-H3 1.5 adapters (v1.2.0's graph) | 4 steps, start frame, 0.9, RelayVSR 2x, seed 42, first run (includes loading) | 960x960, 124 frames | 1:16 | 11727 MiB | 20.64 GB |
| pi-H3 1.5 adapters (v1.2.0's graph) | 4 steps, start frame, 0.9, RelayVSR 2x, seed 43, warm | 960x960, 124 frames | 0:55 | 11593 MiB | 22.4 GB |
| pi-H3 1.5 adapters (v1.2.0's graph) | 4 steps, start frame, 0.9, RelayVSR 2x, repeat, seed 42, first run | 960x960, 124 frames | 1:06 | 11619 MiB | 21.12 GB |
| pi-H3 1.5 adapters (v1.2.0's graph) | 4 steps, start frame, 0.9, RelayVSR 2x, repeat, seed 43, warm | 960x960, 124 frames | 0:58 | 11625 MiB | 24.22 GB |
| minimax/pi-h3-12gb v1.1.0 (pi-H3 1.0) | 4 steps, 3.5, RelayVSR 2x (1280x736 draft), seed 42, first run (includes loading) | 2560x1440, 124 frames | 4:34 | 11615 MiB | 23.1 GB |
| minimax/pi-h3-12gb v1.1.0 (pi-H3 1.0) | 4 steps, 3.5, RelayVSR 2x (1280x736 draft), seed 43, warm | 2560x1440, 124 frames | 4:34 | 11619 MiB | 13.08 GB |
| pi-H3 1.5 adapters (v1.2.0's graph) | 4 steps, 3.5, RelayVSR 2x (1280x736 draft), seed 42, first run (includes loading) | 2560x1440, 124 frames | 4:48 | 11620 MiB | 24.63 GB |
| pi-H3 1.5 adapters (v1.2.0's graph) | 4 steps, 3.5, RelayVSR 2x (1280x736 draft), seed 43, warm | 2560x1440, 124 frames | 4:29 | 11629 MiB | 13.26 GB |
| minimax/pi-h3-12gb v1.2.0 | 2 steps, 0.4, Upscale off, seed 42, first run (includes loading) | 864x480, 124 frames | 0:47 | 11614 MiB | 20.84 GB |
| minimax/pi-h3-12gb v1.2.0 | 2 steps, 0.4, Upscale off, seed 43, warm | 864x480, 124 frames | 0:37 | 11625 MiB | 21.87 GB |
| minimax/pi-h3-12gb v1.2.0 | 2 steps, 0.9, RelayVSR 2x (640x384 draft), seed 42, first run (includes loading) | 1280x736, 124 frames | 0:50 | 11596 MiB | 21.7 GB |
| minimax/pi-h3-12gb v1.2.0 | 2 steps, 0.9, RelayVSR 2x (640x384 draft), seed 43, warm | 1280x736, 124 frames | 0:41 | 11616 MiB | 23.26 GB |
| minimax/pi-h3-12gb v1.2.0 | 4 steps, 0.9, RelayVSR 2x (640x384 draft), seed 42, first run (includes loading) | 1280x736, 124 frames | 1:06 | 11605 MiB | 21.42 GB |
| minimax/pi-h3-12gb v1.2.0 | 4 steps, 0.9, RelayVSR 2x (640x384 draft), seed 43, warm | 1280x736, 124 frames | 1:01 | 11655 MiB | 22.78 GB |
| minimax/pi-h3-12gb v1.2.0 | 4 steps, start frame, 0.9, RelayVSR 2x, seed 42, first run (includes loading) | 960x960, 124 frames | 1:05 | 11627 MiB | 21.58 GB |
| minimax/pi-h3-12gb v1.2.0 | 4 steps, start frame, 0.9, RelayVSR 2x, seed 43, warm | 960x960, 124 frames | 0:58 | 11627 MiB | 24.53 GB |
| minimax/pi-h3-12gb v1.2.0 | 4 steps, 3.5, RelayVSR 2x (1280x736 draft), seed 42, first run (includes loading) | 2560x1440, 124 frames | 4:37 | 11632 MiB | 23.59 GB |
| minimax/pi-h3-12gb v1.2.0 | 4 steps, 3.5, RelayVSR 2x (1280x736 draft), seed 43, warm | 2560x1440, 124 frames | 4:31 | 11617 MiB | 13.93 GB |
| minimax/pi-h3-12gb v1.2.0 | 2 steps, end frame, 0.4, Upscale off, seed 42, first run (includes loading) | 864x480, 124 frames | 0:49 | 11604 MiB | 20.32 GB |
| minimax/pi-h3-12gb v1.2.0 | 2 steps, start + end frame, 0.4, Upscale off, seed 42, first run (includes loading) | 640x640, 124 frames | 0:50 | 11617 MiB | 20.67 GB |

## Round 6 (2026-12-04/05): MiniMax H3 Ultimate v2.6.0 and pi-H3 v1.1.0 on the RTX 3060, ComfyUI 0.47.0
Desktop: RTX 3060 12 GB, Ryzen 5 5600X, 32 GB RAM, ComfyUI 0.47.0 portable, `--use-ck-attention`, models on the NVMe.
Every job is the saved workflow file loaded in the ComfyUI frontend and exported from there, with only the input files
and the listed settings changed. One run each, one job at a time; Ultimate and pi-H3 jobs alternated, so the H3 files
were mostly in RAM already (the 0.4 MP Upscale Off run was the first after starting ComfyUI). Time = ComfyUI execution
start to finish; VRAM = whole GPU, highest `nvidia-smi` reading per second; RAM = the ComfyUI process (n/a: the reading
was not working yet in that run). 5 s clips, 24 fps with sound unless it says 48 fps.

| Workflow | Job | Output | Time | Peak VRAM | Peak RAM |
|---|---|---|---|---|---|
| minimax/h3-ultimate-12gb v2.6.0 | T2V, Megapixels 0.9, RelayVSR 2x (default, 640x384 draft) | 1280x736, 124 frames | 1:56 | 11669 MiB | 18.05 GB |
| minimax/h3-ultimate-12gb v2.6.0 | the same + Frame interpolation 2x (H3 cached, RIFE only) | 1280x736, 247 frames, 48 fps | 0:12 | 10778 MiB | 18.47 GB |
| minimax/h3-ultimate-12gb v2.6.0 | T2V, Megapixels 3.5, RelayVSR 2x (1280x736 draft) | 2560x1440, 124 frames | 8:14 | 11916 MiB | 16.25 GB |
| minimax/h3-ultimate-12gb v2.6.0 | T2V, Megapixels 0.4, Upscale Off | 864x480, 124 frames | 2:50 | 11631 MiB | n/a |
| minimax/h3-ultimate-12gb v2.6.0 | T2V, Megapixels 0.9, Upscale Off, Sparse attention on | 1280x736, 124 frames | 5:38 | 11613 MiB | 12.38 GB |
| minimax/h3-ultimate-12gb v2.6.0 | T2V, Megapixels 0.9, Upscale Off | 1280x736, 124 frames | 6:59 | 11643 MiB | 13.13 GB |
| minimax/h3-ultimate-12gb v2.6.0 | T2V, Megapixels 0.4, Upscale Full HD | 1952x1088, 124 frames | 12:02 | 11680 MiB | 19.12 GB |
| minimax/h3-ultimate-12gb v2.6.0 | I2V, square picture as first frame, 0.9, RelayVSR 2x | 960x960, 124 frames | 1:53 | 11570 MiB | 18.45 GB |
| minimax/h3-ultimate-12gb v2.6.0 | Last frame, 0.9, RelayVSR 2x | 1280x736, 124 frames | 1:53 | 11600 MiB | 13.89 GB |
| minimax/h3-ultimate-12gb v2.6.0 | First + last frame, 0.9, RelayVSR 2x | 1312x736, 124 frames | 2:05 | 11600 MiB | 14.14 GB |
| minimax/h3-ultimate-12gb v2.6.0 | R2V, 1 picture + Reference sound, 0.9, RelayVSR 2x | 1280x736, 124 frames | 1:27 | 11628 MiB | 17.58 GB |
| minimax/h3-ultimate-12gb v2.6.0 | R2V, 2 reference pictures, 0.9, RelayVSR 2x | 1280x736, 124 frames | 1:22 | 11682 MiB | 20.87 GB |
| minimax/h3-ultimate-12gb v2.6.0 | Multiframe, 3 guide frames, 0.9, RelayVSR 2x | 1280x736, 124 frames | 1:27 | 11936 MiB | 17.73 GB |
| minimax/h3-ultimate-12gb v2.6.0 | ControlNet pose, 0.9, RelayVSR 2x (1:27 of it reads the pose from the 124 video frames) | 1280x736, 124 frames | 3:24 | 11598 MiB | 21.26 GB |
| minimax/h3-ultimate-12gb v2.6.0 | Extend a 5 s clip, 0.9, RelayVSR 2x | 1280x736, 124 frames | 2:06 | 11609 MiB | 19.13 GB |
| minimax/pi-h3-12gb v1.1.0 | 2 steps, 0.4, Upscale off | 864x480, 124 frames | 0:58 | 11601 MiB | 13.05 GB |
| minimax/pi-h3-12gb v1.1.0 | 2 steps, 0.9, RelayVSR 2x (640x384 draft) | 1280x736, 124 frames | 0:56 | 11623 MiB | 14.64 GB |
| minimax/pi-h3-12gb v1.1.0 | 4 steps, 0.9, RelayVSR 2x (640x384 draft) | 1280x736, 124 frames | 1:09 | 11587 MiB | 14.53 GB |
| minimax/pi-h3-12gb v1.1.0 | 4 steps, 3.5, RelayVSR 2x (1280x736 draft) | 2560x1440, 124 frames | 4:32 | 11619 MiB | 24.35 GB |
| minimax/pi-h3-12gb v1.1.0 | 4 steps, start frame, 0.9, RelayVSR 2x | 960x960, 124 frames | 1:10 | 11586 MiB | 14.06 GB |

## Round 5 (2026-12-01): MiniMax H3 video workflows on the RTX 3060, ComfyUI 0.47.0
Desktop: RTX 3060 12 GB, Ryzen 5 5600X, 32 GB RAM, ComfyUI 0.47.0 portable, `--use-ck-attention`. One run each, shared GPU
(jobs queued one at a time). Time = ComfyUI execution start to finish; VRAM = whole GPU, highest `nvidia-smi` reading per second
while the job ran; RAM = the ComfyUI process. Models were mostly already in RAM from the job before (Relight: first run after a restart).

| Workflow | Job | Output | Time | Peak VRAM | Peak RAM |
|---|---|---|---|---|---|
| minimax/h3-ultimate-12gb v2.5.0 | T2V, 0.4 MP, 5 s | 864x480, 124 frames | 2:32 | 11612 MiB | 17.88 GB |
| minimax/h3-ultimate-12gb v2.5.0 | R2V, 2 references (includes Ref2VA model load) | 864x480, 124 frames | 1:49 | 11626 MiB | 15.57 GB |
| minimax/h3-ultimate-12gb v2.5.0 | start frame (I2V) | 864x480, 124 frames | 2:50 | 11587 MiB | 15.48 GB |
| minimax/h3-ultimate-12gb v2.5.0 | T2V + Full HD gentle refine | 1952x1088, 124 frames | 11:59 | 11648 MiB | 18.66 GB |
| minimax/pika-h3-flex-i2v-12gb v2.0.0 | I2V, 6 steps, example.png | 640x640, 124 frames | 2:03 | 11622 MiB | 17.96 GB |
| minimax/pika-h3-flex-i2v-12gb v2.0.0 | I2V, Turbo 4 steps | 640x640, 124 frames | 1:49 | 11592 MiB | 17.95 GB |
| minimax/pika-h3-flex-i2v-12gb v2.0.0 | T2V, 16:9 | 864x480, 124 frames | 2:02 | 11696 MiB | 17.6 GB |
| minimax/pika-h3-flex-i2v-12gb v2.0.0 | I2V + 2x RelayVSR | 640x640 + 1280x1280 | 2:52 | 11623 MiB | 19.42 GB |
| minimax/viggle-animate-h3 v2.1.0 | defaults, doll clip | 480x864, 124 frames | 3:41 | 11606 MiB | 16.6 GB |
| minimax/h3-character-swap-12gb v1.3.0 | dance → raccoon, 9.4 s (ComfyUI 0.49.1) | 960x1664, 226 frames | 18:14 | 11653 MiB | 21.31 GB |
| minimax/h3-character-swap-12gb v1.2.0 | dance → raccoon, 5 s | 480x832, 120 frames | 4:31 | 11647 MiB | 18.68 GB |
| minimax/h3-singularity-swap-12gb v2.0.0 | 9.4 s dance clip, whole | 480x864, 226 frames | 12:48 | 11807 MiB | 20.96 GB |
| minimax/h3-relight-12gb v1.1.0 | defaults, 480, first run after restart | 832x480, 124 frames | 6:57 | 11815 MiB | 19.12 GB |
| minimax/ai-influencer-12gb v2.0.0 | workflow 1, 7.5 MP | 2432x3232 | 0:55 | 11615 MiB | 16.26 GB |
| minimax/ai-influencer-12gb v2.0.0 | workflow 2, one picture, 7.5 MP | 2432x3232 | 1:46 | 11903 MiB | 19.2 GB |
| minimax/ai-influencer-12gb v2.0.0 | workflow 3, Viggle Remake swap | 1056x608, 90 frames | 6:26 | 11619 MiB | 19.72 GB |

## Round 4 (2026-11-13/14): a 24 GB server card, ComfyUI 0.45.3
Server: NVIDIA RTX PRO 4000 Blackwell SFF **24 GB**, 64 GB RAM, Linux, ComfyUI 0.45.3 (side install), frontend 1.58.5,
torch 2.14.1+cu130, Sage attention. An extra column for people with a bigger card, not a replacement for the 3060 numbers.
One run each: first run = models load from disk, models loaded = same graph with a new seed.

| Workflow | Job | Output | Wall | Peak VRAM | Peak RAM | Note |
|---|---|---|---|---|---|---|
| minimax/h3-ultimate-12gb | first run | 864x480, 5 s | 1:47 | 23719 MiB | 7.81 GB |  |
| minimax/h3-ultimate-12gb | models loaded | 864x480, 5 s | 1:38 | 23785 MiB | 7.78 GB |  |
| ltx/ltx-2.5-ultimate-12gb | first run | 1280x704, 5 s | 1:18 | 23839 MiB | 9.14 GB | int8 transformer instead of the nvfp4 file the workflow names |
| ltx/ltx-2.5-ultimate-12gb | models loaded | 1280x704, 5 s | 1:04 | 23333 MiB | 9.26 GB | int8 transformer instead of the nvfp4 file the workflow names |
| ltx/ltx-2.5-ultimate-12gb | 10 s clip | 1280x704, 10 s | 2:23 | 23815 MiB | 14.32 GB | int8 transformer instead of the nvfp4 file the workflow names |
| qwen/image-2.1-12gb | first run | 1664x2496 | 2:23 | 20297 MiB | 5.93 GB |  |
| qwen/image-2.1-12gb | models loaded | 1664x2496 | 2:23 | 20297 MiB | 5.91 GB |  |
| qwen/image-2.1-ultimate-12gb | first run | 2048x2048 | 36 s | 20585 MiB | 5.51 GB |  |
| qwen/image-2.1-ultimate-12gb | models loaded | 2048x2048 | 31 s | 20585 MiB | 5.47 GB |  |
| qwen/image-2.1-ultimate-12gb | edit, 1 input image | 1408x768 | 14 s | 19685 MiB | 5.65 GB |  |
| minimax/h3-relight-12gb | first run | 832x480, 5 s | 4:04 | 23727 MiB | 16.6 GB |  |
| minimax/h3-relight-12gb | models loaded | 832x480, 5 s | 2:53 | 23721 MiB | 16.66 GB |  |
| minimax/h3-relight-12gb | 736 short side | 1312x736, 5 s | 12:22 | 23953 MiB | 23.9 GB |  |
| minimax/h3-relight-12gb | gentle HD refine | 1920x1088, 5 s | 9:38 | 23933 MiB | 31.28 GB |  |
| scail/scail2-character-swap-12gb | first run | 512x896, 9 s | 13:02 | 22255 MiB | 21.42 GB |  |
| scail/scail2-character-swap-12gb | models loaded | 512x896, 9 s | 13:01 | 22069 MiB | 21.73 GB |  |
| minimax/h3-character-swap-12gb | first run | 832x480, 5 s | 3:11 | 23713 MiB | 19.24 GB | stand-in inputs (documented demo files not available) |
| minimax/h3-character-swap-12gb | models loaded | 832x480, 5 s | 3:05 | 23715 MiB | 19.28 GB | stand-in inputs (documented demo files not available) |
| audio/yue2-music-12gb | first run | 65 s | 26 s | 6861 MiB | 6.02 GB |  |
| audio/yue2-music-12gb | models loaded | 37 s | 13 s | 5437 MiB | 5.89 GB |  |
| z-image/turbo | first run | 1088x1920 | 27 s | 19815 MiB | 6.12 GB |  |
| z-image/turbo | models loaded | 1088x1920 | 23 s | 19495 MiB | 6.29 GB |  |
| z-image/turbo | largest size | 1440x2560 | 46 s | 17927 MiB | 12.65 GB |  |

Attention on this card (same seed, same graph, 2 runs each): PyTorch, Sage and Comfy Kitchen (`--use-ck-attention`, new in
0.45) are the same speed within run-to-run noise. Sage peaks about 2.5 GB lower on Z-Image. Seeds reproduce on PyTorch and
(almost exactly) Sage; Comfy Kitchen attention gives a visibly different picture from the same seed.

## Round 3 (2026-10-14): the newest workflows, the same graph on both machines
Laptop: ASUS Zephyrus M16, RTX 3050 Ti 4 GB, i7-12700H, 16 GB RAM, plugged in, Armoury Crate Ultimate, fans 100%.
It ran 2026-10-14, 16:23–17:12, on ComfyUI 0.39.2 with PyTorch attention. Kroma, Krea 2 and Ming pick Comfy Kitchen inside the graph.
Desktop: RTX 3060 12 GB, 32 GB RAM, ran 2026-10-12/13 on ComfyUI 0.39.2 with Sage attention.
Same graph, prompt, seed, size and inputs on both machines. All 15 laptop jobs were OK on the first try, no out-of-memory.

| Job | Laptop 4 GB | Desktop 12 GB | Laptop peaks: VRAM / RAM / swap | Differences besides the machine |
|---|---|---|---|---|
| YuE2 · text to music, ABC off | 3:26 | 40 s | 3854 MiB / 13.9 GB / 0.1 GB | attention (Sage vs PyTorch) |
| YuE2 · text to music, ABC on | 4:32 | 59 s | 3828 MiB / 14.0 GB / 0.1 GB | attention |
| YuE2 · cover | 5:20 (cold) | 50 s | 3879 MiB / 14.1 GB / 0.1 GB | attention; laptop cold (SheetSage2 load) |
| Kroma w4a8 · 1K soccer | 38 s | 24 s | 3220 MiB / 13.8 GB / 0.6 GB | — |
| Kroma w4a8 · 1K editorial | 42 s | 19 s | 3220 MiB / 13.8 GB / 0.6 GB | — |
| Kroma w4a8 · 2K soccer | 2:55 | 1:23 | 3908 MiB / 15.5 GB / 0.7 GB | — |
| Ming 0.1 · 1K poster | 42 s | 17 s | 3906 MiB / 14.5 GB / 1.2 GB | — |
| Ming 0.1 · transparent sticker | 44 s | 17 s | 3910 MiB / 14.6 GB / 1.2 GB | — |
| Qwen 2.1 Turbo · 1K image | 26 s | 13 s | 3432 MiB / 13.8 GB / 1.2 GB | text encoder (laptop w4a8, desktop int8); attention |
| Qwen 2.1 Turbo · edit | 52 s | 24 s | 3512 MiB / 14.1 GB / 1.4 GB | text encoder; attention |
| Qwen 2.1 Turbo · remove background | 50 s | 29 s | 3512 MiB / 13.8 GB / 1.4 GB | text encoder; attention |
| Krea 2 Turbo int8 · 1K soccer | 38 s | 22 s | 3240 MiB / 13.8 GB / 1.4 GB | — |
| Krea 2 Turbo int8 · 1K editorial | 42 s | 20 s | 3240 MiB / 13.8 GB / 1.4 GB | — |
| H3 Ultimate v2.3 · T2V 0.4 MP 5 s | 8:46 | 2:53 | 3508 MiB / 15.7 GB / 9.1 GB | model + encoder (laptop W4A8 + Q2_K_M GGUF, desktop int8 + nvfp4); attention |
| H3 Ultimate v2.3 · Extend with sound | 11:27 | 3:53 | 3900 MiB / 15.7 GB / 9.0 GB | model + encoder; attention |

"—" = the same files, and the attention is picked inside the graph on both machines. VRAM is nvidia-smi MiB; RAM and swap in GB.

Cold warm-ups on the laptop (not reported above): YuE2 12 s, Kroma 28 s, Ming 26 s, Qwen 16 s, Krea 2 int8 22 s, H3 3:27.

For context, with different prompts and versions: round 1 (ComfyUI 0.37.4) ran Krea 2 Turbo as the **Q4_K_M GGUF** at 1K, 2:23–2:35 per image, with other prompts.

Notes:
- ComfyUI 0.39.2 loads scipy at startup. Windows Smart App Control blocked one of scipy's files, and Frizzy turned Smart App Control off himself.
- The laptop stays on 0.39.2 from now on. Rounds 1+2 ran on 0.37.4.

## Rounds 1-2 (2026-10-01 / 02): GGUF models on the 4 GB laptop (ComfyUI 0.37.4)
Warm-up runs left out (the first run after a model load). A **failed** row is an out-of-memory try; the next row is its retry.

| job | model | size | try | result | wall | exec | sampling s/step | VRAM peak | RAM peak | swap peak | GPU temp max | started |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t1_img_zimage_portrait_1024 | Z-Image Turbo Q4_K_M GGUF | 1024x1024 | 1 | OK | 1:00 | 59 s | 5.697 | 3730 MiB | 15.42 GB | 0.88 GB | 91 °C | 2026-10-01 16:21:22 |
| t1_img_zimage_text_1024 | Z-Image Turbo Q4_K_M GGUF | 1024x1024 | 1 | OK | 1:04 | 1:03 | 6.121 | 3730 MiB | 15.05 GB | 1.4 GB | 90 °C | 2026-10-01 16:22:23 |
| t1_img_zimage_crowd_1024 | Z-Image Turbo Q4_K_M GGUF | 1024x1024 | 1 | OK | 1:06 | 1:06 | 6.544 | 3378 MiB | 14.95 GB | 0.97 GB | 89 °C | 2026-10-01 16:23:27 |
| t1_img_krea2_portrait_1024 | Krea 2 Turbo Q4_K_M GGUF | 1024x1024 | 1 | OK | 2:23 | 2:22 | 15.082 | 3572 MiB | 15.47 GB | 3.57 GB | 89 °C | 2026-10-01 16:25:47 |
| t1_img_krea2_text_1024 | Krea 2 Turbo Q4_K_M GGUF | 1024x1024 | 1 | OK | 2:33 | 2:32 | 16.603 | 3604 MiB | 15.44 GB | 2.69 GB | 92 °C | 2026-10-01 16:28:10 |
| t1_img_krea2_crowd_1024 | Krea 2 Turbo Q4_K_M GGUF | 1024x1024 | 1 | OK | 2:35 | 2:34 | 16.552 | 3508 MiB | 15.5 GB | 3.5 GB | 90 °C | 2026-10-01 16:30:43 |
| t2_img_zimage_portrait_2048 | Z-Image Turbo Q4_K_M GGUF | 2048x2048 | 1 | OK | 5:04 | 5:03 | 33.701 | 3912 MiB | 15.68 GB | 1.56 GB | 90 °C | 2026-10-01 16:36:05 |
| t2_img_zimage_text_2048 | Z-Image Turbo Q4_K_M GGUF | 2048x2048 | 1 | OK | 5:22 | 5:22 | 35.678 | 3863 MiB | 15.2 GB | 1.85 GB | 93 °C | 2026-10-01 16:41:09 |
| t2_img_zimage_crowd_2048 | Z-Image Turbo Q4_K_M GGUF | 2048x2048 | 1 | OK | 5:26 | 5:26 | 36.05 | 3862 MiB | 14.77 GB | 1.66 GB | 90 °C | 2026-10-01 16:46:32 |
| t2_wan22anim_face_320x576 | Wan 2.2 Animate Q3_K_M GGUF + face video | 320x576 | 1 | OK | 7:14 | 7:13 | 1.434, 50.882 | 3884 MiB | 15.69 GB | 11.28 GB | 90 °C | 2026-10-01 17:55:33 |
| t1_ltx_i2v_cyborg_576x320 | LTX 2.5 distilled Q3_K_M GGUF | 576x320 | 1 | OK | 5:42 | 5:40 | 8.565, 26.772 | 3893 MiB | 15.69 GB | 8.98 GB | 89 °C | 2026-10-01 18:20:49 |
| t2_ltx_t2v_832x448 | LTX 2.5 distilled Q3_K_M GGUF | 832x448 | 1 | OK | 5:32 | 5:31 | 8.535, 15.751 | 3892 MiB | 15.69 GB | 9.08 GB | 91 °C | 2026-10-01 18:26:31 |
| t2_ltx_flf2v_576x320 | LTX 2.5 distilled Q3_K_M GGUF | 576x320 | 1 | OK | 3:49 | 3:47 | 12.696 | 3862 MiB | 15.69 GB | 8.25 GB | 92 °C | 2026-10-01 18:41:45 |
| t3_img_qwen21turbo_text_1024 | Qwen Image 2.1 Q4_K_M GGUF + Viggle 6-step | 1024x1024 | 1 | OK | 54 s | 54 s | 7.402 | 3192 MiB | 13.91 GB | 0.74 GB | 89 °C | 2026-10-01 19:02:41 |
| t3_h3_t2v_448x256 | MiniMax H3 FL2VA Q2_K GGUF + Q2_K_M encoder + 8-step turbo | 448x256 | 1 | OK | 13:09 | 13:07 | 82.732 | 3898 MiB | 15.69 GB | 7.69 GB | 89 °C | 2026-10-01 19:24:32 |
| t3_h3_i2v_cyborg_576x320 | MiniMax H3 FL2VA Q2_K GGUF + Q2_K_M encoder + 8-step turbo | 576x320 | 1 | OK | 11:39 | 11:38 | 70.614 | 3895 MiB | 15.69 GB | 7.44 GB | 94 °C | 2026-10-01 19:37:41 |
| t2_ltx_i2v_cyborg_832x448 | LTX 2.5 distilled Q3_K_M GGUF | 832x448 | 1 | OK | 5:43 | 5:41 | 8.598, 18.883 | 3849 MiB | 15.69 GB | 9.62 GB | 92 °C | 2026-10-01 20:04:01 |
| t1_ltx_t2v_576x320 | LTX 2.5 distilled Q3_K_M GGUF | 576x320 | 1 | **failed**: Allocation on device 0 would exceed allowed memory. (out of memory) | 12 s |  |  | 3799 MiB | 14.89 GB | 1.59 GB | 89 °C | 2026-10-01 20:18:35 |
| t1_ltx_t2v_576x320 | LTX 2.5 distilled Q3_K_M GGUF | 576x320 | 2 | OK (cold) | 3:52 | 3:51 | 7.464, 10.66 | 3815 MiB | 15.65 GB | 9.03 GB | 90 °C | 2026-10-01 20:18:50 |
| x_ltx_t2v_0.4mp_5s | LTX 2.5 distilled Q3_K_M GGUF |  | 1 | **failed**: Allocation on device 0 would exceed allowed memory. (out of memory) | 12 s |  |  | 3800 MiB | 14.82 GB | 1.55 GB | 88 °C | 2026-10-01 21:16:16 |
| x_ltx_t2v_0.4mp_5s | LTX 2.5 distilled Q3_K_M GGUF |  | 2 | OK (cold) | 7:22 | 7:21 | 9.336, 19.356 | 3832 MiB | 15.69 GB | 9.2 GB | 90 °C | 2026-10-01 21:16:31 |
| x_ltx_flf2v_5s | LTX 2.5 distilled Q3_K_M GGUF |  | 1 | **failed**: Allocation on device 0 would exceed allowed memory. (out of memory) | 18 s |  |  | 3816 MiB | 14.7 GB | 1.75 GB | 89 °C | 2026-10-01 21:29:40 |
| x_ltx_flf2v_5s | LTX 2.5 distilled Q3_K_M GGUF |  | 2 | OK (cold) | 17:05 | 17:03 | 62.056 | 3848 MiB | 15.69 GB | 10.38 GB | 92 °C | 2026-10-01 21:30:01 |
| x_krea2_t2i_4mp | Krea 2 Turbo Q4_K_M GGUF |  | 1 | OK | 7:16 | 7:15 | 50.099 | 3877 MiB | 15.51 GB | 3.71 GB | 91 °C | 2026-10-01 22:32:16 |
| x_krea2_t2i_1mp_prompt-enhancer | Krea 2 Turbo Q4_K_M GGUF |  | 1 | OK | 5:50 | 5:48 | 0.671, 12.619 | 3175 MiB | 15.53 GB | 2.38 GB | 90 °C | 2026-10-01 22:39:32 |
| x_h3_t2v_0.4mp_5s_turbo8 | MiniMax H3 FL2VA Q2_K GGUF + Q2_K_M encoder + 8-step turbo |  | 1 | OK | 184:59 | 184:57 | 1540.736 | 3914 MiB | 15.69 GB | 14.24 GB | 90 °C | 2026-10-02 00:12:49 |
| x_h3_i2v_0.4mp_5s_turbo8 | MiniMax H3 FL2VA Q2_K GGUF + Q2_K_M encoder + 8-step turbo |  | 1 | OK | 183:46 | 183:44 | 1532.433 | 3951 MiB | 15.68 GB | 14.07 GB | 91 °C | 2026-10-02 03:17:48 |
| x_h3_last_0.4mp_5s_turbo8 | MiniMax H3 FL2VA Q2_K GGUF + Q2_K_M encoder + 8-step turbo |  | 1 | OK | 82:06 | 82:04 | 663.872 | 3951 MiB | 15.69 GB | 14.64 GB | 90 °C | 2026-10-02 06:21:34 |
| x_h3_flf2v_0.4mp_5s_turbo8 | MiniMax H3 FL2VA Q2_K GGUF + Q2_K_M encoder + 8-step turbo |  | 1 | OK | 20:32 | 20:30 | 116.445 | 3253 MiB | 15.69 GB | 15.93 GB | 84 °C | 2026-10-02 07:43:40 |
| t4_h3k_t2v_448x256 | MiniMax H3 FL2VA W4A8 (Kijai) + int8 VAE + Q2_K_M encoder + 8-step turbo, Comfy Kitchen attention | 448x256 | 1 | OK | 3:23 | 3:21 | 11.566 | 3825 MiB | 15.7 GB | 8.47 GB | 90 °C | 2026-10-02 11:40:37 |
| t4_h3k_i2v_cyborg_576x320 | MiniMax H3 FL2VA W4A8 (Kijai) + int8 VAE + Q2_K_M encoder + 8-step turbo, Comfy Kitchen attention | 576x320 | 1 | OK | 4:00 | 3:58 | 14.717 | 3444 MiB | 15.69 GB | 8.79 GB | 89 °C | 2026-10-02 11:44:00 |
| t4_h3k_i2v_cyborg_832x448 | MiniMax H3 FL2VA W4A8 (Kijai) + int8 VAE + Q2_K_M encoder + 8-step turbo, Comfy Kitchen attention | 832x448 | 1 | OK | 5:21 | 5:19 | 23.57 | 3833 MiB | 15.7 GB | 7.45 GB | 89 °C | 2026-10-02 11:48:00 |
| x_ltx_i2v_0.4mp_5s | LTX 2.5 distilled Q3_K_M GGUF |  | 1 | OK | 7:30 | 7:29 | 9.294, 22.23 | 3853 MiB | 15.68 GB | 9.7 GB | 89 °C | 2026-10-02 12:48:38 |
| x_ltx_t2v_0.9mp_5s | LTX 2.5 distilled Q3_K_M GGUF |  | 1 | **failed**: Allocation on device 0 would exceed allowed memory. (out of memory) | 7:42 |  |  | 3835 MiB | 15.68 GB | 9.93 GB | 90 °C | 2026-10-02 13:26:24 |
| x_ltx_i2v_0.9mp_5s | LTX 2.5 distilled Q3_K_M GGUF |  | 1 | **failed**: Allocation on device 0 would exceed allowed memory. (out of memory) | 32 s |  |  | 3875 MiB | 15.69 GB | 2.09 GB | 87 °C | 2026-10-02 13:46:43 |
| x_ltx_i2v_0.9mp_5s | LTX 2.5 distilled Q3_K_M GGUF |  | 2 | **failed**: Allocation on device 0 would exceed allowed memory. (out of memory) | 29 s |  |  | 3875 MiB | 14.96 GB | 2.49 GB | 88 °C | 2026-10-02 13:47:18 |
| x_ltx_t2v_0.9mp_10s | LTX 2.5 distilled Q3_K_M GGUF |  | 1 | **failed**: Allocation on device 0 would exceed allowed memory. (out of memory) | 17:15 |  |  | 3915 MiB | 15.69 GB | 11.44 GB | 91 °C | 2026-10-02 13:59:14 |
| x_ltx_i2v_0.9mp_10s | LTX 2.5 distilled Q3_K_M GGUF |  | 1 | **failed**: Allocation on device 0 would exceed allowed memory. (out of memory) | 12 s |  |  | 3853 MiB | 14.67 GB | 2.29 GB | 87 °C | 2026-10-02 14:36:14 |
| x_ltx_i2v_0.9mp_10s | LTX 2.5 distilled Q3_K_M GGUF |  | 2 | **failed**: Allocation on device 0 would exceed allowed memory. (out of memory) | 27 s |  |  | 3853 MiB | 14.7 GB | 2.04 GB | 87 °C | 2026-10-02 14:36:29 |
| x_h3_t2v_0.9mp_5s_turbo8 | MiniMax H3 FL2VA Q2_K GGUF + Q2_K_M encoder + 8-step turbo |  | 1 | OK | 126:51 | 126:50 | 913.026 | 3909 MiB | 15.69 GB | 8.74 GB | 92 °C | 2026-10-02 14:56:51 |
