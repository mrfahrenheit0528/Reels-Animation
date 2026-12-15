# Reels Animation

Animated 9:16 music-history reels for **Music In Life**, built in Blender (cel-shaded cartoon style).

## Pipeline
1. `scripts/`: script, fact check, ElevenLabs voiceover text, posting captions
2. `audio/`: voiceover recordings
3. `blender/`: build scripts (`reel_tools.py` shared helpers, `build_XX.py` per reel, `timing_XX.py` voiceover timing)
4. Render: `blender -b <file>.blend -y -P blender/render_preview.py` (40% preview) or `render_final.py` (1080x1920),
   then mux with ffmpeg
5. `renders/`: final MP4s and channel art (profile picture, cover, YouTube banner)

## Reels
| # | Song | Status |
|---|------|--------|
| 01 | I Saw Mommy Kissing Santa Claus | done |
| 02 | Last Christmas | done |
| 03 | Jingle Bells | next |
| 04 | Christmas in Our Hearts | planned |
| 05 | Rudolph the Red-Nosed Reindeer | planned |
| 06 | All I Want for Christmas Is You | planned |
