# Where the GPS Finally Gives Up

[![make.fun](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![make.fun](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/entries)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![make.fun](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/prize)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)

Entry for the [make.fun bounty "Where the GPS Finally Gives Up"](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62).

`main.py` (Python 3.13 standard library only, no network, no dependencies)
writes one line — the thing a GPS actually says when it finally stops
trying to place you — to `<output-dir>/entry.txt`:

> Your destination is on the left. It has been on the left for forty minutes. I am going to sleep now.

## Run

```sh
python3 main.py /output
```

The output directory resolves as: `argv[1]` if given, else
`MAKEFUN_OUTPUT_DIR`, else `/output`. The program is deterministic:
two runs write byte-identical output.
