# CI/CD Learning Guide

This guide comes with a small practice project in this folder. Read a section, then do its exercise.

---

## Part 1: What is CI/CD?

Without CI/CD, a developer writes code, tests it by hand (or skips testing), copies files to a server by hand, and hopes nothing breaks. That process is slow, easy to get wrong, and gives different results each time.

**CI/CD automates all of it.** Every time you push code, a robot:

1. **Continuous Integration (CI)** gets your code, checks its style, runs the tests, and builds it.
   If anything fails, you hear about it within minutes, while you still remember what you changed.
2. **Continuous Delivery (CD)** gets every passing build ready to release. A human clicks the button to go live.
3. **Continuous Deployment (also CD)** goes one step further: every passing build goes to production automatically, and nobody clicks anything.

```
 git push ──► Lint ──► Test ──► Build ──► Deploy to Staging ──► (approval?) ──► Deploy to Production
             └───────── CI ─────────┘    └──────────────────── CD ─────────────────────────┘
```

---

## Part 2: Core concepts and vocabulary

| Concept | Meaning | Where it is in this project |
|---|---|---|
| **Pipeline / Workflow** | The full automated process, defined in a file | `.github/workflows/ci-cd.yml` |
| **Trigger** | The event that starts the pipeline (push, PR, schedule, manual) | `on:` section |
| **Job** | A group of steps that runs on one machine | `lint`, `test`, `build`, `deploy` |
| **Step** | One command or action inside a job | each `- run:` / `- uses:` |
| **Runner / Agent** | The machine that runs a job (a fresh VM each time) | `runs-on: ubuntu-latest` |
| **Stage / Dependency** | The order jobs run in | `needs: [lint, test]` |
| **Artifact** | The output of the build that later jobs use or deploy | `site/` folder uploaded in `build` |
| **Quality gate** | A check that must pass before the pipeline continues | ruff + pytest |
| **Matrix build** | The same job run with several configurations | Python 3.11 / 3.12 / 3.13 |
| **Caching** | Reusing downloaded dependencies to speed up runs | `cache: pip` |
| **Environment** | A deploy target such as dev, staging, or prod, each with its own rules | `environment: github-pages` |
| **Secrets** | Passwords and API keys stored safely, never written in code | `${{ secrets.MY_KEY }}` (Part 5) |
| **Rollback** | Going back to the last version that worked when a deploy breaks | re-run an old successful workflow |

### Other ideas to learn early
- **Version control (Git).** CI/CD is built on top of it, so learn branches, commits, pull requests, and merges first.
- **Branching strategy.** Common choices are trunk-based development and GitHub Flow (feature branch → PR → main).
- **Automated testing.** This includes unit, integration, and end-to-end tests. CI is only as good as your tests.
- **Fail fast.** Put the quick checks (lint) first and the slow ones later.
- **Build once, deploy many.** Build one artifact and promote that same artifact through dev → staging → prod.
- **Infrastructure as Code (IaC).** Servers are defined in files too (Terraform, Docker, Kubernetes YAML).
- **Deployment strategies.** Rolling, blue/green, and canary releases, plus feature flags.
- **Monitoring.** After a deploy, watch logs and metrics so you know it really worked.

---

## Part 3: Learning roadmap

| Week | Topic | Goal |
|---|---|---|
| 1 | **Git + GitHub** basics | branch, commit, push, open and merge a PR without help |
| 2 | **GitHub Actions** (this project) | understand every line of `ci-cd.yml` |
| 3 | **Testing** with pytest/Jest | write tests, see CI catch a bug |
| 4 | **Docker** | containerize an app; build and push an image from CI |
| 5 | **Deploy to the cloud** | deploy a container to Render, Railway, Azure, or AWS from your pipeline, using secrets |
| 6 | **Environments and approvals** | staging → manual approval → production |
| 7+ | **Advanced** | Kubernetes, Terraform, GitOps (Argo CD), security scanning (SAST, Dependabot) |

**Tools you'll hear about:** GitHub Actions (start here, it's free), GitLab CI, Jenkins (older but common in companies), Azure DevOps, CircleCI, Argo CD.
The concepts carry over between tools; mostly the YAML syntax changes.

---

## Part 4: Hands-on with this project

### Project layout
```
app/calculator.py          ← the "product"
app/build_site.py          ← build step (makes a small website)
tests/test_calculator.py   ← automated tests
requirements.txt           ← dependencies (pytest, ruff)
.github/workflows/ci-cd.yml← THE PIPELINE
```

### Exercise 1: Run the pipeline by hand on your PC
Everything CI does, you can do yourself first:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
ruff check .            # lint
pytest -v               # test
python -m app.build_site  # build → opens site/index.html
```
CI is these same commands running on a server automatically.

### Exercise 2: Put it on GitHub and watch CI run
1. Create a **public** empty repo on github.com named `cicd-learning` (no README).
2. In this folder:
   ```powershell
   git init
   git add .
   git commit -m "My first CI/CD pipeline"
   git branch -M main
   git remote add origin https://github.com/<your-username>/cicd-learning.git
   git push -u origin main
   ```
3. On GitHub, go to **Settings → Pages → Source: GitHub Actions**, then open the **Actions** tab.
   You'll see lint → test (x3) → build → deploy. When it's green, click the deploy URL. Your site is live.

### Exercise 3: Break the build on purpose
1. `git checkout -b broken-feature`
2. In `app/calculator.py`, change `return a + b` to `return a - b`.
3. Commit, push, and open a Pull Request.
4. CI goes red ❌ and the PR shows the failed test. Read the log and find which test failed and why.
5. Fix it and push again. CI goes green ✅. Merge, and CD deploys automatically.

This loop is what CI/CD is for.

### Exercise 4: Protect main
Go to **Settings → Branches → Add rule** for `main`, and turn on "Require status checks to pass" (select `test` and `lint`).
Now nobody can merge broken code. This is how real teams work.

### Exercise 5: Add your own feature
Add a `power(a, b)` function, write a test for it, and add it to the website table. Push through a PR and watch it deploy.

### Exercise 6: Make the pipeline better
- Add a `pytest --cov` coverage report (`pip install pytest-cov`).
- Add a `schedule:` trigger (`cron: "0 6 * * 1"`) so it runs every Monday.
- Add a manual approval: create an environment called `production` with "required reviewers" and use it in the deploy job.

---

## Part 5: Secrets (important!)
Never put passwords or API keys in code or YAML. Instead:
1. Go to GitHub repo → **Settings → Secrets and variables → Actions → New repository secret**.
2. Use it in a workflow like this: `env: API_KEY: ${{ secrets.API_KEY }}`.
GitHub hides secret values in the logs automatically.

---

## Part 6: Free resources
- GitHub Actions docs: https://docs.github.com/actions (start with "Quickstart")
- GitHub Skills (free interactive courses): https://skills.github.com, which includes "Hello GitHub Actions" and "Continuous Integration"
- Docker "Getting Started": https://docs.docker.com/get-started/
- Book: *Continuous Delivery* by Jez Humble & David Farley (the classic)
- YouTube: search "TechWorld with Nana GitHub Actions" and "Jenkins tutorial"

## Interview-style questions to test yourself
1. What's the difference between Continuous Delivery and Continuous Deployment?
2. Why should the deploy job run only on `main` and not on pull requests?
3. What is an artifact, and why "build once, deploy many"?
4. How do you store a database password for your pipeline?
5. A deploy broke production. What are your options? (rollback, roll forward, feature flag)
6. What's the difference between blue/green and canary deployment?
