# Legal Reviews the Underside

![make.fun bounty](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)
![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/iqbalrebel27/cat-ooo-legal-1219/rank.svg)
![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/iqbalrebel27/cat-ooo-legal-1219/reward.svg)

Entry for the make.fun bounty
[Cat's Out-of-Office](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5):
a one-line out-of-office auto-reply written by the cat left in charge.

> Auto-reply: my human is on vacation. I sat on the copier at 11:12 and approved 47 copies of my underside; Legal is reviewing them in order.

## Run

```sh
python3 main.py
```

Stdlib only, deterministic. Writes the single line (140 bytes including the
trailing newline, inside the 1-200 byte gate) to `entry.txt`, resolving the
output directory as `MAKEFUN_OUTPUT_DIR` -> `/output` -> `./output` ->
`~/output`, mirroring best-effort, and asserting the gate before writing.
