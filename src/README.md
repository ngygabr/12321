# 12321 – how index.html is built

`index.html` (the deployed page) is generated; do not edit it by hand.

1. **`en.html`** (here `build/en.html.txt`) is the game in English: one self-contained page with all the code. All changes are made here.
2. **`build_hu.py`** turns `en.html` into the Hungarian page: every on-screen text is replaced by small, checked text patches (a patch that no longer matches stops the build, so changed English texts are noticed). Downloads for chatbots (bot guide, tool kit, analysis rulebook) and exported game, tool and simulation logs stay in English.
3. **`assemble.py en.html index.html hu=hu.html`** writes `index.html`: the English page as one string, plus for each other language a compact list of edits. A small loader at the top reads the language chosen in Settings (`localStorage['12321.lang']`, default English), applies its edits and writes the page. A new language = one more patch script and one more `xx=xx.html` argument (and an entry in `LANGS` in the page).

```
python3 build_hu.py en.html hu.html
python3 assemble.py en.html index.html hu=hu.html
```
