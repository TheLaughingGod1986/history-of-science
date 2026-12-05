# Picture QA: PASS

/Volumes/MiniWork/scratch/J4911/out_marly/hos_008_s06_marly_lightning_v05.mp4 · 5 cuts · 0 fail · 5 for Claude to look at full size

## Claude looks at these full size

- **0:01** row marly_1 · /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin/04_Generated-Clips/part03/raw/v01/06_marly_spark_t1.mp4 (Approved HOS 008 3D cartoon plate 06_marly_spark_t1.mp4): sharpness: upscaled 2.35x, may look soft
- **0:04** row marly_2 · /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin/04_Generated-Clips/part03/raw/v01/05_marly_garden_t1.mp4 (Approved HOS 008 3D cartoon plate 05_marly_garden_t1.mp4): sharpness: upscaled 2.35x, may look soft
- **0:09** row marly_3 · /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin/04_Generated-Clips/part03/raw/v01/02_sentry_box_t1.mp4 (Approved HOS 008 3D cartoon plate 02_sentry_box_t1.mp4): sharpness: upscaled 2.35x, may look soft
- **0:13** row marly_4 · /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin/04_Generated-Clips/part03/raw/v01/05_marly_garden_c1_t1.mp4 (Approved HOS 008 3D cartoon plate 05_marly_garden_c1_t1.mp4): sharpness: upscaled 2.35x, may look soft; low detail: edge density 0.0483 < film p5 0.0491
- **0:16** row marly_5 · /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin/04_Generated-Clips/part03/raw/v01/06_marly_spark_t1.mp4 (Approved HOS 008 3D cartoon plate 06_marly_spark_t1.mp4): sharpness: upscaled 2.35x, may look soft; terminal loop: prescribed return classified; human moving/phone and audio review; samples do not establish seamless motion

## Prescribed terminal return (not a seamless-motion ruling)

```json
{
  "status": "rendered_correspondence",
  "eligible_cut": 4,
  "errors": [],
  "evidence": {
    "source": "/Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin/04_Generated-Clips/part03/raw/v01/06_marly_spark_t1.mp4",
    "sha256": "2e6548b86feb602b9a595993a04f38dd1b7aa3d64bc9eb8dbfcf20285e0d87d1",
    "source_in": 0.2,
    "source_out": 1.1,
    "opening_source_in": 1.1,
    "opening_source_out": 3.567,
    "source_duration": 8.0,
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
          "x": 1750,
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
    "last_vo_word": 15.013,
    "words_sha256": "0e3184148c4f2d7261ae18d70eab1dd9799ffbfdcee35d45749786cc4de3f330",
    "prescription_sha256": "24aa9cba772fdf51f444e5af1fdb6cb30bb90c0f07b8a1f6a01a12ccb54e7275",
    "source_sample_sha256": [
      "62122a0f23034d5fb8dadd7d9105caf31921ffce28aee98c316ec56c75479b30",
      "8c0e8a05bdc38b947b8e7c580868e9553f2870049554d550c680feaa15e2a96d",
      "a89792c13b0fe2d60b67bd46c0e3662b932cf71a7ddc0e3a6b6c75aed0a99082",
      "fad53c1da5ddd4ded5b5d638c7dd1340df470d28a1e45f086ae747d812a36c0e"
    ],
    "source_pixel_metadata": {},
    "source_sar_policy": "absent_sar_and_dar_pixel_array",
    "rendered_frame_mae": [
      6.0746,
      0.8615,
      0.325,
      0.5572
    ],
    "render_sha256": "0e198306524402d67d717933b6b3f1d8a32230167af829e694334ec8a30c8cd5"
  },
  "pending": [
    "human moving/phone and audio review; samples do not establish seamless motion"
  ]
}
```

Claude's own look still covers every cut on the per-row sheet: would a viewer trust this as a real, sharp, finished picture of what the sentence says?
