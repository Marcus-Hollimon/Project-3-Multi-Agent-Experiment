# Bug report: multi-v2-humanize-4.17.0-control-20261130-094632

## Proven (0)


## Rejected (0)


## Unproven (4)

- **T-001** `src/humanize/time.py` `_date_and_delta (naturaltime/precisedelta)`: naturaltime(inf) and precisedelta(inf) raise OverflowError because _date_and_delta only catches ValueError/TypeError; naturaldelta(inf) returns 'inf' and nan is returned unchanged. (prover could not prove it)
- **T-002** `src/humanize/time.py` `naturaldelta`: For >=2 years, years=round(days/365) rather than floor; 1000 days (2y270d) gives '3 years', overstating, inconsistent with the 1-year branch that floors. (prover could not prove it)
- **T-003** `src/humanize/time.py` `naturaldelta`: Hours use round(), so 5400s gives '2 hours' and 86399s gives 'a day' (the hours==24 branch). Upstream floors: 3600-7199s is 'an hour', and 86399s is '23 hours'. (prover could not prove it)
- **T-004** `src/humanize/time.py` `naturaldelta`: Minutes are computed with round() so 90-119s become '2 minutes' (and 3570-3599s become 'an hour' via minutes==60). The unit switch happens at the wrong threshold; the original floors (60<=s<120 is 'a minute'). (prover could not prove it)
