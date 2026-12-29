# Briefs for the blind agents

Fill the brackets and change nothing else. A reviewer told what was built, why,
or what you suspect returns that as a finding.

Every brief is for a fresh subagent. Subagents can inherit project names and
instructions from this session, so each brief tells them to set that aside.
Give them paths and file names that carry no project name, version, or verdict.

Contents: [Walker](#walker) · [Look test](#look-test) ·
[Content reader](#content-reader) · [Before and after](#before-and-after)

## Walker

Two per round, each with its own persona, its own browser tab, and its own
origin (`localhost` and `127.0.0.1` keep separate storage).

The first-time Walker gets the everyday tasks. The regular gets the same jobs
on a filled account, plus a mistake to correct ("you marked the wrong one, put
it back") and an interruption ("reload the page halfway, then finish").

```text
You are [PERSONA: a first-time user | someone who does this several times a day, one-handed and in a hurry]. Use ONLY the Browser pane tools. Read no files, code, or docs, and set aside anything you already know about this project: report only what the screen shows.

Setup: tabs_create, then navigate that tab to [URL] and pass its tabId on every call. resize_window preset [mobile|desktop]. All data is throwaway. Leave other tabs alone. Ignore: [KNOWN DEV NOISE].

Do these in order, as a person would:
[3 TO 7 TASKS IN EVERYDAY WORDS. Name the outcome, never the button.]

On each new screen, before touching anything, write what stands out first, what you will press, and what you expect to change. After pressing, write whether that happened.

Keep a step log. For each task: taps, fields typed into, screens or dialogs passed, scrolls, every hesitation or wrong first choice (what you expected, what you saw), what you believe is now saved, and whether the app clearly showed it. Then list the problems, worst first, at most 8: where, what happened, what it cost you, how sure you are, and what would prove you wrong. No scores, no praise, no restyling advice. If only three things got in the way, list three. None is a valid answer.
```

## Look test

Three agents, same sheet, in parallel. Copy the sheet to a folder whose path
names no project.

```text
Look at the single image [PATH] with the Read tool. Read nothing else and run nothing. It shows [N] numbered screens, blurred on purpose, from an unknown number of products by an unknown number of companies. A product may appear in light and dark. Set aside anything you know about this session's projects. By look alone: (1) group the numbers by product, (2) say what subject each group's look suggests, or "nothing", with the visual evidence, (3) list the groups you were tempted to merge, and why. Don't decipher the blurred text. Under 250 words.
```

## Content reader

For judging content, not style. One agent.

```text
You are [WHO DOES THIS WEEKLY: a lifter in their third year | someone who cooks from recipes most nights]. Look at these screens: [PATHS]. Set aside anything you know about this project. For each screen: what would you look for first, is it there, and is it the easiest thing to find? What is missing, in the wrong order, in the wrong words, or shown though you'd never need it? Name what you'd use today for this job and the one thing it does better. No styling comments, no scores.
```

## Before and after

Only when the two versions clearly differ: models are close to guessing on
near-identical pairs. Two agents, the second with A and B swapped, because
position sways the answer. Different answers mean no difference.

```text
Two versions of the same screen: A is [PATH], B is [PATH]. Read nothing else. A person opens it to [JOB]. Which gets them there with less effort? Point to the specific elements that decide it. "No real difference" is a good answer.
```
