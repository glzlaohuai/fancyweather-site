# FancyWeather website

Static site for [FancyWeather](https://fancyweather.hiimobapps.cn/), animated desktop weather for Mac: landing page, privacy policy and support in 8 languages (English at `/`, others at `/<lang>/`, each with `privacy/` and `support/`). Served by GitHub Pages from `main`; custom domain via `CNAME`.

Edit copy in `tools/i18n/<lang>.json` and the layout in `tools/build.py`, then run `python3 tools/build.py`. No analytics, cookies or third-party requests.
