# Picture QA: PASS

/Volumes/MiniWork/scratch/J4255-build-v06/hos_009_s03_apple_head_v06.mp4 · 4 cuts · 0 fail · 4 for Claude to look at full size

## Claude looks at these full size

- **0:00** row apple_1 · /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/04_Generated-Clips/part02/raw/v01/08_the_apple_t1.mp4 (Approved HOS 009 premium 3D cartoon plate): sharpness: upscaled 2.35x, may look soft
- **0:05** row apple_2 · /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/04_Generated-Clips/part02/raw/v01/06_old_newton_tells_t1.mp4 (Approved HOS 009 premium 3D cartoon plate): sharpness: upscaled 2.35x, may look soft; low detail: edge density 0.0341 < film p5 0.0416
- **0:12** row apple_4 · /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/04_Generated-Clips/part02/raw/v01/07_orchard_bench_t1.mp4 (Approved HOS 009 premium 3D cartoon plate): sharpness: upscaled 2.35x, may look soft
- **0:17** row apple_6 · /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/04_Generated-Clips/part02/raw/v01/08_the_apple_t1.mp4 (Approved HOS 009 premium 3D cartoon plate): sharpness: upscaled 2.35x, may look soft; terminal loop: prescribed return classified; human moving/phone and audio review; samples do not establish seamless motion

## Prescribed terminal return (not a seamless-motion ruling)

```json
{
  "status": "rendered_correspondence",
  "eligible_cut": 3,
  "errors": [],
  "evidence": {
    "source": "/Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/04_Generated-Clips/part02/raw/v01/08_the_apple_t1.mp4",
    "sha256": "357e8de3e9c771ef212fb01ee0a6052ebfedbc0de0ad9794270f5ff2128a5b44",
    "source_in": 0,
    "source_out": 0.9,
    "opening_source_in": 0.9,
    "opening_source_out": 1.7000000000000002,
    "source_duration": 5.083008,
    "framing": {
      "operations": [
        {
          "op": "scale",
          "width": 3008,
          "height": 1692,
          "interpolation": "lanczos"
        },
        {
          "op": "crop",
          "x": 1028,
          "y": 0,
          "width": 952,
          "height": 1692
        },
        {
          "op": "setsar",
          "num": 1,
          "den": 1
        },
        {
          "op": "fps",
          "num": 30,
          "den": 1
        }
      ],
      "output": [
        952,
        1692
      ],
      "portrait_width": "nearest_even",
      "source_sar_policy": "absent_sar_and_dar_pixel_array"
    },
    "last_vo_word": 15.95,
    "words_sha256": "4fe2456a14bff39ca1a3ec406ba993e2fb8b12d59abbec1bfd0b36f8c3bb73b8",
    "prescription_sha256": "4d9bec56eefb39193bd065deeefc747bf724709d64ad3259e24555dda199da48",
    "source_sample_sha256": [
      "0985326d630c3136979cf1ad93408a2353cb55d01d95057b40cac7c8687eae27",
      "7ec3bdb1469c47438d276405c62021346c6fd9e853491dc0cc1d689bcfea41e8",
      "ef1365bd7a9f8393d2fa31d5100a732bcde5afef9742ed886e2ff52608c64bf7",
      "78f0be5f754bf208a483b5367a33bbb6592838552ec3f427d35d2ac4ca82afe5"
    ],
    "source_pixel_metadata": {},
    "source_sar_policy": "absent_sar_and_dar_pixel_array",
    "rendered_frame_mae": [
      3.3865,
      3.6425,
      0.2263,
      0.4969
    ],
    "render_sha256": "360e8e7ffc3b0966a35ebe147f347c225c3ab6b9c4bf66a6e3c5a3af0c881c44"
  },
  "pending": [
    "human moving/phone and audio review; samples do not establish seamless motion"
  ]
}
```

Claude's own look still covers every cut on the per-row sheet: would a viewer trust this as a real, sharp, finished picture of what the sentence says?
