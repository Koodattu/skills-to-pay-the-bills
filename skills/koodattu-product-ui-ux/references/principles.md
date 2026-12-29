# Principles as checks

For reviewing a screen or finding the cause of a problem. Each principle is
something to look for. Cite one only next to the evidence that it was broken;
a law's name alone is not a finding.

Contents: [Flow and effort](#flow-and-effort) · [Finding things](#finding-things) ·
[Layout and reading](#layout-and-reading) · [Feedback and trust](#feedback-and-trust) ·
[Look](#look) · [Often misused](#often-misused)

## Flow and effort

| Principle | Check |
|---|---|
| Interaction cost | Count taps, typing, scrolls, screens, waits, and wrong turns for the job. Reading and deciding cost too. |
| Tesler: complexity moves, it doesn't vanish | Which inputs could the app already know? Prefill them and keep them editable. |
| Frequency first | The daily action is reachable from the opening screen. A rare action never outranks a daily one. |
| Fitts | Targets about 44 px or more on touch (24 px is the WCAG 2.2 AA minimum, with exceptions), the main one within thumb reach, risky ones apart from frequent ones. |
| Hick | Many unfamiliar, equal choices at one moment slow people down. Group, order, or preselect the usual one. |
| Goal gradient, Zeigarnik | Unfinished work is visible, and resumable where it stopped. |
| Postel | Harmless input variations are accepted and converted. |

## Finding things

| Principle | Check |
|---|---|
| Cognitive walkthrough | At each step: would the user want this, see the control, link it to their goal, and understand the result? Fix the first "no". |
| Jakob: people expect what other apps do | Tabs, back, search, swipe, and forms work the usual way. |
| Recognition over recall | Nothing from an earlier screen has to be remembered. |
| Information scent | Each label predicts its destination. Opening the wrong place first is a scent problem. |
| Feedforward | Before the tap, the user can say what will change and where. |
| Match the real world | Words, order, and units are the subject's own: no IDs, internal states, or feature names. |
| Progressive disclosure | The common case shows in full; the rare one is one obvious step away. |

## Layout and reading

| Principle | Check |
|---|---|
| Visual hierarchy | Blur the screen. What still stands out is what the job needs. |
| Proximity, common region | Gaps inside a group are clearly smaller than gaps between groups. |
| Similarity | Things that look alike act alike. Three button styles in one row means the ranking is undecided. |
| Alignment | Numbers that get compared share a right edge and a unit. |
| Von Restorff | One item per screen stands out. With three accents, none does. |
| Serial position | First and last places hold what matters most. |
| Density fits the job | A tool scanned daily earns more rows. A choice made once earns more room. |

## Feedback and trust

| Principle | Check |
|---|---|
| Visibility of status | After each action, the changed thing itself is seen to change. |
| Doherty | A repeated action answers within about 0.4 s. |
| Error prevention, undo | Undo beats "Are you sure?" for anything reversible. |
| Habituation | Warnings are rare enough that people still read them. |
| Peak-end | The best moment and the last screen of a job get the most care. |
| Honest numbers | Estimated, stale, and missing values look different from measured ones. |

## Look

| Principle | Check |
|---|---|
| Typical but new (MAYA) | Familiarity and novelty both raise liking. Keep the structure familiar and make the subject matter new. |
| Low complexity | Busy screens are judged worse within a fraction of a second. An added element removes or replaces one. |
| Aesthetic-usability | A pretty screen hides usability faults from reviewers. Walk the flows before judging the look. |

## Often misused

- **Three-click rule:** the study that tested it found no such cutoff. Count
  total effort and wrong turns. A step repeated dozens of times is still worth
  removing.
- **Miller's 7±2:** about memory, not menu length.
- **Hick's law:** no reason to hide choices the user already knows. Six clear
  routes can beat two vague ones.
- **"Clean":** white space that pushes the daily action below the fold is a
  fault, not restraint.
- **60-30-10:** a rough proportion for color, not a measurement to hit.

Sources: Nielsen's 10 heuristics and response-time limits (NN/g); Center
Centre, "Testing the three-click rule"; lawsofux.com; WCAG 2.2 SC 2.5.8;
Hekkert et al. 2003; Tuch et al. 2012. Rewritten.
