# Making one story video

1. Read stories.md. Invent a rule and a plot that are clearly different from all of them.
2. `cd tools && ./setup.sh`
3. Write `story.py` in the way of example_story.py. It imports kit.py and dumps `story.json`. Draw new places, objects and characters for this story: do not reuse the example's shots, its people or its colours as they are.
4. `python3 story.py && python3 make.py story.json out.mp4 --still`, then look at `w/sheet.jpg`. Fix anything cut off, overlapping, unreadable or wrong. Keep the subject above the captions (y 1230 to 1530).
5. `python3 make.py story.json out.mp4`
6. `./publish.sh out.mp4 short-slug` prints the public link.

## Story format
- First words: "In this town," then one impossible rule, told as if it were completely normal.
- Deadpan first person, fast: voice am_puck, speed 1.1, gap 0.08. About 110 words.
- 30 to 35 shots, each a short phrase with its own picture. make.py prints the average: aim for 0.9 to 1.1 seconds.
- Nobody finds it strange. Build on the rule, let one person break it, end on a line that loops back to the start.
- Vary the structure too: a different narrator, place, time of day, kind of rule and kind of ending from the last few.

## Limits
- Fiction only. No real people, brands or existing characters. No gore, sex, self-harm, politics or dangerous stunts.
- The description always says: "A fictional story, written, drawn and narrated with AI."
