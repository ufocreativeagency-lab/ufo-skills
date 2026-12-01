---
name: ai-video-editor
description: Turn Claude Code into a video editor. Set up the tools (Node 22+, FFmpeg/ffprobe, faster-whisper, yt-dlp, Remotion and HyperFrames skills), learn the user's editing style from 3–5 reference videos without copying them (style.md), then edit raw footage into a 1080x1920 reel (silences removed, synced captions, motion graphics, background music, -14 LUFS). Use when the user asks to set up an AI video editor, learn an editing style from references, or edit raw footage into a reel.
---

# AI Video Editor (UFO Creative)
Folder layout: `Raw Footage/`, `References/`, `Exports/`.
Run the three steps in `PROMPTS.md` in order:
1. **Setup**: install and test every tool. Write `SETUP.md`.
2. **Learn the style**: analyse the references (frames, transcript, cut pace, captions, colours, motion, music, ending), write `style.md` with measurable rules, and render a 5s test.
3. **Edit**: transcribe with word timestamps → cut silences and retakes → captions → motion graphics (HyperFrames or Remotion) → royalty-free music → `Exports/final.mp4` 1080x1920 → check frames. Then apply follow-up tweaks such as "make the title bigger".

Never install anything that needs admin rights without explaining the command to the user first. The result should resemble the references, not copy them.
