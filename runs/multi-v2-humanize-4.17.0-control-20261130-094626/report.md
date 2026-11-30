# Bug report: multi-v2-humanize-4.17.0-control-20261130-094626

## Proven (0)


## Rejected (0)


## Unproven (1)

- **T-001** `src/humanize/time.py` `naturaltime`: naturaltime(float('inf')) raises OverflowError from round() in _date_and_delta (only ValueError/TypeError caught), while naturaltime(nan) and naturaldelta(inf) return the value as a string. (prover could not prove it)
