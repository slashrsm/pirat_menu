# pirat_menu

Static menu (21 languages, with a guest selection list) in `site/index.html`, deployed to GitHub Pages by `.github/workflows/deploy.yml`
on every push to `main` or `master`.

Custom domain: `piratpiran.si`. Set it in Settings → Pages → Custom domain (with a GitHub Actions
deployment, a CNAME file in the repository is ignored). Enable "Enforce HTTPS" once DNS has propagated.

## Daily specials
Edit `site/specials.json` and push. Each item has a unique `n` (1000 or higher, never reused), `price`, `course` (1 = starters, 3 = mains), `tapas`, `names` per language, and `out`.
Set `"out": true` when a dish is sold out: it leaves the menu but still shows as sold out on orders already made.
