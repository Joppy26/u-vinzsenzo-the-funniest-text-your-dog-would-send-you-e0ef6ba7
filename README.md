[![make.fun](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![rank](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/Joppy26/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/rank.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![reward](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/Joppy26/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/reward.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)

# The Funniest Text Your Dog Would Send You

Entry for the make.fun bounty:
https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7

> u left a whole rotisserie chicken on the counter and said 'be good.' i lasted 9 seconds. new record. i am only a man (dog). the bones are in ur shoe. sorry

## Approach

A small deterministic Python program writes exactly that one line (155
characters, 156 including the trailing newline) to `entry.txt`. The joke
is a confession text in a believable lowercase dog voice: an impossible
instruction, a nine-second surrender the dog is faintly proud of, a small
identity crisis, and a bones-in-the-shoe aftermath. Several candidate
lines were drafted, the strongest was picked, and it was revised to
sharpen the timing, add the final twist, and finally to add the
"new record" beat using the spare characters under the limit. No
randomness, no network, standard library only.

## Run

```sh
python3 main.py
```

This writes `/output/entry.txt`. To write elsewhere, set
`MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT. See [LICENSE](LICENSE).
