# pirat_menu

Static menu (21 languages, with a guest selection list) in `site/index.html`, deployed to GitHub Pages by `.github/workflows/deploy.yml`
on every push to `main` or `master`.

Custom domain: `piratpiran.si`. Set it in Settings → Pages → Custom domain (with a GitHub Actions
deployment, a CNAME file in the repository is ignored). Enable "Enforce HTTPS" once DNS has propagated.

## Daily specials
Edit `site/specials.json` and push. Each item has a unique `n` (1000–1999, never reused), `price`, `course` (1 = starters, 3 = mains), `tapas`, `names` per language, and `out`.
Set `"out": true` when a dish is sold out: it leaves the menu but still shows as sold out on orders already made.

## Drinks
The Drinks tab is part of `site/index.html`. Drink lines use ids from 2000 up and form their own group on the order sheet.

## Tapas packages
The order list and sheet apply 3 tapas = 33 € and 5 = 55 € automatically (cheapest split). If these prices change, update the script (`deal()` in site/index.html) together with the menu note.

## Desserts and tapas tasting pages
Separate pages, not linked from the menu: /desserts and /tapas. Sources in extra-pages/. Desserts: edit list.txt, then `cd extra-pages && python3 build.py ..`. Tasting: `python3 tapas_build.py ..`.
