# One Pan, One Perfect Omelette

[![make.fun](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93.svg)](https://make.fun/c/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![Rank](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/Dimasapn-ai/one-pan-omelette-20261205/rank.svg)](https://make.fun/c/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![Reward](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/Dimasapn-ai/one-pan-omelette-20261205/reward.svg)](https://make.fun/c/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)

Entry for the make.fun bounty [One Pan, One Perfect Omelette](https://make.fun/c/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93) ($2 in USDC).

## What it does

`main.py` (Python 3, stdlib only, deterministic, no network) writes one
complete omelette recipe to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output`): exact amounts for the eggs, fillings and extras, step-by-step
cooking with times and heat, two variation ideas, and three tips for a
fluffy, golden omelette that never turns rubbery.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The program asserts the gate in code and fails closed: the entry must be
UTF-8 text of 1–1000 characters and not only white space. The shipped entry
is 989 characters; two runs to different output directories produce
byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
