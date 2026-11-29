# Merge and sanity check

| check               | status   | detail                                                                           |
|:--------------------|:---------|:---------------------------------------------------------------------------------|
| 1 schema            | PASS     | 0 bad JSON lines, 0 rows missing required fields                                 |
| 2 duplicates        | PASS     | 0 duplicate rows, 0 keys with conflicting choices (exact duplicates are dropped) |
| 3 parse failures    | PASS     | worst model x method parse-failure rate 0.00% (limit 2%)                         |
| 4 coverage          | WARN     | 7580 of 9096 expected owner calls missing (see missing_calls.csv)                |
| 5 overlap agreement | WARN     | no overlap pairs run by 2+ runners yet                                           |
| 6 shard accuracy    | PASS     | all shards inside each other's 95% CI                                            |

## Parse-failure rate

| model            | method    |   parse_fail_rate |
|:-----------------|:----------|------------------:|
| claude-fable-5-2 | few_shot  |                 0 |
| claude-fable-5-2 | zero_shot |                 0 |

## Shard accuracy (combined signal)

| model            | method    | shard   |   n |   accuracy |   ci_lo |   ci_hi |
|:-----------------|:----------|:--------|----:|-----------:|--------:|--------:|
| claude-fable-5-2 | few_shot  | D1      | 188 |     0.6064 |  0.5351 |  0.6734 |
| claude-fable-5-2 | few_shot  | D2      | 191 |     0.6702 |  0.6007 |  0.7329 |
| claude-fable-5-2 | zero_shot | D1      | 188 |     0.6117 |  0.5405 |  0.6785 |
| claude-fable-5-2 | zero_shot | D2      | 191 |     0.6492 |  0.5792 |  0.7133 |

Merged owner rows: 1516 → merged_results.jsonl
