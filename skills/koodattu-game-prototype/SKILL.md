---
name: koodattu-game-prototype
description: Pitch game ideas or build a throwaway greybox prototype that answers one question, then decide keep, kill, or retune.
argument-hint: "[idea or mechanic; empty pitches ideas from the conversation]"
disable-model-invocation: true
metadata:
  version: "1.0.0"
---

Finds out whether an idea is fun before it gets built properly. The output
is a decision written down, not a product. Building the real version is
`koodattu-game-development`.

## 1. Pitch (when there's no idea yet)

Give two or three one-line concepts, each verb first or a genre plus a
twist (illustrations: "keep a diner running while the floor tilts", "a
deckbuilder where cards age and change"), with the core loop in two to
four steps and the hook that makes it this game. Say which you'd prototype
and why. Stop until the user picks one.

## 2. Write the brief

Write `prototypes/<idea>/BRIEF.md` and confirm it with the user:

- **Question:** the one thing this prototype answers, usually "is this
  verb fun?". Two questions are two prototypes.
- **Core verb** and the smallest loop around it: start, do the verb,
  succeed or fail, restart.
- **Keep if** and **kill if:** the signals that decide it, written before
  anyone is attached to the code ("players replay without being asked";
  "the verb feels the same after a minute").
- **Timebox.**

Done when: the user has agreed to the question and both signals.

## 3. Build only what answers it

- Build inside `prototypes/<idea>/` or a throwaway branch; the main game
  never imports it.
- Throwaway code: one file is fine, values hard-coded, no architecture.
- Greybox everything but the verb: shapes, the default font, no menus,
  saves, or settings. The verb itself gets enough feel (response, a hit
  flash, one sound) that judging it is fair.
- Tuning values as named constants at the top, so a retune is a one-line
  change.
- A debug overlay shows the values being judged (speed, jump height,
  timing window, time to first success).

Done when: the loop runs from start to restart.

## 4. Check it yourself

Launch it from the command line or a local server with no console errors,
drive the loop once with real or scripted input, confirm the overlay
values change, and confirm nothing outside `prototypes/<idea>/` changed.

## 5. Playtest and decide

Ask the user to play without explanation, or to watch someone new play,
and report: did they do the verb without being told, how long it took,
did they replay, what felt off. Agent self-play can't judge fun.

Append the result to `BRIEF.md`:

- **Keep:** what to build properly. Rebuild it in the real project; don't
  copy prototype code over.
- **Kill:** one line on what was learned.
- **Retune:** which constant changes, then play again.

Sources: gamedev-skills `prototype-fast` (Apache 2.0);
Donchitos/Claude-Code-Game-Studios `brainstorm`, `prototype` (MIT).
Rewritten.
