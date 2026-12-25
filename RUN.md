# Making one story video

1. Read stories.md. Invent a rule and a plot that are clearly different from all of them.
2. `cd tools3d && ./setup.sh`
3. Follow the owner's format exactly. It comes from two example videos he chose:
   - Framing: one person in the middle of the frame, seen from the waist up, camera at eye level. The head with its hair fills about half to two thirds of the width, and the eyes sit about 40% down from the top. Use shot() in shots.js for this. The camera is almost still, with one slow push in. A closer push for a shock.
   - Wide shots only to set a scene, at most about 1 in 5. Two people side by side only when something passes between them.
   - Clean, bright, simple backgrounds with one idea behind each person (a shelf, a menu board), a different colour for each person, and a counter or table along the bottom. Never a big building or a crowd behind a face.
   - People from lib2.js: man() and dog(). Round heads, soft layered hair, simple funny faces: flat, calm, happy, shock, angry, frown, squig, cry. Give each new character new hair, colours and clothes.
   - Captions: one word at a time, small bold capitals about 70% down, white with a black outline, key words pink (put * before the word in story.json). A small tag at the top: the episode, or the time in a flashback. Flashbacks are in faded brown. overlay.json holds the tags, the flashback shots and the pop-up meters.
   - The voice is first person, dry and funny. Side characters speak their own lines.
   - story.json: one list per shot, each line is [who, text, pause after]. shots.js: write it again for every story. mix.py: set the music level and place sounds for each shot. Never put a sound effect on a cut.
   - Never copy characters, stories or voices from other videos.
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
