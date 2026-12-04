# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/jinjiangguo4-cpu/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/jinjiangguo4-cpu/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A one-image summary of Friday 4 December 2026's world news, drawn as a broadsheet front page called "THE WORLD TODAY". The poster names the date twice in large type and covers five stories from five regions: the Kyiv mall strike, Kim Jong Un's return from China, the Senate grilling of Nvidia's Jensen Huang, India's women's-quota bills, and the UN warning of the strongest El Niño on record — plus a ticker of three items still due that day (the U.S. jobs report, the RBI rate decision, and an uncorroborated claim about a tanker in the Strait of Hormuz, labelled as a claim). `main.py` (Python 3.13, standard library only) copies the pre-rendered `entry.png` (1024×1024, drawn by `make_poster.py` with Pillow) into the output directory; running it twice produces identical bytes.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
