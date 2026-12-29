# Goal messages

Replace everything in `[BRACKETS]` except `[NOTES]`, which the user fills in. The second model that checks a goal sees
only the conversation, so each finish line names what must be shown there.
For a product without a UI, replace the look round with one that uses it from
its documentation alone, and drop the screen sizes.

## Quick

No brief needed. Use it as it is, in a new, empty folder.

```text
/goal Build [PRODUCT] for [WHO]. The main thing they must be able to do: [ONE SENTENCE]. I'm away, so make your own decisions.

1. Get a rough version working from start to finish on that main path. Commit locally at each milestone and never push. Keep PROGRESS.md current with the next step.
2. Build a check that uses the product as a person would, including empty, wrong and slow cases.
3. Bring the main path to final quality: behavior, look, words and speed. Then build the rest to match.
4. Run 3 critic rounds. Each uses a fresh subagent that built nothing and edits nothing. Round 1 judges the look and words on phone and desktop, round 2 uses it as a first-time user, round 3 tries to break it and reads the code for security faults. Each lists faults, worst first. Fix the major ones, check again, and keep a change only if it's better.

Use parallel agents only for separate parts. One owner handles the data model, shared layout and sign-in.

Done when the conversation shows: the main path completed in the running product with no console or server errors, the tests, type check and build passing on the final version, all 3 critic reports with an answer to each major fault, and an honest list of what is still weak. Or stop after 40 turns.
```

## Overnight

One run without stopping. It finishes the whole product before a person has
tried the main path, so say that when offering it.

```text
/goal Build the product in BRIEF.md. Read it first: it decides what the product is and what must be proven, and everything it leaves open is your decision. I'm away, so don't wait for answers. Don't deploy, create accounts, contact anyone or spend money; list what needs me at the end.

1. Run git init if this isn't a repository. Commit locally at each milestone and never push. Keep PROGRESS.md current with the next step.
2. Try the brief's hardest part first, in the roughest form that shows whether it works with real data. Then get the first slice working from start to finish.
3. Build a check that uses the product as a person would, including empty, wrong and slow cases. Compare results with answers written down before the build.
4. Bring the slice to final quality: behavior, look, words and speed. Make visuals look better than your first version. Then build the rest to match.
5. Run 3 critic rounds. Each uses a fresh subagent that built nothing and edits nothing. Round 1 judges the look and words on phone and desktop against refs/, round 2 uses every path as a first-time user, round 3 tries to break it and reads the code for security faults. Each lists faults, worst first. Fix the major ones, check again, and keep a change only if it's better.

Use parallel agents only for separate parts. One owner handles the data model, shared layout and sign-in.

Done when the conversation shows: every row of the brief's Proof table with its result from the final version, the tests, type check and build passing, all 3 critic reports with an answer to each major fault, the command that starts it, and an honest list of what is still weak or only a person can judge. Or stop after 60 turns.
```

## Part 1: the first slice

```text
/goal Build the first slice of the product in BRIEF.md to final quality, then stop so I can try it. Read BRIEF.md first: it decides what the product is, and everything it leaves open is your decision.

1. Run git init if this isn't a repository. Try the brief's hardest part first, in the roughest form that shows whether it works with real data.
2. Get the slice working from start to finish. Commit locally at each milestone and never push. Keep PROGRESS.md current with the next step.
3. Build a check that uses the slice as a person would, including empty, wrong and slow cases. Compare results with answers written down before the build.
4. Bring it to final quality: behavior, look, words and speed. Make visuals look better than your first version. Compare phone and desktop screens with the images in refs/.
5. Have one fresh subagent that built nothing and edits nothing use the slice as a first-time user and compare it with refs/. Fix the major faults it lists.

Leave everything outside the slice unbuilt. Don't deploy, create accounts, contact anyone or spend money.

Done when the conversation shows: the slice completed in the running product with no console or server errors, the tests, type check and build passing, the critic's report with an answer to each major fault, the command that starts it, and an honest list of what is still weak. Or stop after 25 turns.
```

## Part 2: the rest

```text
/goal Finish the product in BRIEF.md. I tried the first slice. My notes, which win over the brief: [NOTES]

1. Read BRIEF.md and PROGRESS.md, answer my notes first, then build the rest to match the first slice. Commit locally at each milestone and never push.
2. Use parallel agents only for separate parts. One owner handles the data model, shared layout and sign-in.
3. Run 3 critic rounds. Each uses a fresh subagent that built nothing and edits nothing. Round 1 judges the look and words on phone and desktop against refs/, round 2 uses every path as a first-time user, round 3 tries to break it and reads the code for security faults. Each lists faults, worst first. Fix the major ones, check again, and keep a change only if it's better.

Don't deploy, create accounts, contact anyone or spend money; list what needs me at the end.

Done when the conversation shows: every row of the brief's Proof table with its result from the final version, the tests, type check and build passing, all 3 critic reports with an answer to each major fault, and an honest list of what is still weak or only a person can judge. Or stop after 40 turns.
```
