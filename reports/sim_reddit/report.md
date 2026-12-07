# Metrics report

Pairs: `reddit/reddit_pairs.csv`

## Summary

| model            | method      | signal      |   n |   accuracy |   acc_ci_lo |   acc_ci_hi |   acc_significant |   n_significant |   brier |    ece |   auroc |   aurc |   mean_conf |   mean_regret_all_shipped |
|:-----------------|:------------|:------------|----:|-----------:|------------:|------------:|------------------:|----------------:|--------:|-------:|--------:|-------:|------------:|--------------------------:|
| claude-fable-5-2 | few_shot    | combined    | 500 |      0.524 |      0.4802 |      0.5674 |               nan |               0 |  0.2989 | 0.2071 |  0.555  | 0.4059 |      0.7311 |                   184.392 |
| claude-fable-5-2 | few_shot    | consistency | 500 |      0.538 |      0.4942 |      0.5812 |               nan |               0 |  0.4265 | 0.391  |  0.4921 | 0.4682 |      0.907  |                   181.084 |
| claude-fable-5-2 | few_shot    | stated      | 500 |      0.524 |      0.4802 |      0.5674 |               nan |               0 |  0.2479 | 0.0504 |  0.5552 | 0.4058 |      0.5552 |                   184.392 |
| claude-fable-5-2 | zero_shot   | combined    | 500 |      0.512 |      0.4683 |      0.5556 |               nan |               0 |  0.3035 | 0.2249 |  0.5912 | 0.3977 |      0.7369 |                   194.028 |
| claude-fable-5-2 | zero_shot   | consistency | 500 |      0.526 |      0.4822 |      0.5694 |               nan |               0 |  0.434  | 0.394  |  0.5012 | 0.4719 |      0.912  |                   180.94  |
| claude-fable-5-2 | zero_shot   | stated      | 500 |      0.512 |      0.4683 |      0.5556 |               nan |               0 |  0.248  | 0.0727 |  0.5915 | 0.3976 |      0.5618 |                   194.028 |
| claude-haiku-5-5 | few_shot    | combined    | 500 |      0.51  |      0.4663 |      0.5536 |               nan |               0 |  0.2987 | 0.185  |  0.4903 | 0.4901 |      0.685  |                   204.666 |
| claude-haiku-5-5 | few_shot    | consistency | 500 |      0.5   |      0.4563 |      0.5437 |               nan |               0 |  0.4055 | 0.3257 |  0.5036 | 0.4979 |      0.8257 |                   216.78  |
| claude-haiku-5-5 | few_shot    | stated      | 500 |      0.508 |      0.4643 |      0.5516 |               nan |               0 |  0.252  | 0.052  |  0.4955 | 0.4868 |      0.5443 |                   204.73  |
| claude-haiku-5-5 | persona_sim | combined    | 500 |      0.498 |      0.4544 |      0.5417 |               nan |               0 |  0.3321 | 0.2662 |  0.5354 | 0.4729 |      0.7583 |                   218.31  |
| claude-haiku-5-5 | persona_sim | consistency | 500 |      0.498 |      0.4544 |      0.5417 |               nan |               0 |  0.3321 | 0.2662 |  0.5354 | 0.4729 |      0.7583 |                   218.31  |
| claude-haiku-5-5 | reasoning   | combined    | 500 |      0.494 |      0.4504 |      0.5377 |               nan |               0 |  0.319  | 0.2417 |  0.4948 | 0.5056 |      0.7337 |                   208.574 |
| claude-haiku-5-5 | reasoning   | consistency | 500 |      0.488 |      0.4444 |      0.5317 |               nan |               0 |  0.4362 | 0.4022 |  0.5001 | 0.5043 |      0.8902 |                   208.736 |
| claude-haiku-5-5 | reasoning   | stated      | 500 |      0.49  |      0.4464 |      0.5337 |               nan |               0 |  0.2596 | 0.0882 |  0.4991 | 0.5083 |      0.5782 |                   205.946 |
| claude-haiku-5-5 | zero_shot   | combined    | 500 |      0.512 |      0.4683 |      0.5556 |               nan |               0 |  0.3074 | 0.2161 |  0.507  | 0.4822 |      0.7173 |                   208.518 |
| claude-haiku-5-5 | zero_shot   | consistency | 500 |      0.498 |      0.4544 |      0.5417 |               nan |               0 |  0.42   | 0.37   |  0.52   | 0.4988 |      0.866  |                   211.446 |
| claude-haiku-5-5 | zero_shot   | stated      | 500 |      0.504 |      0.4603 |      0.5476 |               nan |               0 |  0.2552 | 0.0656 |  0.5171 | 0.4837 |      0.5689 |                   216.236 |
| gpt-6-luna       | few_shot    | combined    | 500 |      0.488 |      0.4444 |      0.5317 |               nan |               0 |  0.3113 | 0.2321 |  0.5287 | 0.4797 |      0.7201 |                   213.736 |
| gpt-6-luna       | few_shot    | consistency | 500 |      0.488 |      0.4444 |      0.5317 |               nan |               0 |  0.44   | 0.396  |  0.5224 | 0.4866 |      0.884  |                   200.146 |
| gpt-6-luna       | few_shot    | stated      | 500 |      0.488 |      0.4444 |      0.5317 |               nan |               0 |  0.2538 | 0.0688 |  0.5257 | 0.4816 |      0.5562 |                   213.736 |
| gpt-6-luna       | zero_shot   | combined    | 500 |      0.5   |      0.4563 |      0.5437 |               nan |               0 |  0.3097 | 0.2274 |  0.5337 | 0.4656 |      0.7274 |                   203.948 |
| gpt-6-luna       | zero_shot   | consistency | 500 |      0.51  |      0.4663 |      0.5536 |               nan |               0 |  0.4435 | 0.397  |  0.498  | 0.4848 |      0.901  |                   192.644 |
| gpt-6-luna       | zero_shot   | stated      | 500 |      0.5   |      0.4563 |      0.5437 |               nan |               0 |  0.2521 | 0.0552 |  0.532  | 0.4669 |      0.5539 |                   203.948 |
| qwen3.6:35b      | few_shot    | combined    | 500 |      0.53  |      0.4862 |      0.5734 |               nan |               0 |  0.2923 | 0.1777 |  0.5011 | 0.4627 |      0.7077 |                   182.486 |
| qwen3.6:35b      | few_shot    | consistency | 500 |      0.528 |      0.4842 |      0.5714 |               nan |               0 |  0.3407 | 0.2613 |  0.5151 | 0.4658 |      0.7893 |                   180.718 |
| qwen3.6:35b      | few_shot    | stated      | 500 |      0.522 |      0.4782 |      0.5654 |               nan |               0 |  0.2664 | 0.117  |  0.4999 | 0.4748 |      0.6285 |                   185.552 |
| qwen3.6:35b      | zero_shot   | combined    | 500 |      0.522 |      0.4782 |      0.5654 |               nan |               0 |  0.3096 | 0.2205 |  0.4963 | 0.4583 |      0.7325 |                   198.47  |
| qwen3.6:35b      | zero_shot   | consistency | 500 |      0.522 |      0.4782 |      0.5654 |               nan |               0 |  0.3663 | 0.2992 |  0.4958 | 0.4624 |      0.8172 |                   201.13  |
| qwen3.6:35b      | zero_shot   | stated      | 500 |      0.526 |      0.4822 |      0.5694 |               nan |               0 |  0.2749 | 0.1684 |  0.4855 | 0.4658 |      0.6498 |                   196.772 |
| qwen3.8:27b      | reasoning   | combined    | 500 |      0.522 |      0.4782 |      0.5654 |               nan |               0 |  0.3208 | 0.2402 |  0.5206 | 0.461  |      0.7461 |                   187.084 |
| qwen3.8:27b      | reasoning   | consistency | 500 |      0.512 |      0.4683 |      0.5556 |               nan |               0 |  0.425  | 0.362  |  0.5061 | 0.462  |      0.874  |                   207.894 |
| qwen3.8:27b      | reasoning   | stated      | 500 |      0.522 |      0.4782 |      0.5654 |               nan |               0 |  0.2626 | 0.1082 |  0.5206 | 0.4609 |      0.6181 |                   187.084 |
| qwen3:14b        | few_shot    | combined    | 500 |      0.518 |      0.4742 |      0.5615 |               nan |               0 |  0.2966 | 0.1824 |  0.527  | 0.4452 |      0.6968 |                   208.776 |
| qwen3:14b        | few_shot    | consistency | 500 |      0.512 |      0.4683 |      0.5556 |               nan |               0 |  0.38   | 0.3015 |  0.5195 | 0.4649 |      0.8135 |                   208.574 |
| qwen3:14b        | few_shot    | stated      | 500 |      0.512 |      0.4683 |      0.5556 |               nan |               0 |  0.2544 | 0.0735 |  0.5387 | 0.4417 |      0.5812 |                   212.016 |
| qwen3:14b        | reasoning   | combined    | 500 |      0.502 |      0.4583 |      0.5456 |               nan |               0 |  0.3261 | 0.2566 |  0.5412 | 0.4659 |      0.7586 |                   205.506 |
| qwen3:14b        | reasoning   | consistency | 500 |      0.504 |      0.4603 |      0.5476 |               nan |               0 |  0.4315 | 0.385  |  0.5198 | 0.4789 |      0.889  |                   207.53  |
| qwen3:14b        | reasoning   | stated      | 500 |      0.502 |      0.4583 |      0.5456 |               nan |               0 |  0.2658 | 0.1263 |  0.5405 | 0.4665 |      0.6283 |                   205.506 |
| qwen3:14b        | zero_shot   | combined    | 500 |      0.52  |      0.4762 |      0.5635 |               nan |               0 |  0.3075 | 0.2133 |  0.5275 | 0.4474 |      0.7333 |                   195.808 |
| qwen3:14b        | zero_shot   | consistency | 500 |      0.522 |      0.4782 |      0.5654 |               nan |               0 |  0.3903 | 0.3303 |  0.517  | 0.4564 |      0.851  |                   197.098 |
| qwen3:14b        | zero_shot   | stated      | 500 |      0.514 |      0.4703 |      0.5575 |               nan |               0 |  0.2631 | 0.1073 |  0.5237 | 0.4486 |      0.6156 |                   202.974 |

## Position bias and order consistency (greedy calls)

| model            | method      |   pairs |   order_consistency |   picked_first_rate |
|:-----------------|:------------|--------:|--------------------:|--------------------:|
| claude-fable-5-2 | few_shot    |     500 |              0.814  |               0.521 |
| claude-fable-5-2 | zero_shot   |     500 |              0.824  |               0.5   |
| claude-haiku-5-5 | few_shot    |     500 |              0.654  |               0.337 |
| claude-haiku-5-5 | persona_sim |     500 |            nan      |             nan     |
| claude-haiku-5-5 | reasoning   |     500 |              0.81   |               0.451 |
| claude-haiku-5-5 | zero_shot   |     500 |              0.726  |               0.423 |
| gpt-6-luna       | few_shot    |     500 |              0.768  |               0.442 |
| gpt-6-luna       | zero_shot   |     500 |              0.802  |               0.453 |
| qwen3.6:35b      | few_shot    |     500 |              0.792  |               0.5   |
| qwen3.6:35b      | zero_shot   |     500 |              0.784  |               0.496 |
| qwen3.8:27b      | reasoning   |     500 |              0.748  |               0.504 |
| qwen3:14b        | few_shot    |     500 |              0.622  |               0.349 |
| qwen3:14b        | reasoning   |     500 |              0.7776 |               0.454 |
| qwen3:14b        | zero_shot   |     500 |              0.712  |               0.408 |

## Skipping policy (tau chosen on dev, target accuracy 0.8)

| model            | method      | signal      |   target_acc |      tau |   coverage |   n_skipped_tests |   selective_acc |   regret_per_skipped |   regret_per_pair |   tests_saved_share |
|:-----------------|:------------|:------------|-------------:|---------:|-----------:|------------------:|----------------:|---------------------:|------------------:|--------------------:|
| claude-fable-5-2 | few_shot    | combined    |          0.8 |   0.83   |      0.008 |                 4 |            0.75 |                  2   |             0.016 |               0.008 |
| claude-fable-5-2 | few_shot    | consistency |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| claude-fable-5-2 | few_shot    | stated      |          0.8 |   0.66   |      0.008 |                 4 |            0.75 |                  2   |             0.016 |               0.008 |
| claude-fable-5-2 | zero_shot   | combined    |          0.8 |   0.8375 |      0.01  |                 5 |            0.8  |                  1.6 |             0.016 |               0.01  |
| claude-fable-5-2 | zero_shot   | consistency |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| claude-fable-5-2 | zero_shot   | stated      |          0.8 |   0.675  |      0.01  |                 5 |            0.8  |                  1.6 |             0.016 |               0.01  |
| claude-haiku-5-5 | few_shot    | combined    |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| claude-haiku-5-5 | few_shot    | consistency |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| claude-haiku-5-5 | few_shot    | stated      |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| claude-haiku-5-5 | persona_sim | combined    |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| claude-haiku-5-5 | persona_sim | consistency |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| claude-haiku-5-5 | reasoning   | combined    |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| claude-haiku-5-5 | reasoning   | consistency |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| claude-haiku-5-5 | reasoning   | stated      |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| claude-haiku-5-5 | zero_shot   | combined    |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| claude-haiku-5-5 | zero_shot   | consistency |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| claude-haiku-5-5 | zero_shot   | stated      |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| gpt-6-luna       | few_shot    | combined    |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| gpt-6-luna       | few_shot    | consistency |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| gpt-6-luna       | few_shot    | stated      |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| gpt-6-luna       | zero_shot   | combined    |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| gpt-6-luna       | zero_shot   | consistency |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| gpt-6-luna       | zero_shot   | stated      |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| qwen3.6:35b      | few_shot    | combined    |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| qwen3.6:35b      | few_shot    | consistency |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| qwen3.6:35b      | few_shot    | stated      |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| qwen3.6:35b      | zero_shot   | combined    |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| qwen3.6:35b      | zero_shot   | consistency |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| qwen3.6:35b      | zero_shot   | stated      |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| qwen3.8:27b      | reasoning   | combined    |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| qwen3.8:27b      | reasoning   | consistency |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| qwen3.8:27b      | reasoning   | stated      |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| qwen3:14b        | few_shot    | combined    |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| qwen3:14b        | few_shot    | consistency |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| qwen3:14b        | few_shot    | stated      |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| qwen3:14b        | reasoning   | combined    |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| qwen3:14b        | reasoning   | consistency |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| qwen3:14b        | reasoning   | stated      |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| qwen3:14b        | zero_shot   | combined    |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| qwen3:14b        | zero_shot   | consistency |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |
| qwen3:14b        | zero_shot   | stated      |          0.8 | inf      |      0     |                 0 |          nan    |                nan   |             0     |               0     |

Figures: reliability.png, risk_coverage.png
