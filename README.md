# DevOps Journey

Starter repo for the Cloud & DevOps Beginner Guide. One folder per stage, one mini project per folder. By the end, this repo is your proof that you can take an app from your laptop to the cloud.

## How to use it

1. Click **Use this template** (or fork it) to get your own copy
2. Clone it inside Ubuntu / WSL2, not on the Windows side
3. Work through the stages in order. Each folder's README has the task and a "done when" checklist
4. Tick the checklist in the README as you finish, and commit your work in that folder
5. Log every real problem in `LEARNINGS.md`

The `quote-api/` folder is the app you use from Stage 4 onwards. Its Dockerfile, Compose file, Kubernetes files and pipeline grow stage by stage.

| Stage | Folder | Mini project |
| --- | --- | --- |
| 1 | `stage-1-linux` | Server health report script, run by cron |
| 2 | `stage-2-networking` | Trace the web, serve a page to your phone |
| 3 | `stage-3-git` | Club FAQ site with a partner, published on GitHub Pages |
| 4 | `stage-4-docker` | Containerize `quote-api/` and push it to GHCR |
| 5 | `stage-5-compose` | Visitor counter with a database, one command to start |
| 6 | `stage-6-kubernetes` | Self-healing quote API on kind |
| 7 | `stage-7-cicd` | Auto test and build pipeline with GitHub Actions |
| 8 | `stage-8-cloud` | Your app live on an AWS and an Azure VM |
| Final | `final-project` | Your portfolio, shipped end to end |

## Rules for using AI

- Try for 15 minutes before asking AI
- Ask "why" and "what does this do", not "write this for me"
- Type commands and config files yourself; do not paste
- Never keep a line you cannot explain
- Each stage ends with "Explain it" questions. If you cannot answer them without notes, the stage is not done
