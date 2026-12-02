# Picture QA: PASS

/Volumes/MiniWork/scratch/J4322-output-v02/hos_008_s06_marly_lightning_v02.mp4 · 5 cuts · 0 fail · 5 for Claude to look at full size

## Claude looks at these full size

- **0:01** row marly_1 · /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin/04_Generated-Clips/part03/raw/v01/06_marly_spark_t1.mp4 (Approved HOS 008 3D cartoon plate 06_marly_spark_t1.mp4): sharpness: upscaled 2.35x, may look soft
- **0:05** row marly_2 · /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin/04_Generated-Clips/part03/raw/v01/05_marly_garden_t1.mp4 (Approved HOS 008 3D cartoon plate 05_marly_garden_t1.mp4): sharpness: upscaled 2.35x, may look soft
- **0:09** row marly_3 · /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin/04_Generated-Clips/part03/raw/v01/02_sentry_box_t1.mp4 (Approved HOS 008 3D cartoon plate 02_sentry_box_t1.mp4): sharpness: upscaled 2.35x, may look soft
- **0:14** row marly_4 · /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin/04_Generated-Clips/part03/raw/v01/05_marly_garden_c1_t1.mp4 (Approved HOS 008 3D cartoon plate 05_marly_garden_c1_t1.mp4): sharpness: upscaled 2.35x, may look soft; low detail: edge density 0.0475 < film p5 0.0483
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
    "opening_source_out": 3.9,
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
    "last_vo_word": 15.24,
    "words_sha256": "48ff9801a27e19702dea298f86bb2b717009bb153713c70c202402e3efc69214",
    "prescription_sha256": "83860289654507f01712190f8e7bf5511c2f8edbe672d991ad3bcf31b1550728",
    "source_sample_sha256": [
      "62122a0f23034d5fb8dadd7d9105caf31921ffce28aee98c316ec56c75479b30",
      "ae6d0f233ca7929736736a42e3ff40a50148042898afeeeb516f856d6f45a416",
      "a89792c13b0fe2d60b67bd46c0e3662b932cf71a7ddc0e3a6b6c75aed0a99082",
      "fad53c1da5ddd4ded5b5d638c7dd1340df470d28a1e45f086ae747d812a36c0e"
    ],
    "source_pixel_metadata": {},
    "source_sar_policy": "absent_sar_and_dar_pixel_array",
    "rendered_frame_mae": [
      6.0746,
      1.0239,
      0.325,
      0.5572
    ],
    "render_sha256": "d59f517f37824efc0e5373f4a93cdad9992b022dc63f7ca924e2f7c4c2a43810"
  },
  "pending": [
    "human moving/phone and audio review; samples do not establish seamless motion"
  ]
}
```

Claude's own look still covers every cut on the per-row sheet: would a viewer trust this as a real, sharp, finished picture of what the sentence says?
