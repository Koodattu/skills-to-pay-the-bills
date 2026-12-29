# Goal messages

Replace everything in `[BRACKETS]` except `[NOTES]`, which the user fills in. The second model that checks a goal sees
only the conversation, so each finish line names what must be shown there.

## Quick

No brief needed. Use it as it is, in a new, empty folder.

```text
/goal Build [GAME] in three.js. Feeling: [ONE SENTENCE]. I'm away, so make your own decisions.

1. Get a rough version playable from start to restart. Commit locally at each milestone and never push. Keep PROGRESS.md current with the next step.
2. Build a test player that uses real input and plays start, fail, retry and win. Add 6 fixed camera shots.
3. Bring one minute of play to final quality: controls, look, sound and feel. Then build the rest to match.
4. Run 3 critic rounds. Each uses a fresh subagent that built nothing and edits nothing. Round 1 judges the look, round 2 movement and feel, round 3 plays the game with real input. Each lists faults, worst first. Fix the major ones, replay, and keep a change only if it's better.

Use parallel agents only for separate parts. One owner handles light, camera and controls.

Done when the conversation shows: a full playthrough by the test player with no console errors, 60 fps measured during the busiest moment, all 3 critic reports with an answer to each major fault, and an honest list of what is still weak. Or stop after 40 turns.
```

## Overnight

One run without stopping. It finishes the whole game before a person has felt
the core idea, so say that when offering it.

```text
/goal Build the game in BRIEF.md. Read it first: it decides what the game is and what must be proven, and everything it leaves open is your decision. I'm away, so don't wait for answers.

1. Run git init if this isn't a repository. Commit locally at each milestone and never push. Keep PROGRESS.md current with the next step.
2. Try the brief's hardest part first, in the roughest form that shows whether it works. Then get the whole loop playable in plain shapes, from start to restart.
3. Build a test player that uses real input and plays start, fail, retry and win. Simulate a careless, an always-safe and a skilled player: if skill doesn't clearly win, change the game before making it pretty.
4. Bring the brief's first piece to final quality: controls, look, sound and feel. Make visuals look better than your first version. Then build the rest to match.
5. Run 3 critic rounds. Each uses a fresh subagent that built nothing and edits nothing. Round 1 judges the look against refs/, round 2 movement and feel, round 3 plays whole runs with real input and tries to break the game. Each lists faults, worst first. Fix the major ones, replay, and keep a change only if it's better.

Use parallel agents only for separate parts. One owner handles light, camera and controls.

Done when the conversation shows: every row of the brief's Proof table with its result from the final version, a full playthrough by the test player with no console errors, all 3 critic reports with an answer to each major fault, the command that starts the game, and an honest list of what is still weak or only a person can judge. Or stop after 60 turns.
```

## Part 1: the first piece

```text
/goal Build the first piece of the game in BRIEF.md to final quality, then stop so I can play it. Read BRIEF.md first: it decides what the game is, and everything it leaves open is your decision.

1. Run git init if this isn't a repository. Try the brief's hardest part first, in the roughest form that shows whether it works.
2. Get the whole loop playable in plain shapes, from start to restart. Commit locally at each milestone and never push. Keep PROGRESS.md current with the next step.
3. Build a test player that uses real input and plays start, fail, retry and win. Simulate a careless, an always-safe and a skilled player: if skill doesn't clearly win, change the game before making it pretty.
4. Bring the first piece to final quality: controls, look, sound and feel. Make visuals look better than your first version. Compare fixed camera shots with the images in refs/.
5. Have one fresh subagent that built nothing and edits nothing play that piece with real input and compare it with refs/. Fix the major faults it lists.

Leave the rest of the game in plain shapes.

Done when the conversation shows: a full loop by the test player with no console errors, the results of all three simulated players, 60 fps measured in the busiest moment on [WEAKEST MACHINE THAT MATTERS], the critic's report with an answer to each major fault, the command that starts the game, and an honest list of what is still weak. Or stop after 25 turns.
```

## Part 2: the rest

```text
/goal Finish the game in BRIEF.md. I played the first piece. My notes, which win over the brief: [NOTES]

1. Read BRIEF.md and PROGRESS.md, answer my notes first, then build the rest to match the first piece. Commit locally at each milestone and never push.
2. Use parallel agents only for separate parts, such as single enemies, levels or sounds. One owner handles light, camera and controls.
3. Run 3 critic rounds. Each uses a fresh subagent that built nothing and edits nothing. Round 1 judges the look against refs/, round 2 movement and feel, round 3 plays whole runs with real input and tries to break the game. Each lists faults, worst first. Fix the major ones, replay, and keep a change only if it's better.

Done when the conversation shows: every row of the brief's Proof table with its result from the final version, a full playthrough by the test player with no console errors, all 3 critic reports with an answer to each major fault, and an honest list of what is still weak or only a person can judge. Or stop after 40 turns.
```
