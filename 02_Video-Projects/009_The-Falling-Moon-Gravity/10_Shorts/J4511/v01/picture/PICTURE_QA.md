# Picture QA: PASS

/Volumes/MiniWork/scratch/J4511/out/hos_009_s05_astronauts_float_v01.mp4 · 6 cuts · 0 fail · 6 for Claude to look at full size

## Claude looks at these full size

- **0:01** row float_1 · /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/04_Generated-Clips/part05/raw/v01/06_iss_apple_t1.mp4 (Approved HOS 009 3D cartoon plate 06_iss_apple_t1.mp4): sharpness: upscaled 2.35x, may look soft
- **0:04** row float_2 · /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/04_Generated-Clips/part01/raw/v01/02_apple_and_moon_t1.mp4 (Approved HOS 009 3D cartoon plate 02_apple_and_moon_t1.mp4): sharpness: upscaled 2.35x, may look soft; low detail: edge density 0.0159 < film p5 0.0199
- **0:08** row float_3 · /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/04_Generated-Clips/part05/raw/v01/05_iss_orbit_t1.mp4 (Approved HOS 009 3D cartoon plate 05_iss_orbit_t1.mp4): sharpness: upscaled 2.35x, may look soft
- **0:12** row float_4 · /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/04_Generated-Clips/part03/raw/v01/05_shot_orbit_t1.mp4 (Approved HOS 009 3D cartoon plate 05_shot_orbit_t1.mp4): sharpness: upscaled 2.35x, may look soft
- **0:16** row float_5 · /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/04_Generated-Clips/part03/raw/v01/01_really_falling_t1.mp4 (Approved HOS 009 3D cartoon plate 01_really_falling_t1.mp4): sharpness: upscaled 2.35x, may look soft
- **0:18** row float_6 · /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/04_Generated-Clips/part05/raw/v01/06_iss_apple_t1.mp4 (Approved HOS 009 3D cartoon plate 06_iss_apple_t1.mp4): sharpness: upscaled 2.35x, may look soft; terminal loop: prescribed return classified; human moving/phone and audio review; samples do not establish seamless motion

## Prescribed terminal return (not a seamless-motion ruling)

```json
{
  "status": "rendered_correspondence",
  "eligible_cut": 5,
  "errors": [],
  "evidence": {
    "source": "/Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/04_Generated-Clips/part05/raw/v01/06_iss_apple_t1.mp4",
    "sha256": "fdb9d44a9758029c16b0a31ce6266b932832faad8a5c009f0b4afd48f9183187",
    "source_in": 3.7,
    "source_out": 4.6,
    "opening_source_in": 4.6,
    "opening_source_out": 7.3999999999999995,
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
          "x": 1716,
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
    "last_vo_word": 17.55,
    "words_sha256": "a00af827df1e2cc6dc149aed136039912ae5366423f6bceb65466ee108f415a3",
    "prescription_sha256": "5f899fc39321eb15bfb4b5a483f9254ecb25175bfb5a1735e545c8fdbe21d96c",
    "source_sample_sha256": [
      "5be8b462a9d2232c2fc21c0c2ccc224084b2ad8264810e617e99b55d7790cc01",
      "d4723fbfd56c87f1b0e3b1918f154d3c2c1b7e980b2106530ca8289ab1dacf5b",
      "31637d202d798077d4589a272a63642ad7657c1ca77340ce40ee532485e9f15b",
      "35e10321885d541d9dea8cde7792703aa72c3e142c72f5be2a889f2eaa3544ee"
    ],
    "source_pixel_metadata": {},
    "source_sar_policy": "absent_sar_and_dar_pixel_array",
    "rendered_frame_mae": [
      5.0284,
      1.2186,
      1.4295,
      0.5295
    ],
    "render_sha256": "592aa8e75438065b7ecbaab02ddcedea695c8073b133adfa83d0fa0ec028c2be"
  },
  "pending": [
    "human moving/phone and audio review; samples do not establish seamless motion"
  ]
}
```

Claude's own look still covers every cut on the per-row sheet: would a viewer trust this as a real, sharp, finished picture of what the sentence says?
