---
name: film-render
description: Render a film piece by piece with little processor and graphics time, and check the finished file. Use before, during and after a render or when one broke off.
---

# Render

## Before

1. The critics passed the script and the sample. The sound is finished, every graphic is there.
2. Draw a few frames at full size, from the start, the middle and the end, and measure the seconds per frame.
3. Run `python3 -m studio todo PLAN FOLDER KEPT SECONDS`. It lists the shots to draw and the time they need. Too long? Change the technique before you lower the size.
4. Look at memory, temperature and other heavy work. Run one heavy job at a time.

## During

- Render each listed shot without sound into a file of its own. Write to a temporary name and rename it when it is whole.
- Look at the shot, then run `keep` for it. A broken render then loses one shot and not the film.
- When the machine gets too hot, pause; do not lower the quality in the middle of a film.
- Let a timer watch the files. Estimate the end from finished frames, not from a preview.
- Start a browser in a process group of its own and end the whole group, also after a fault.

## On another machine

- Send only the page, the models and the plan, never recordings or private rooms.
- Everything the page needs lies in the package; it asks the internet for nothing.
- Draw the same frames twice and compare them before you send a long job.
- An order that was sent is no order that runs. Compare the checksum of what comes back.

## After

1. Join the shots with the sound, then compare the length with the sound.
2. Decode the whole file once: `ffmpeg -nostdin -v error -xerror -i FILM -f null -`.
3. Compare neighbouring frames in 3D shots. A single jump that is no planned cut means that something flickered.
4. Look at beginning, middle, end and every change of technique. Then watch the film.

A file that decodes can still show an empty board. Say what was measured, what was seen as stills and what was watched.
