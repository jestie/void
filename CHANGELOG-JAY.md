# What's new in Jay

Jay has her own version number (`app/JAY_VERSION`), next to Void's (`app/VERSION`), which follows the original project.
Settings shows both. Bigger number in the middle = something new she can do; at the end = fixes only.

## 1.3.0 (25 December 2026, on Void 1.7.0)

**New**
- **Christmas mode**: santa hat, scarf, falling snow, fairy lights and rosy cheeks. "Christmas mode" / "Christmas mode
  off", or `/xmas`. Taking it off brings back the look she had on. The santa hat is also in Settings → Look.
- **Use the GPU** (advanced, off by default): moves her hearing to an NVIDIA card, with a more accurate speech model.
  "Use the GPU", "stop using the GPU", "are you using the GPU?", `/gpu`, or the switch in Settings. Downloads about 1 GB
  the first time, and tries the card in a separate process first, so a broken driver can't take her down. Works on WSL too.
  Until you ask, she now listens on the CPU, also on computers where Void used the card by itself.

**Better**
- Her voice is louder (about 7 dB), so she can be heard in a screen recording.
- On WSL her voice plays straight through Windows when `ffplay.exe` is installed: it starts sooner, and keeps going when
  WSLg's sound bridge locks up. (`"voice_out": "linux"` in the config goes back to the old way.)
- Happy sentences are no longer pitched up, and her own announcements always use her normal voice.

**Fixed**
- She said everything twice when your Claude Code setup ends replies with a "🔊 short version" line for a voice hook.

## 1.2.0 (7 December 2026, on Void 1.7.0)

- **Hacker mode**: neon-green face, code rain, scanlines, glitches, a hoodie and terminal captions. "Hacker mode" /
  "hacker mode off", or `/hacker`.

## 1.1.0 (5 November 2026)

- Moved to Void 1.7.0: helpers (little Voids), the macOS app and Win+Space push-to-talk.

## 1.0.0 (24 October 2026)

- Meet Jay: the doll, soft and almond faces, colours and voices that follow her mood, 96 smileys, spins and tricks.
- On WSL: pick any Windows microphone, and "keep on top".
