# How to critique a finished video

Helper: `python <skill folder>/scripts/watch.py <video.mp4> --out <temp folder>`. If `python` is missing, try `python3` or `py`. It needs ffmpeg. It prints length, size, loudness, silence and frozen spots, and saves contact sheets: `start.jpg` (first 3 seconds), `all_N.jpg` (whole video) and `end.jpg` (last 3 seconds). With `--text` it also transcribes speech if whisper-cli is installed. **Open every sheet**: you can't judge the picture without them. Frames run left to right, top to bottom, and the helper prints the timing.

1. **First 3 seconds.** Movement from the first frame, and the topic is clear without sound.
2. **The picture explains.** You see what is being said at that very moment. The camera stays until a change finishes.
3. **Readability.** Text stays long enough to read, doesn't cover faces and isn't under the app's buttons.
4. **Glitches.** Extra fingers, a cropped head, a black frame, jumps.
5. **Sound.** Words are complete, with no dropouts. Transcripts get short words wrong, so a mismatch is a reason to listen, not a verdict.
6. **Pace.** Something important changes every 2 to 4 seconds, and silence is deliberate.
7. **Ending.** The last thought has time to land, and the video doesn't cut off.

Give timestamped fixes. Smoothness and how it sounds can't be judged from frames, so put that under "Not verified". For a doubtful spot, grab frames more often, every 0.4 seconds.
