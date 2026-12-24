# Making one story video

1. Read stories.md. Invent a rule and a plot that are clearly different from all of them.
2. `cd tools3d && ./setup.sh`
3. Style: 3D blocky characters with layered anime hair, detailed blinking and talking faces, big square sleeves, long patterned coats, a textured town and soft light. This look is the quality bar asked for by the owner: keep it or make it better. The picture must be clear and the movement smooth: slow, even camera glides, no shake, no flashing.
   - story.json: the voices, then one list per shot. Each line is [who, text, pause after]. N is the narrator. Characters speak their own lines in their own voices. Put * before an important word to colour it.
   - shots.js: write it again for every story, one function per shot, in the way of the ones there. lib.js has people (options: plain, apron, cloak, scarf, beard, crown, old), town, market stalls, a room, a harbour, a castle and a giant. Add new places, clothes and faces for each story. Never copy characters or voices from other videos.
   - mix.py: set the places, the music level for each shot and any sounds that belong to the story. Never put a sound effect on a cut.
4. `./build.sh --still`, then look at sheet.jpg. Fix anything cut off, hidden, too bright or unreadable.
5. `./build.sh out.mp4` (about 45 to 60 minutes; run it in the background and wait; it resumes if stopped, as long as you run `python3 film.py` again and not build.sh).
6. `../tools/publish.sh out.mp4 short-slug` prints the public link.

## Story format
- First words: "In this town," then one impossible rule, told as if it were completely normal.
- A real story, not a list of jokes: a person who wants or misses something, a surprise that comes from the rule, a moment that means something, and a last line that gives the first lines a new meaning.
- 35 to 50 seconds, about 90 to 120 words, with two or three characters who speak.
- Shot lengths must be uneven and unpredictable, between about 1.3 and 5 seconds, for example 3.3, 3.9, 2.4, 4.2, 1.5. Never cut on a steady beat. Change shot when the story needs it. voice.py prints the lengths.
- Vary the kind of story, narrator, place, time of day and ending from the last few.

## Limits
- Fiction only. No real people, brands or existing characters. No gore, sex, self-harm, politics or dangerous stunts.
- The description always says: "A fictional story, written, drawn and narrated with AI."
