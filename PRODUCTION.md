# Dozbert What If: production guide

Channel: https://www.youtube.com/@dozbertwhatif
Audience: United States first, then other English speakers. Topic choice, hooks, titles and learning from results: read `SEO.md`.

## Every Short
- 1080x1920, 30 fps, 22 to 38 seconds, American English narration with US units, word-by-word captions.
- The strangest moment comes in the first 2 seconds. No greeting, no intro.
- The last line leads back into the first one, so the video loops.
- Dozbert (bean body, striped nightcap, tired eyes) is in every episode.
- Vary the story shape, setting and jokes. Never reuse the previous episode's structure.
- Check every factual claim against at least two sources. Mark jokes as jokes.
- No stunts people could copy without a clear "don't try this".
- No real people drawn, no brand logos, no copyrighted characters or music.

## Upload
- Through Buffer (YouTube Shorts), one per 24 hours on the free plan. Slot: 00:00 Asia/Jakarta (noon in New York, winter time).
- Not made for kids. Category 27 (Education) or 28 (Science & Technology).
- Title, description and hashtags: SEO.md part 4. `python3 studio/seo.py episodes/NNN-name` must print OK.

## Build a new episode
1. `bash studio/setup.sh` once per workspace.
2. Make `episodes/NNN-short-name/` with three scripts. Each starts with `import sys;sys.path.insert(0,'../../studio')`.
   - `tts.py`: `from voice import say; say([(scene, "text", speed, pause), ...])`. 7 to 10 scenes, speed 1.0 to 1.18, 70 to 95 words.
     The voice is fixed: Dozbert's warm storyteller, set in `studio/voice.py`. Do not change it without the owner. Use commas, '...', '?' and '!' to shape the tone; end statements with a full stop so the voice falls.
     Write numbers the way they should be spoken if a digit form could be misread.
   - `r.py`: `from dozbert import *`, `T,LN,B=load()`, one function `sN(c,t,g)` per scene (t = time in the scene, g = time in the video),
     then `run(S,T,B,captions(LN,T,{...}))`. Follow `episodes/002-earth-stops/r.py`; the kit has guy (Dozbert), sheep, badge, rays, floor, txt, limb, zoom.
     The WT argument gives long spoken numbers a bigger weight, e.g. `{'1670':30}`.
   - `snd.py`: `from sound import *`, `from r import T,B,LN`, then `X=Mix(T); X.music(...); X.cuts(B); ...; X.finish()`. New chords, tempo and effects each time.
3. `python3 tts.py`, then `python3 r.py still s.jpg 0 2 5 ...` with a frame from every scene. Look at the picture:
   no text cut off or overlapping, captions (y about 1440) clear, every scene recognisable. Fix and look again.
4. `python3 snd.py`, then `../../studio/build.sh Output_Name`. Look at a few frames of the finished file.
5. The last frame should match the first one, and the last words should run into the first line.

`brand/kit.py` redraws the logo and banner; run it beside episode 001's `r.py` and `meta.json`.
`studio/monitor.html` is the source of the "Mesin Dozbert" monitor page.

## Episodes
| # | Title | Status |
|---|---|---|
| 001 | What Happens If You Don't Sleep for 11 Days? | Scheduled 28 Dec 2026, 00:00 WIB |
| 002 | What If Earth Stopped Spinning for 1 Second? | Scheduled 29 Dec 2026, 00:00 WIB |
| 003 | What If You Fell Through the Entire Earth? | Scheduled 30 Dec 2026, 00:00 WIB |
