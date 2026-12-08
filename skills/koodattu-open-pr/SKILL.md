---
name: koodattu-open-pr
description: Commit the current change on a branch, push it, and open a pull request with a written description.
argument-hint: "[base branch] [draft]"
disable-model-invocation: true
metadata:
  version: "1.0.0"
---

Invoking this skill authorizes the commit, the push, and the pull request
for the current change. It doesn't authorize merging, force-pushing, or
rewriting history.

## 1. Check the tree

- `git status` and `git diff`: identify which changes belong to this work.
  If unrelated changes are mixed in, stage only this work's files and say
  what you left out; if you can't tell, ask.
- On the default branch, create a branch first, named in the repo's
  style (from `git branch -a`), else `<type>/<short-slug>`.
- Scan the staged diff for secrets, `.env` files, credentials, large
  binaries, and debug leftovers. Stop and report any you find.

Done when: the staged set is exactly this change and contains no secrets.

## 2. Verify

Run the repo's tests, lint, and type check, unless they already ran after
the last edit in this session. If anything fails, stop and report the
failure; don't open a PR on a red build unless the user said to.

## 3. Commit and push

- Match the repo's commit message style (`git log --oneline -15`): a
  subject that says what changed, a body that says why when it isn't
  obvious. Add any attribution lines the harness requires.
- Push with upstream tracking (`git push -u origin <branch>`). Never
  force-push.

## 4. Open the pull request

Use the repo's PR template if it has one (`.github/pull_request_template.md`);
otherwise:

```markdown
## Summary
What changed and why, in two or three sentences. Add a small call tree,
file tree, or diff sketch only when it explains faster than prose.

## Evidence
Before and after: screenshots for visible changes; the test, command, or
output that failed before and passes now.

## Risk
Reversible or one-way (data migrations, deletions, public API changes are
one-way). What else it could affect: consumers, layout, mobile, performance.

Closes #<issue>
```

Title in the repo's style. Create it with `gh pr create --base <base>`
(`--draft` when asked), passing the body through a file or heredoc so
quoting can't break it.

Done when: `gh pr view` shows the PR with the right base and body.

## 5. Report

The PR URL, the branch, what was committed, what was left out of the
commit, and the checks that ran. If CI has started, give its status once;
don't wait on it.

Sources: mattpocock/skills `pr` (MIT, after humanlayer `show-me`);
obra/superpowers `finishing-a-development-branch` (MIT);
addyosmani/agent-skills `git-workflow-and-versioning` (MIT). Rewritten.
