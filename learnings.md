# learnings.md

Corrections and preferences from Matan's feedback on each edit. Newest first.
Every rule here overrides STYLE.md when they disagree.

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
