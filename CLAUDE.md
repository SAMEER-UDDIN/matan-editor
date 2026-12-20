# CLAUDE.md

Editing setup for Matan's Shorts channel. Work only inside this folder (E:\matan-editor).
Never touch E:\video-editor or anything else outside it.

## When Matan says "do my news editing" (or sends a video to cut a short from)

1. Read **STYLE.md** and **learnings.md** first. learnings.md wins where they disagree.
2. Get the clip into `raw/`. yt-dlp is blocked by YouTube's bot check on this PC, so Matan
   downloads videos himself (usually to `C:\Users\Sameer\Downloads\Video`); copy the file into `raw/`.
   With a `cookies.txt` in this folder, `yt-dlp --cookies cookies.txt <url>` works instead.
3. Transcribe: `python scripts/transcribe.py raw/<file>.mp4` (GPU, large-v3, about 15 min per 45 min).
   This writes `<file>.words.json` and `<file>.transcript.txt`.
4. Pick the moment: read the transcript, choose a self-contained 12 to 20 s moment with a strong
   cold open and a punchline ending. `python scripts/words.py raw/<file>.words.json START END`
   prints word timings. Look at frames (ffmpeg contact sheet) to see camera angles and who is where.
5. Write a plan in `plans/<name>.json` (format documented at the top of `scripts/render.py`):
   shots cut on pauses, punch-ins, `"face"` on every shot, speaker colours, 2 to 4 colour pulses,
   a flash on the biggest reaction, and 3 to 5 sound effects from `assets/sfx/`.
6. Render: `python scripts/render.py plans/<name>.json` (add `--preview` for a quick draft).
   Output goes to `exports/`.
7. Check a contact sheet of the export (speaker centred, captions readable, effects clean) and loudness.
8. Send it to Matan and ask for feedback. **Add every correction to learnings.md** (dated, with the
   short's name) and update STYLE.md / scripts if it's a lasting rule. Commit and push to GitHub.

## Rules

- Reference shorts in /references are for style study only. Never reuse them in Matan's videos.
- GitHub repo: https://github.com/SAMEER-UDDIN/matan-editor (private). Commit and push changes.
  raw/, exports/, references/, cookies.txt and video files are never committed.
- Don't use other ways to get around YouTube's bot check (e.g. switching yt-dlp player clients).
- Ask before installing new software.

## Tools on this PC

ffmpeg 9 (use `-/filter_complex file`, not `-filter_complex_script`), Python 3.12 with faster-whisper
(+ NVIDIA cuBLAS/cuDNN pip libraries), OpenCV, yt-dlp, RTX 3060 Ti. Caption font: assets/fonts/BebasNeue-Regular.ttf.
