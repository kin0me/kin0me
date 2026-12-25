# How this profile is drawn

Python standard library only. Each scene exists in a wide and a small version, follows the light or dark theme, and stops moving when the reader asks for reduced motion.

```bash
python3 src/build.py                  # draw every image
python3 -m unittest discover src      # tests
python3 src/contributions.py          # refresh the contribution calendar
```

| To change | Edit |
|---|---|
| Quotes | `data/quotes.json` |
| Languages and levels | `data/languages.json` (`stage` goes from 1, a sprout, to 4) |
| Skills | `LAYERS` in `stack.py` |
| Honeypot ports and answers | `PORTS` in `honeypot.py` |
| Colours | `NIGHT` and `DAY` in `kit.py` |

The [garden workflow](../.github/workflows/garden.yml) redraws everything each morning and whenever a visitor knocks on the honeypot. Issue titles must match a fixed list and issue bodies are never read.

## Credits

Letters are outlines taken from [Dela Gothic One](https://github.com/syakuzen/DelaGothic), [M PLUS](https://github.com/coz-m/MPLUS_FONTS) and [Yuji Syuku](https://github.com/Kinutafontfactory/Yuji), all under the SIL Open Font License. The Kubernetes, n8n and Claude marks come from [Simple Icons](https://simpleicons.org).
