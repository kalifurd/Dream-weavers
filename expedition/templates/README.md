# Season templates (local only)

The builder needs an official season cache file as a structural template. Those files are Hello Games data, so they are **git-ignored and never committed**.

To get one:

1. Open the generator at https://cwmonkey.github.io/nms-expeditions (or clone `cwmonkey/nms-expeditions`).
2. Download **Aquarius Redux 2** (`patched/15_AQUARIUS_REDUX_2_SEASON_DATA_CACHE.JSON` in the repo). Use it because it's the current ocean expedition and is running live on 7.15.
3. Save it here as `expedition/templates/AQUARIUS_R2.JSON`.

Then:

```
python3 tools/build_season.py --template expedition/templates/AQUARIUS_R2.JSON --profile gate1
```
