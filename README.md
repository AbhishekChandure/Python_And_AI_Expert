# Python and AI Expert

My one-year path to Python expert, with DSA, ML and GenAI alongside. Phase 1 runs 11 Dec 2026 to 31 Jan 2027: two 90-minute sessions a day, every one ending in a merged pull request.

- **9:00 to 10:30, Python:** [Real Python learning paths](https://realpython.com/learning-paths/), Core Basics → Intermediate → Advanced → FastAPI and DevOps → capstone
- **4:30 to 6:00, DSA and AI:** patterns, then machine learning, then GenAI (attention, retrieval, agents, evals)
- **Weekends:** revision and projects

## Layout

| Folder | What goes in it |
|---|---|
| `python/` | One folder per Python session, e.g. `python/py02-revisit-python-fundamentals/` |
| `dsa/` | One folder per DSA session, problems named by Problem Set number |
| `ai-ml/` | Machine learning sessions (s35–s39) |
| `genai/` | GenAI and LLM sessions (s40–s49) |
| `revision/` | Weekend revision: redo-from-blank-file exercises |
| `projects/` | Multi-session builds: expense tracker, async downloader, the API, the capstone |

The folder name always matches the branch name, and both start with the session ID from the dashboard.

## How I work

Every session is a branch, a PR, a review and a squash merge. See [WORKFLOW.md](WORKFLOW.md).

```bash
./scripts/session.sh start python/py02-revisit-python-fundamentals   # branch + folder
# Learn, Solve, Review ... commit as you go
./scripts/session.sh finish                                           # checks, push, PR link
# Create the PR, self-review, squash and merge on GitHub
./scripts/session.sh cleanup                                          # back to an updated main
```
