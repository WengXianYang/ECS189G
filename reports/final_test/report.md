# Metrics report

Pairs: `xian_data_prep/outputs/upworthy_test.csv`

## Summary

| model            | method    | signal      |    n |   accuracy |   acc_ci_lo |   acc_ci_hi |   acc_significant |   n_significant |   brier |    ece |   auroc |   aurc |   mean_conf |   mean_regret_all_shipped |
|:-----------------|:----------|:------------|-----:|-----------:|------------:|------------:|------------------:|----------------:|--------:|-------:|--------:|-------:|------------:|--------------------------:|
| claude-fable-5-2 | few_shot  | combined    | 1543 |     0.6267 |      0.6023 |      0.6505 |            0.7614 |             440 |  0.2554 | 0.157  |  0.5884 | 0.288  |      0.7609 |                    0.0011 |
| claude-fable-5-2 | few_shot  | consistency | 1543 |     0.617  |      0.5925 |      0.6409 |            0.7477 |             440 |  0.3517 | 0.3205 |  0.5299 | 0.372  |      0.9355 |                    0.0012 |
| claude-fable-5-2 | few_shot  | stated      | 1543 |     0.6267 |      0.6023 |      0.6505 |            0.7614 |             440 |  0.2303 | 0.0508 |  0.5882 | 0.288  |      0.5863 |                    0.0011 |
| claude-fable-5-2 | zero_shot | combined    | 1543 |     0.6209 |      0.5964 |      0.6447 |            0.7682 |             440 |  0.2525 | 0.1393 |  0.6025 | 0.2874 |      0.7566 |                    0.0011 |
| claude-fable-5-2 | zero_shot | consistency | 1543 |     0.6235 |      0.599  |      0.6473 |            0.7545 |             440 |  0.3432 | 0.3098 |  0.5302 | 0.3627 |      0.9242 |                    0.0011 |
| claude-fable-5-2 | zero_shot | stated      | 1543 |     0.6209 |      0.5964 |      0.6447 |            0.7682 |             440 |  0.2293 | 0.0324 |  0.6025 | 0.2874 |      0.589  |                    0.0011 |
| claude-haiku-5-5 | few_shot  | combined    | 1543 |     0.5327 |      0.5078 |      0.5575 |            0.6023 |             440 |  0.2781 | 0.1454 |  0.5377 | 0.4519 |      0.6782 |                    0.0016 |
| claude-haiku-5-5 | few_shot  | consistency | 1543 |     0.5379 |      0.513  |      0.5627 |            0.6    |             440 |  0.3644 | 0.2789 |  0.5253 | 0.4538 |      0.8143 |                    0.0016 |
| claude-haiku-5-5 | few_shot  | stated      | 1543 |     0.5386 |      0.5136 |      0.5633 |            0.6091 |             440 |  0.2484 | 0.0095 |  0.5259 | 0.4547 |      0.5422 |                    0.0016 |
| claude-haiku-5-5 | reasoning | combined    | 1543 |     0.569  |      0.5442 |      0.5935 |            0.6523 |             440 |  0.2693 | 0.1545 |  0.5628 | 0.3838 |      0.7235 |                    0.0015 |
| claude-haiku-5-5 | reasoning | consistency | 1543 |     0.5742 |      0.5494 |      0.5987 |            0.6614 |             440 |  0.357  | 0.3112 |  0.5369 | 0.4075 |      0.8821 |                    0.0014 |
| claude-haiku-5-5 | reasoning | stated      | 1543 |     0.5664 |      0.5416 |      0.591  |            0.6409 |             440 |  0.2428 | 0.0185 |  0.5643 | 0.3855 |      0.5654 |                    0.0015 |
| claude-haiku-5-5 | zero_shot | combined    | 1543 |     0.5515 |      0.5266 |      0.5762 |            0.6386 |             440 |  0.28   | 0.1583 |  0.5419 | 0.4135 |      0.7007 |                    0.0016 |
| claude-haiku-5-5 | zero_shot | consistency | 1543 |     0.5392 |      0.5143 |      0.564  |            0.6182 |             440 |  0.372  | 0.3037 |  0.5388 | 0.4336 |      0.8429 |                    0.0016 |
| claude-haiku-5-5 | zero_shot | stated      | 1543 |     0.5515 |      0.5266 |      0.5762 |            0.6364 |             440 |  0.2462 | 0.0163 |  0.5451 | 0.4128 |      0.5586 |                    0.0016 |
| embedding        | baseline  | prob        | 1543 |     0.5301 |      0.5052 |      0.5549 |            0.5591 |             440 |  0.3015 | 0.1535 |  0.4965 | 0.4785 |      0.6833 |                    0.0018 |
| features         | baseline  | prob        | 1543 |     0.5068 |      0.4819 |      0.5317 |            0.5159 |             440 |  0.2659 | 0.1026 |  0.5084 | 0.4759 |      0.6071 |                    0.0019 |
| qwen3:14b        | few_shot  | combined    | 1543 |     0.5399 |      0.5149 |      0.5646 |            0.6477 |             440 |  0.2847 | 0.1614 |  0.5337 | 0.4379 |      0.7013 |                    0.0016 |
| qwen3:14b        | few_shot  | consistency | 1543 |     0.545  |      0.5201 |      0.5697 |            0.6318 |             440 |  0.3442 | 0.2521 |  0.5245 | 0.4339 |      0.7965 |                    0.0016 |
| qwen3:14b        | few_shot  | stated      | 1543 |     0.5392 |      0.5143 |      0.564  |            0.625  |             440 |  0.255  | 0.0687 |  0.5317 | 0.4446 |      0.6077 |                    0.0016 |
| qwen3:14b        | zero_shot | combined    | 1543 |     0.5541 |      0.5292 |      0.5788 |            0.6341 |             440 |  0.2951 | 0.1937 |  0.5427 | 0.4186 |      0.7478 |                    0.0016 |
| qwen3:14b        | zero_shot | consistency | 1543 |     0.5509 |      0.526  |      0.5755 |            0.6318 |             440 |  0.3519 | 0.2846 |  0.5491 | 0.4252 |      0.8354 |                    0.0016 |
| qwen3:14b        | zero_shot | stated      | 1543 |     0.5554 |      0.5305 |      0.58   |            0.6295 |             440 |  0.262  | 0.1073 |  0.5327 | 0.4252 |      0.6622 |                    0.0016 |

## Position bias and order consistency (greedy calls)

| model            | method    |   pairs |   order_consistency |   picked_first_rate |
|:-----------------|:----------|--------:|--------------------:|--------------------:|
| claude-fable-5-2 | few_shot  |    1543 |              0.871  |              0.5366 |
| claude-fable-5-2 | zero_shot |    1543 |              0.8483 |              0.5596 |
| claude-haiku-5-5 | few_shot  |    1543 |              0.6241 |              0.397  |
| claude-haiku-5-5 | reasoning |    1543 |              0.7861 |              0.452  |
| claude-haiku-5-5 | zero_shot |    1543 |              0.6863 |              0.4514 |
| qwen3:14b        | few_shot  |    1543 |              0.6286 |              0.4621 |
| qwen3:14b        | zero_shot |    1543 |              0.6753 |              0.4744 |

## Skipping policy (tau chosen on dev, target accuracy 0.8)

| model            | method    | signal      |   target_acc |       tau |   coverage |   n_skipped_tests |   selective_acc |   regret_per_skipped |   regret_per_pair |   tests_saved_share |
|:-----------------|:----------|:------------|-------------:|----------:|-----------:|------------------:|----------------:|---------------------:|------------------:|--------------------:|
| claude-fable-5-2 | few_shot  | combined    |          0.8 |   0.825   |    0.1186  |               183 |         0.81967 |              0.00042 |           5e-05   |             0.1186  |
| claude-fable-5-2 | few_shot  | consistency |          0.8 | inf       |    0       |                 0 |       nan       |            nan       |           0       |             0       |
| claude-fable-5-2 | few_shot  | stated      |          0.8 |   0.65    |    0.1186  |               183 |         0.81967 |              0.00042 |           5e-05   |             0.1186  |
| claude-fable-5-2 | zero_shot | combined    |          0.8 |   0.8375  |    0.07777 |               120 |         0.85    |              0.00045 |           3e-05   |             0.07777 |
| claude-fable-5-2 | zero_shot | consistency |          0.8 | inf       |    0       |                 0 |       nan       |            nan       |           0       |             0       |
| claude-fable-5-2 | zero_shot | stated      |          0.8 |   0.675   |    0.07777 |               120 |         0.85    |              0.00045 |           3e-05   |             0.07777 |
| claude-haiku-5-5 | few_shot  | combined    |          0.8 | inf       |    0       |                 0 |       nan       |            nan       |           0       |             0       |
| claude-haiku-5-5 | few_shot  | consistency |          0.8 | inf       |    0       |                 0 |       nan       |            nan       |           0       |             0       |
| claude-haiku-5-5 | few_shot  | stated      |          0.8 | inf       |    0       |                 0 |       nan       |            nan       |           0       |             0       |
| claude-haiku-5-5 | reasoning | combined    |          0.8 | inf       |    0       |                 0 |       nan       |            nan       |           0       |             0       |
| claude-haiku-5-5 | reasoning | consistency |          0.8 | inf       |    0       |                 0 |       nan       |            nan       |           0       |             0       |
| claude-haiku-5-5 | reasoning | stated      |          0.8 | inf       |    0       |                 0 |       nan       |            nan       |           0       |             0       |
| claude-haiku-5-5 | zero_shot | combined    |          0.8 | inf       |    0       |                 0 |       nan       |            nan       |           0       |             0       |
| claude-haiku-5-5 | zero_shot | consistency |          0.8 | inf       |    0       |                 0 |       nan       |            nan       |           0       |             0       |
| claude-haiku-5-5 | zero_shot | stated      |          0.8 | inf       |    0       |                 0 |       nan       |            nan       |           0       |             0       |
| embedding        | baseline  | prob        |          0.8 |   0.50031 |    1       |              1543 |         0.53014 |              0.00183 |           0.00183 |             1       |
| features         | baseline  | prob        |          0.8 |   0.73446 |    0.1173  |               181 |         0.59116 |              0.00142 |           0.00017 |             0.1173  |
| qwen3:14b        | few_shot  | combined    |          0.8 | inf       |    0       |                 0 |       nan       |            nan       |           0       |             0       |
| qwen3:14b        | few_shot  | consistency |          0.8 | inf       |    0       |                 0 |       nan       |            nan       |           0       |             0       |
| qwen3:14b        | few_shot  | stated      |          0.8 | inf       |    0       |                 0 |       nan       |            nan       |           0       |             0       |
| qwen3:14b        | zero_shot | combined    |          0.8 | inf       |    0       |                 0 |       nan       |            nan       |           0       |             0       |
| qwen3:14b        | zero_shot | consistency |          0.8 | inf       |    0       |                 0 |       nan       |            nan       |           0       |             0       |
| qwen3:14b        | zero_shot | stated      |          0.8 | inf       |    0       |                 0 |       nan       |            nan       |           0       |             0       |

Figures: reliability.png, risk_coverage.png
