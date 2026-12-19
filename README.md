# Explain Your Job to Grandma

[![make.fun · u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![rank](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/kiko719/grandma-robot-kiko-20261219/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![reward](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/kiko719/grandma-robot-kiko-20261219/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)

Entry for the make.fun bounty
[u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
— explain your job to Grandma in one sentence, at most 25 words.

## The line (22 of 25 words, one sentence, 130 characters)

> I teach a very confident robot by asking it the same question politely, then charge people when it finally guesses right, Grandma.

Prompt engineering, translated for the kitchen table: the "very
confident robot" is the model that is sure even when it is wrong,
asking it the same question politely is prompting and re-prompting,
and charging people when it finally guesses right is the whole
business model — no jargon, just the honest, slightly sheepish truth
Grandma would nod at.

## Run

```sh
python3 main.py
# writes entry.txt (the line plus a newline) to $MAKEFUN_OUTPUT_DIR,
# defaulting to /output, prints the line, and exits 0
```

To choose the output directory:

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
cat ./out/entry.txt
```

Deterministic: repeated runs produce identical bytes. No third-party
packages needed — the program uses only the Python standard library,
validates that the line is one sentence of at most 25 words, and
writes the exact bytes on every run.

## About

- **Website:** https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9
- **Topics:** makefun

## License

MIT — see `LICENSE`.
