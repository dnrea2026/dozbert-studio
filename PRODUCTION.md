# Dozbert What If: production guide

Channel: https://www.youtube.com/@dozbertwhatif
Audience: English speakers, mainly UK, Denmark, Norway, Switzerland, Germany.

## Every Short
- 1080x1920, 30 fps, 25 to 40 seconds, English narration, word-by-word captions.
- The strangest moment comes in the first 2 seconds. No greeting, no intro.
- The last line leads back into the first one, so the video loops.
- Dozbert (bean body, striped nightcap, tired eyes) is in every episode.
- Vary the story shape, setting and jokes. Never reuse the previous episode's structure.
- Check every factual claim against at least two sources. Mark jokes as jokes.
- No stunts people could copy without a clear "don't try this".
- No real people drawn, no brand logos, no copyrighted characters or music.

## Upload
- Private first. The owner reviews and publishes.
- Not made for kids. Don't notify subscribers for tests.

## Build (run inside an episode folder)
1. `pip install cairocffi kokoro-onnx soundfile opencv-python-headless`, plus ffmpeg.
2. Font: Lilita One (npm `@fontsource/lilita-one`), converted to TTF in `~/.fonts`.
3. Voice model: `kokoro-v1.0.int8.onnx` as `tts/m.onnx` and `voices-v1.0.bin` as `tts/v.bin`,
   from github.com/thewh1teagle/kokoro-onnx, release `model-files-v1.0`. Voice: `am_michael`.
4. `python3 tts.py` makes the narration, `python3 snd.py` the music and effects.
5. `python3 r.py still out.jpg 0 5 10` draws test frames; `python3 r.py render 0 1 2 3 4 5 6 7` renders the scenes.
6. Join the scenes with ffmpeg concat (`-c:v copy`) and add `mix.wav` with `loudnorm=I=-14:TP=-1.5`.

New episodes import the shared kit in `studio/dozbert.py`; see `episodes/002-earth-stops/r.py`.

`brand/kit.py` redraws the logo and banner; run it beside `r.py` and `meta.json`.

## Episodes
| # | Title | Status |
|---|---|---|
| 001 | What Happens If You Don't Sleep for 11 Days? | Scheduled 29 Dec 2026, 00:00 WIB |
| 002 | What If Earth Stopped Spinning for 1 Second? | Video ready, planned 31 Dec 2026, 00:00 WIB |
