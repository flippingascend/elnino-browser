# Deploy to GitHub Pages

Goal: type a URL on the PS5 browser and land on the payload page.

## Option 1 — I push it for you (fastest)
1. In a terminal: `gh auth login` (pick GitHub.com → HTTPS → login in browser).
2. Tell me, and I'll create the repo + enable Pages. You'll get a URL like:
   `https://<your-user>.github.io/ps5-payloads/`

## Option 2 — do it yourself
From inside this folder:
```powershell
gh auth login
gh repo create ps5-payloads --public --source . --remote origin --push
gh api -X POST repos/<your-user>/ps5-payloads/pages -f source[branch]=main -f source[path]=/
```
Or on the website: create a repo, upload these files, then
**Settings → Pages → Source: Deploy from branch → main → /(root) → Save**.

Your page appears at `https://<your-user>.github.io/ps5-payloads/` within ~1 min.

> Tip: name the repo exactly `<your-user>.github.io` and it serves at the root
> `https://<your-user>.github.io/` — shorter to type on a controller.

## Heads-up: HTTPS vs the console loader
GitHub Pages is served over **HTTPS**. That's fine for the UI and for hosting
`.elf` files the page fetches from the same GitHub origin.

But a browser on an HTTPS page is **blocked from talking to an HTTP address**
(mixed content). So if your payloads launch by the page contacting a loader
running on the PS5 over `http://<ps5-ip>:<port>`, that call is blocked from a
GitHub-hosted page. Two clean ways round it:
  - Keep using `serve.py` on your PC (plain HTTP) for the launcher, and use
    GitHub only as a public mirror/bookmark; **or**
  - Launch via an in-browser loader your jailbreak leaves resident, fetching the
    `.elf` from the same GitHub HTTPS origin (no HTTP call needed).

Tell me which launch method your Elnino setup uses and I'll wire the page to it.

## .elf files on GitHub
GitHub serves `.elf` as a binary download — good. Don't commit anything you
can't legally redistribute; keep this repo to your own tools if unsure.
