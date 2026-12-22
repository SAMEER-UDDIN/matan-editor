# learnings.md

Corrections and preferences from Matan's feedback on each edit. Newest first.
Every rule here overrides STYLE.md when they disagree.

## 2026-12-22: Style 2 chosen (headline frame)

Matan picked dv_Tt_iIqAY and said: when asked to sequence and edit in "style number two", do this kind of
editing. Rules are in STYLE.md, "Style 2". The black space above and below the box is part of this style, so
"no big empty space" applies inside the box only. plans/style2-test.json is a look test, not an approved short.

## 2026-12-22: feedback on fousey-fake-drake, sample 2 (framing)

**Result: Matan's reply after sample 3 was "alright thats great". Use plans/fousey-fake-drake.json as the
model for split-screen framing (he did not comment on the borrowed apology close-up).**

1. **No empty wall above a head.** In every split shot the head (hat to chin) fills about 40 to 50% of its
   half and its top sits about 8% below the half's top edge; same idea in full-screen shots. Measure
   the head on a frame first, then set y, zoom and eye. Never crop the top of the head either.
2. **Whoever is talking is the one the camera is on, centred.** If the real camera cuts the speaker off,
   use clear footage of the same person talking from the same scene (`"pic"`: picture from there, sound
   from "in"), picked so mouth and hands fit the words, and tell Matan.

## 2026-12-22: feedback on fousey-fake-drake, sample 1 ("alot of mistakes")

1. **Never a mismatched frame at a cut.** One frame of the previous camera leaked in at three cuts.
   render_style1.py now replaces such frames itself; still run
   `python scripts/check_cuts.py PLAN VIDEO OUT.jpg` on every export and look at every cut.
2. **Never cut the end off a sentence.** Let every sentence finish; jump cuts must sound smooth. Keep
   neighbouring shots continuous in the source where possible (the sound is then unbroken), and
   re-transcribe the export to catch clipped words ("intern" for "internet").
3. **Overlays must be funny in a funny clip.** The July 15 calendar card was "childish": no plain graphics
   cards. Use people's faces and reactions (black-and-white sad face, live reaction, look-alikes).
4. **Opening:** if Matan speaks first, show the guest listening too (Matan on top, guest live below:
   `"bottom": {"live": [x, y, zoom, to]}`). If the guest speaks first, don't show Matan.
5. That Matan-over-guest framing can be used anywhere else it fits.
6. The story must be hooky and smooth and give a reason to watch until the end: finish on a payoff.

## 2026-12-22: Matan's brief for Style 1 (fousey-exorcism, sample 1)

**Result: Matan said sample 1 "was really gud", no changes asked. Use plans/fousey-exorcism.json as the
model for the next Style 1 shorts (pacing, zooms, blinks, overlays, sounds).**

1. Edits need slow zoom-ins AND zoom-outs, cut zooms, captions, green and red blinks, and low-key
   funny sound effects where they help.
2. **Overlays:** footage on top, picture or clip in the bottom half (reference D9kB9HFoGaM). Pictures
   are welcome too (reference 2AbdIKDL2yo). Use them freely when they fit, never force them.
3. Check speakers against the real audio before writing captions: YouTube's transcript gave a Matan
   line to Fousey. Re-transcribe the finished export too, it caught a wrong first caption.
4. Look in the long itself for overlay pictures first (the fan's selfies were already in it).

## 2026-12-20: feedback on short #1 (tarczynski-gray-aliens)

1. **Sound effects are missing.** Every short needs the channel's usual 3 to 5 sound effects: the
   **rizz** sound, the **ka-ching / cash** sound, a sound on every **green effect**, and a **deny** sound
   when someone says no. Put them in `assets/sfx/` and add them to the plan's effects (`"sfx": ...`).
2. **The speaker must be centred.** In two shots the person talking was half out of frame (the host
   on the right edge, the guest's head in the top corner). Always centre the speaker's face, eyes
   about one third down. Use `"face": <x>` on every shot so render.py finds and centres the face;
   check a contact sheet before sending.
3. **Colour effects must look clean.** A see-through colour layer (or a simple colour shift) looks
   cheap. Use a one-colour duotone tint (green, red, purple) like the Kai Cenat shorts, with a fast
   in and out. Implemented as `"type": "pulse"` in render.py.
