# STYLE.md (draft, waiting for Matan's approval)

House style for Matan's Shorts, learned from the 16 latest Shorts on @KaiCenatLive
(studied 2026-12-19). The reference channel is only a style example; never reuse its footage.

How it was measured: yt-dlp was blocked by YouTube's bot check, so each short was
analysed in the browser at 1080x1920: a frame every 0.1 s for cut detection (colour
histogram difference), contact sheets every 0.5 s for the first 3 s plus later key
moments, frame-by-frame (1/30 s) checks of caption changes, and pixel measurements of
caption size, position and colour. Audio could not be captured, so the audio section is
marked as unmeasured.

Shorts studied (newest first): WatrHw81o3s, T3N7bh52fDY, G9II4o4JKVM, LjkNUCj8BAg,
3zbZN3103xA, uBQBK_AQIUo, JHnliNLIA4w, kNUKpv6AZ34, vW6bh-OVsr8, RA0tfZAT1wE,
-qNgwwkt_xI, _hjNj3P1Xoc, bG4zn5hUZGs, _BKTNnY-m9U, oQbDwcRwRcM, Z-zmFoMQih0.

**Before/after example:** Z-zmFoMQih0 is the same moment as kNUKpv6AZ34 posted almost
raw (23.7 s, no captions, no cuts). The edited version is 18.7 s: about 21% trimmed,
cut on every pause, captions and a colour pulse added. That gap is what this style adds.

---

## 1. Format and length

| Setting | Value |
|---|---|
| Resolution | 1080 x 1920, 9:16, 30 fps |
| Length | Measured 4.9 to 24.9 s across the 15 edited shorts, median **14.5 s**. Target **12 to 20 s**. |
| Content | One single moment or story per short. Nothing else. |
| Trim | Expect to cut about 20% of the raw moment (pauses, "um"s, setup). |

## 2. Hook (first 0 to 3 s)

- **Cold open.** Start mid-action on the first spoken word or the funniest moment. No intro, no logo, no title card.
- A caption is on screen from **frame 0**.
- First cut or punch-in lands at 0.6 to 1.6 s in most shorts, so the opening shot is short.
- Common openers: (a) a wide shot of the whole scene with blurred fill, then punch in; (b) a split screen of the person and who they're talking to; (c) a narrative action tag over the action (e.g. `*GREETS KAI*`).
- Title-style text lives in the YouTube title, not on the video.

## 3. Pacing and cuts

| Measure | Value |
|---|---|
| Average shot length | **~1.2 to 1.9 s** in most shorts (median 1.35 s). Talking-story shorts run 3 to 4 s per shot, broken up by punch-ins. |
| Shortest shots | 0.1 to 0.3 s (fast reaction bursts) |
| Cut type | Hard jump cuts. Silences, "um"s and dead air removed. |

- Cut on every pause. Keep the speaker's sentence flowing without gaps.
- Alternate between a **wide shot** and a **punch-in** (tighter crop of the same camera) every 1 to 2 s to fake a second angle.
- On a big reaction, cut to a **tight close-up of the face** (punch-in about 150 to 200%) and hold it 0.3 to 1 s.

## 4. Captions (the core of the style)

| Property | Value |
|---|---|
| Words per caption | **1 word** most of the time, **2 words** for short pairs ("I GOT", "A QUESTION", "OVER HERE!"). Never a full line. |
| Case | ALL CAPS, with punctuation kept (`ME?`, `WHAT?!`, `STREAM!`) |
| Font | Condensed bold sans, **Bebas Neue** look (fallback: Anton) |
| Size | Cap height **75 to 82 px** on a 1920 px tall frame, about **110 to 115 px** font size in Bebas Neue |
| Position | Horizontally centred, vertical centre at **50%** of frame height (see layout rules below) |
| Outline | Thick black stroke, about **8 to 10 px** |
| Shadow | Hard black drop shadow down-right, about **10 to 12 px** offset, no blur |
| Animation | **None.** Words hard-cut in and out on the exact frame. No pop, bounce or fade. |
| Emojis | None in the video (they go in the title) |

**Colour = who is speaking** (confirmed across 16 shorts):

| Speaker | Colour |
|---|---|
| Main person (the channel's star) | White **#FFFFFF** |
| Second speaker | Yellow **#FFF200** |
| Third speaker | Purple/pink (about **#D94CFF** to **#E07BFF**) |
| Narrative/action tag in a silent stretch | White, yellow or red **#FF2A2A** (red for the key action, e.g. `*GREETS KAI*`) |

Rules:
- **Sound and action tags** in asterisks, same font, describe non-speech moments: `*LAUGHING*`, `*SHOCKED*`, `*SCREAMING*`, `*HYPED*`, `*CONFUSED*`, `*CRASH OUT*`, `*THINKING*`, `*COOKED*`, `*GGS*`. Held 0.5 to 2 s over the action.
- **Silent stretches tell the story with tags**: when nobody talks, a run of tags narrates what happens (`*GREETS KAI*` → `*PEDRO PASCAL*` → `*IGNORES KAI*` → `*SITS*` → `*IGNORING*` → `*SIGNALS*`).
- **Censor profanity** by replacing a vowel with `*`: `SH*T`, `D*AD`, `P*SSY`, `N*GGA`.
- Long words stay on longer (about 0.3 to 0.6 s); short words can flash for 0.1 to 0.2 s.
- **Position by layout:** full-screen → 50%. Split screen → on the seam at 50%. Wide shot with blurred bands → over the picture, about **17 to 22% from the top**.

## 5. Zooms, punch-ins, transitions, effects

- **Punch-ins:** hard cut to a tighter crop of the same shot (no animated zoom). Used constantly to make one camera look like two.
- **White flash:** on the biggest reaction, a 0.1 to 0.2 s white flash into the reaction close-up (seen in 5 of 16 shorts, e.g. T3N7bh52fDY at 13.5 s, RA0tfZAT1wE at 6.7 and 9.8 s).
- **Colour pulse (clean one-colour tint):** on a key word the whole picture turns into a single colour (a duotone: brightness kept, all hues replaced by one colour, so it looks clean, not like a see-through colour layer on top). In about 0.07 s, hold 0.35 to 0.6 s, out in about 0.2 s. Captions stay their normal colour on top.
  - **Green** for hype or when someone says "green" (e.g. "MARVEL", "YEAH").
  - **Red** for a punchline, roast or a "no" (e.g. "SHORT" in RA0tfZAT1wE).
  - **Purple** for weird or absurd moments.
  - Use 2 to 4 per short, never two of the same colour back to back.
- **Red tint:** a red-graded close-up for "cooked" or defeat reactions (JHnliNLIA4w).
- No swipe, spin or glitch transitions. No camera shake added in edit (the shake is natural handheld footage).

## 6. Layouts and framing

1. **Full-screen 9:16 crop** (default): crop the source to fill the frame. **The person speaking must always be centred**: face horizontally in the middle, eyes about one third down the frame, never cut off at the edge. render.py does this with face detection: give each shot `"face": <rough x of the speaker>`.
2. **Wide shot with blurred fill:** for 16:9 sources when the whole scene matters (openers, group shots). Scale the footage to fill the width and fill the empty bands (about 15 to 25% total, top and/or bottom) with a blurred, zoomed copy of the same footage.
3. **Split screen 50/50 (top and bottom):** two people reacting to each other (person top, the people they're talking to bottom), or the streamer on top and what they're talking about on the bottom. Caption on the seam.

## 7. B-roll, sources and on-screen graphics

- No b-roll from outside the story. No maps, news banners or lower thirds.
- When someone mentions something (a meme, a product, another clip), show it **in the bottom half of a split screen**: a still image, a screenshot or the clip itself (RA0tfZAT1wE shows a meme still and a Funko product image).
- No title banners, no progress bar.
- Live-stream overlays already in the source (viewer count, chat box) are left in.

## 8. Colour and look

- Natural, bright, slightly punchy colours (average saturation about 0.35 to 0.5), no stylised grade except the effects in section 5.
- No border, no frame, no logo or watermark.

## 9. Audio and sound effects

- Original audio from the moment, no voiceover, no background music. Loudness -14 LUFS.
- **Sound effects are required** (Matan's feedback, 2026-12-20). The channel reuses the same 3 to 5 sounds in almost every short:

| Sound | When | File (assets/sfx/) |
|---|---|---|
| **Rizz** sound | a smooth, confident or charming line, often the last line | `rizz.*` |
| **Ka-ching / cash register** | money, a win, a "you got cooked" moment | `cash.*` |
| **Green-effect sound** | together with every green colour pulse | `green.*` |
| **Deny sound** | someone says no, refuses, or is proven wrong | `deny.*` |

- 3 to 5 sound effects per short, each lined up with a colour pulse, flash or the word it reacts to.
- Effects sit under the dialogue (about 55 to 70% volume) and never cover a key word.

## 10. Ending

- **No CTA, no outro, no end card.** The short ends right after the punchline or reaction, often on the last word.
- Endings are abrupt so the short loops back into the cold open.
- Optional: a zoom-out to the wide shot with blurred fill for the final second (JHnliNLIA4w, bG4zn5hUZGs).

---

## Example frames (local only, not in git)

`references/frames/`:
- `01_hook_captions.jpg`: first 3 s of a short, one-word captions
- `01_caption_closeup.jpg`: caption size, stroke and shadow up close
- `02_flash_punchin_reaction.jpg`: white flash into a `*SHOCKED*` close-up, `SH*T` censoring
- `03_sound_tags_layout.png`: sound tags and the wide shot with blurred fill
- `04_split_screen_speaker_colors.jpg`: split screen, purple captions for another speaker
- `05_green_color_pulse.jpg`: green colour pulse on "MARVEL"
- `07_cinematic_censor.jpg`: censored words, red-tint reaction, zoom-out ending
- `08_edited_version.jpg` and `16_raw_unedited_same_moment_as_08.jpg`: before/after of the same moment
- `10_red_pulse_split_images.jpg`: red colour pulse, split screen showing a meme and a product image
- `12_action_tags_silent.jpg`: a silent stretch told with action tags, including red
- `13_speaker_colors_wide_blur.jpg`: white for the main person, yellow for the second speaker, wide layout with the caption near the top

---

# Style 1: "Matan Show Clips" (the simple style)

Matan's pick for the first style to learn (2026-12-22). For a Style 1 short these rules win over
sections 1 to 10 above. Editing reference: @matanlive 22D3qR-rKn4. Colour blink reference:
ZUdM_6ak1rk at 0:01. Studied in the browser (frames every 0.1 s for those two, 30-frame sheets for
15 more from @matanlive and @matanevenoff). Audio was not analysed.

**Shape of the short**
- Any length under 60 s. The 11 shorts @matanlive cut from the Fousey episode run 11 to 31 s.
- Hook: the host's strangest question from the first word, no intro.
- Flow: each line answers the one before it, everything else is cut. Lines can be skipped or
  REORDERED when it builds better (D9kB9HFoGaM moves the party regret to the very end).
- Turn: the insult or twist, then a white flash into the victim's silent reaction with a tag
  (`*seething*`, `*shocked*`).
- End: on that reaction or one last short line. No outro.

**Cuts and zooms**
- Full-frame 9:16 crop of ONE person at a time, cut to whoever speaks. 22D3qR-rKn4: cuts at 0.6,
  1.2, 5.5, 7.5, 8.6, 11.5 and 14.9 s (8 shots in 15.9 s, about 2 s each).
- Quick cutaway to the listener (about 0.6 s) inside a question, then back.
- Cut zooms: hard punch-in on the same person for a strong line (YhlveW3kwrw, kpp-2Cz0DPA).
- White flash: full white in one frame, fades out over about 0.4 s.
- When something is mentioned, show it: small picture over the lower half, or a split screen.

**Green and red blinks** (22D3qR-rKn4 has none; Matan wants them added from ZUdM_6ak1rk)
- Whole picture goes to a full green or red tint in ONE frame, no hold, then fades evenly back to
  normal over about 0.4 s. (Section 5's pulse holds 0.35 to 0.6 s; a blink does not.)
- Lands on a key word (green) or a laugh/punchline (red). Use `"blink"` in scripts/render_style1.py.

**Captions**
- 2 to 4 words at a time, mostly lowercase, heavy rounded sans, black outline, centred at 50% height.
- Fades in over about 0.1 s. White = host, yellow = guest, green = third person.
- Swearing is censored with `*`; reactions use `*tags*`.

**How to render it:** `scripts/render_style1.py` (plan format at the top of the file; example:
plans/fousey-exorcism.json). Caption font: Poppins Black. Sound effects come from `scripts/make_sfx.py`.

---

# Style 2: "Headline Frame"

Matan's pick (2026-12-22). When Matan asks for a sequence or an edit "in style number two", use this, and
these rules win over everything above. Reference: @MatanEvenShorts dv_Tt_iIqAY. Checked against GD3eDmVqPOo
(5.6M views), be9bNuaeYPA, 4nS4bGIkYKU, 2HSqRSgYV_I and tqycRDbI5Zg from the same channel. Studied in the
browser, frame by frame; pictures only. Only the loudness of dv_Tt_iIqAY was read: no steady music bed shows
in the gaps between words, and which sounds sit under the tags at 10.6 to 12.5 s is not known.

**Layout (1080 x 1920, never changes during the short)**
- Plain black background. Video in a rounded box: x 68 to 1012, y 485 to 1435 (944 x 950, corner radius 55).
- Headline above the box from the first to the last frame: 2 short centred lines (sometimes 1), capital
  letters 52 px high, centred at y 306 and 382. Nothing below the box.

**Headline**
- 4 to 8 words, Every Word Capitalised, no emoji or full stop. White with 1 or 2 key phrases in yellow or red.
- It teases the joke without giving away the punchline: "He Locked In For One Second", "The Only One Who
  Caught Him", "She Just Accepted It", "When Island Boy Got Humbled".

**Sequence**
- 8 to 24 s (the six run 8.0, 9.2, 9.7, 13.8, 14.2 and 24.3 s). One question or claim, one exchange, one payoff.
- Opens on the first word, no intro. Usually Matan's question; sometimes the guest's line that he answers.
- Each line answers the one before. Dead air is cut out.
- Ends on the last word of the payoff, or on a silent reaction of 0.5 to 1 s, sometimes with a tag
  (`*Shocked*`). No outro, and it loops straight back into the first word.

**Cuts and framing**
- Hard cuts only, to whoever is speaking. No flash, no blinks, no slow zoom, no split screen, no pictures.
- Few cuts: dv_Tt_iIqAY has 8 shots in 14.2 s (cuts at 3.25, 5.5, 6.6, 8.35, 9.6, 10.45, 11.55), two of them
  jump cuts inside one answer. One shot can hold 5 to 7 s when the line is good (2HSqRSgYV_I, GD3eDmVqPOo).
- Head and upper body of the speaker, centred, eyes about 30% down the box. Go to a two-shot when people
  touch or act together, and to a closer shot on the last reaction.

**Captions**
- 1 to 3 words, centred at y 962 (the middle of the box), capitals about 46 px high, heavy rounded sans, black
  outline with a small shadow. They hard cut in and out: no fade, no pop.
- Matan is YELLOW and the guest GREEN (not the same as Style 1). A third speaker is red.
- Tags in `*Asterisks*` for actions: white, red for the funny one, or the colour of the person reacting.
- Swearing is censored with `*`.

**How to render it:** `scripts/render_style2.py` (same plan as Style 1 plus `"title"`; it refuses blinks,
flashes and overlays). Example: plans/style2-test.json. Then check cuts, captions and loudness as usual.
