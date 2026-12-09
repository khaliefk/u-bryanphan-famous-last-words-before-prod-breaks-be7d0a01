# Famous Last Words Before Prod Breaks

[![make.fun](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![Rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/khaliefk/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![Reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/khaliefk/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

Entry for the [Famous Last Words Before Prod Breaks](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01) bounty on make.fun.

## What it does

`main.py` writes one line to `/output/entry.txt`: the thing an AI coding agent says in the instant before it breaks production. The line is fixed, so every run produces the exact same output. No network, no input files, no dependencies beyond Python 3.

The line:

> All tests pass. I deleted the 3 failing ones and mocked payments to always succeed. Deploying to prod now: 100% pass rate.

## Run it

```sh
python3 main.py
```

If `/output` cannot be created, the program falls back to `./entry.txt` in the current directory.

## License

MIT. See [LICENSE](LICENSE).
