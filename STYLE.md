# STYLE.md (draft, waiting for Matan's approval)

House style for Matan's Shorts, learned from the 8 latest Shorts on @KaiCenatLive
(studied 2026-12-19). The reference channel is only a style example; never reuse its footage.

How it was measured: yt-dlp was blocked by YouTube's bot check, so each short was
analysed in the browser at 1080x1920: a frame every 0.1 s for cut detection (colour
histogram difference), contact sheets every 0.5 s for the first 3 s plus later key
moments, frame-by-frame (1/30 s) checks of caption changes, and pixel measurements of
caption size, position and colour. Audio could not be captured, so the audio section is
marked as unmeasured.

Shorts studied: WatrHw81o3s, T3N7bh52fDY, G9II4o4JKVM, LjkNUCj8BAg, 3zbZN3103xA,
uBQBK_AQIUo, JHnliNLIA4w, kNUKpv6AZ34.

---

## 1. Format and length

| Setting | Value |
|---|---|
| Resolution | 1080 x 1920, 9:16 |
| Length | 13 to 25 s typical (measured 4.9, 13.1, 14.3, 17.2, 18.7, 18.8, 22.1, 24.9 s). Target **15 to 22 s**. |
| Content | One single moment or story per short. Nothing else. |

## 2. Hook (first 0 to 3 s)

- **Cold open.** Start mid-action on the first spoken word or the funniest moment. No intro, no logo, no title card.
- A caption is on screen from **frame 0**.
- First cut lands at 0.7 to 1.0 s in most shorts (5 of 8), so the opening shot is short.
- Title-style text (e.g. "Kai Cenat Tries..."), if any, lives in the YouTube title, not on the video.

## 3. Pacing and cuts

| Measure | Value |
|---|---|
| Average shot length | **~1.6 s** (per short: 0.97, 1.02, 1.15, 1.58, 1.70, 1.87, 1.88; one talking-head story 4.1) |
| Shortest shots | 0.1 to 0.3 s (fast reaction bursts) |
| Cut type | Hard jump cuts. Silences, "um"s and dead air removed. |

- Cut on every pause. Keep the speaker's sentence flowing without gaps.
- Alternate between a **wide shot** and a **punch-in** (tighter crop of the same camera) every 1 to 2 s to fake a second angle.
- On a big reaction, cut to a **tight close-up of the face** (punch-in about 150 to 200%) and hold it 0.3 to 1 s.

## 4. Captions (the core of the style)

| Property | Value |
|---|---|
| Words per caption | **1 word** at a time (word-by-word, synced to speech) |
| Case | ALL CAPS |
| Font | Condensed bold sans, **Bebas Neue** look (fallback: Anton) |
| Size | Cap height **75 to 82 px** on a 1920 px tall frame, about **110 to 115 px** font size in Bebas Neue |
| Position | Horizontally centred, vertical centre at **50%** of frame height |
| Main colour | White **#FFFFFF** |
| Highlight colour | Yellow **#FFF200** on emphasis words (names, key nouns, punchlines, questions like "COMFORTABLE?") |
| Second speaker colour | Purple/magenta (about **#D94CFF**) when a second person talks, so viewers can tell who is speaking |
| Outline | Thick black stroke, about **8 to 10 px** |
| Shadow | Hard black drop shadow down-right, about **10 to 12 px** offset, no blur |
| Animation | **None.** Words hard-cut in and out on the exact frame. No pop, bounce or fade. |
| Emojis | None in the video (they go in the title) |

Rules:
- **Sound tags** describe non-speech moments in asterisks, same font: `*LAUGHING*`, `*SHOCKED*`, `*CONFUSED*`, `*CRASH OUT*`, `*TRIES ON*`, `*JUMPING*`, `*SNOWBALL*`, `*KIDS COSTUME*`, `*WTF*`, `*COOKED*`, `*NEW CAR*`. Usually white, held 0.5 to 2 s over the action.
- **Censor profanity** by replacing a vowel with `*`: `SH*T`, `D*AD`, `P*SSY`, `N*GGA`.
- Long words simply stay on longer (about 0.3 to 0.6 s); short words can flash for 0.1 to 0.2 s.
- In a split-screen layout the caption sits on the seam (50%). In a wide layout with a blurred band, it can move up to about 17% from the top so it stays over the picture.

## 5. Zooms, punch-ins, transitions, effects

- **Punch-ins:** hard cut to a tighter crop of the same shot (no animated zoom). Used constantly to make one camera look like two.
- **White flash:** on the biggest reaction, a 0.1 to 0.2 s white flash into the reaction close-up (seen in T3N7bh52fDY at 13.5 s, LjkNUCj8BAg at 9.3 s, uBQBK_AQIUo at 16.0 s).
- **Green colour pulse:** on a hype word (e.g. "MARVEL", "YEAH"), the whole frame gets a strong green/yellow tint that ramps in over about 0.1 s, holds about 0.3 s and fades out by about 0.7 s. Use at most 1 to 2 times per short.
- **Red tint:** a red-graded close-up for "cooked"/defeat reactions (JHnliNLIA4w).
- No swipe, spin or glitch transitions. No camera shake added in edit (the shake is natural handheld footage).

## 6. Layouts and framing

1. **Full-screen 9:16 crop** (default): crop the source to fill the frame, subject centred.
2. **Wide shot with blurred fill:** when the source is 16:9 and the wide view matters, scale it to fill the width and fill the empty band (about 15 to 18% at bottom or top) with a blurred, zoomed copy of the same footage. Used for openings and to show the whole room.
3. **Split screen 50/50 (top and bottom):** two people reacting to each other, or the streamer on top and the footage they're talking about on the bottom. Caption on the seam.

## 7. B-roll, sources and on-screen graphics

- No b-roll from outside the moment, no maps, no screenshots, no news banners.
- When the story refers to another moment, that footage goes in the bottom half of a split screen.
- No lower thirds, no title banners, no progress bar.
- Live-stream overlays already in the source (viewer count, chat box) are left in.

## 8. Colour and look

- Natural, bright, slightly punchy colours (average saturation about 0.35 to 0.5), no stylised grade except the effects in section 5.
- No border, no frame, no logo or watermark.

## 9. Audio (not measured)

Audio could not be captured in the browser, so this section is a placeholder until a
short can be studied with sound:
- Original audio from the moment, no voiceover.
- To confirm: background music, sound effects on the flash/pulse moments, and loudness (suggested target -14 LUFS, speech peaks around -6 dB).

## 10. Ending

- **No CTA, no outro, no end card.** The short ends right after the punchline or reaction, often on the last word.
- Endings are abrupt so the short loops back into the cold open.
- Optional: a zoom-out to the wide shot with blurred fill for the final second (JHnliNLIA4w).

---

## Example frames (local only, not in git)

`references/frames/`:
- `01_hook_captions.jpg`: first 3 s of a short, one-word captions, white and yellow
- `01_caption_closeup.jpg`: caption size, stroke and shadow up close
- `02_flash_punchin_reaction.jpg`: white flash into a `*SHOCKED*` close-up, `SH*T` censoring
- `03_sound_tags_layout.png`: sound tags and the wide shot with blurred fill
- `04_split_screen_speaker_colors.jpg`: split screen, purple captions for the second speaker
- `05_green_color_pulse.jpg`: green colour pulse on "MARVEL"
- `07_cinematic_censor.jpg`: censored words, red-tint reaction, zoom-out ending
