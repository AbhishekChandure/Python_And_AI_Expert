# Workflow: branch → PR → review → merge

The same flow a team uses, kept to about five minutes of the Review step.

## Names (copy them from the dashboard)

| Thing | Pattern | Example |
|---|---|---|
| Branch and folder | `<track>/<id>-<slug>` | `python/py02-revisit-python-fundamentals` |
| Commit messages | `<id>: <what changed>` | `py02: precedence and is-vs-== exercises` |
| PR title | `<id>: <session title>` | `py02: Revisit Python fundamentals` |

Tracks: `python`, `dsa`, `ai-ml`, `genai`, `revision`, `projects`.

## Every session

**1. Start (before Learn).**
```bash
./scripts/session.sh start python/py02-revisit-python-fundamentals
```
This switches to `main`, pulls, creates the branch and makes the folder.
Without the script: `git switch main && git pull && git switch -c python/py02-revisit-python-fundamentals`.

**2. Commit as you go.** At least once after Solve and once after Review:
```bash
git add -A
git commit -m "py02: solve - conversions and precedence"
```
Small commits with honest messages. "wip" is not a message.

**3. Finish (end of Review).**
```bash
./scripts/session.sh finish
```
This runs ruff and pytest if you have them installed, pushes the branch and prints the link to open the PR.
Without the script: `git push -u origin <branch>`, then open the link GitHub prints.

**4. Open the PR.** Title `py02: Revisit Python fundamentals`. Fill in the template, especially **What I learned**: the 10 pm sync copies it to the dashboard.

**5. Review your own PR. This is the part people skip.**
- Wait for the **CI** check to go green. If it's red, fix it on the same branch and push again.
- Open **Files changed** and read every line as if a stranger wrote it.
- Leave at least one review comment on your own code: a better name, an edge case, a question for later.
- Tick the checklist. Anything you can't tick, fix first.

**6. Merge.** **Squash and merge**, then **Delete branch**. One session = one commit on `main`.

**7. Clean up locally.**
```bash
./scripts/session.sh cleanup
```

**8. Dashboard.** Either paste the PR link into the session's Done box straight away, or let the 10 pm sync mark it. The sync also verifies sessions you ticked by hand.

## Rules
- Never commit straight to `main`. The only exception was the first commit that created this structure.
- One session = one branch = one PR. Revision days too.
- A PR without **What I learned** filled in doesn't count. The sync skips it and the dashboard tells you.
- Put tests in `test_*.py` files so CI runs them.
- If CI is red, the session isn't done.

## One-time GitHub settings (Settings → General → Pull Requests)
- Allow squash merging: **on**. Allow merge commits and rebase merging: **off**.
- Default squash commit message: **Pull request title and description**.
- Automatically delete head branches: **on**.

GitHub only enforces branch protection ("no pushes to main") on private repos with a paid plan. On the free plan, the rule above is yours to keep.
