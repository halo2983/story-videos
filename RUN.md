# Making one story video

1. Read stories.md. Invent a rule and a plot that are clearly different from all of them.
2. `cd tools3d && ./setup.sh`
3. Style: 3D blocky fantasy characters, glowing magic, dramatic skies, one big word at a time. Put the new narration in story.json, one phrase per shot, and write shots.js again for the new story: one function per shot. lib.js has people, houses, a castle, a giant, numbers, magic circles, sparks, dust and lightning; add new things to it. This look is the quality bar asked for by the owner: blocky bodies, big square sleeves, layered gold shoulders, long patterned coats, layered anime hair, detailed eyes, textured town, focus blur. Keep it or make it better. Design new characters each time and never copy characters from other videos. In mix.py, change the shot numbers of the hit and the quiet part to fit. Never put a sound effect on a cut: only real events in the story, such as a hit, get a sound.
4. `./build.sh --still`, then look at sheet.jpg. Fix anything cut off, hidden, too bright or unreadable.
5. `./build.sh out.mp4` (about 30 to 40 minutes; run it in the background and wait; it resumes if stopped, as long as you run `python3 film.py` again and not build.sh).
6. `../tools/publish.sh out.mp4 short-slug` prints the public link.

## Story format
- First words: "In this town," then one impossible rule, told as if it were completely normal.
- Deadpan first person, fast: voice and speed as in story.json, gap 0.08. About 110 words.
- 30 to 35 shots, each a short phrase with its own picture. make.py prints the average: aim for 0.9 to 1.1 seconds.
- Nobody finds it strange. Build on the rule, let one person break it, end on a line that loops back to the start.
- Vary the structure too: a different narrator, place, time of day, kind of rule and kind of ending from the last few.

## Limits
- Fiction only. No real people, brands or existing characters. No gore, sex, self-harm, politics or dangerous stunts.
- The description always says: "A fictional story, written, drawn and narrated with AI."
