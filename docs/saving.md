# Saving

A film costs an agent twice: tokens for thinking, computing time for drawing. Both get smaller when nothing is done a second time.

## Tokens

- **Let the program count.** Length, speaking time, missing explanations and changed shots need no model.
- **Read one skill at a time.** Each covers one step, so an agent that mixes sound never reads about cameras.
- **Correct the plan, not the film.** A weak scene costs a few lines in the plan. After the render it costs the scene.
- **Give critics the plan only.** They need no chat history, and one round judges all points of a role.
- **Never let a model wait.** A timer looks after a running render; the model comes back for the result or a fault.

## Processor and graphics card

- **Draw fewer frames.** A still, a loop or a drawing that rests needs a fraction of the frames that are shown. The lighthouse example shows 3,250 frames and draws 752 of them.
- **Draw only what changed.** `todo` compares each shot with the last one you kept: its description, its size and its input files.
- **Let still and loop shots grow for free.** When only their length changes, they are not drawn again.
- **Finish the sound first.** A new voice changes every length and with it the drawings.
- **Wait for every graphic.** `todo` stops when an input file is missing, because a stand-in means drawing twice.
- **Measure, then promise.** Draw a few frames at full size and hand their time to `todo`. It adds a fifth as reserve.

Keep 3D for the few moments that need depth. Unload local AI models before a render, and run one heavy job at a time.
