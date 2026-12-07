# Metrics report

Pairs: `xian_data_prep/outputs/upworthy_test.csv`

## Summary

| model            | method      | signal      |    n |   accuracy |   acc_ci_lo |   acc_ci_hi |   acc_significant |   n_significant |   brier |    ece |   auroc |   aurc |   mean_conf |   mean_regret_all_shipped |
|:-----------------|:------------|:------------|-----:|-----------:|------------:|------------:|------------------:|----------------:|--------:|-------:|--------:|-------:|------------:|--------------------------:|
| claude-fable-5-2 | few_shot    | combined    | 1543 |     0.6267 |      0.6023 |      0.6505 |            0.7614 |             440 |  0.2554 | 0.157  |  0.5884 | 0.288  |      0.7609 |                    0.0011 |
| claude-fable-5-2 | few_shot    | consistency | 1543 |     0.617  |      0.5925 |      0.6409 |            0.7477 |             440 |  0.3517 | 0.3205 |  0.5299 | 0.372  |      0.9355 |                    0.0012 |
| claude-fable-5-2 | few_shot    | stated      | 1543 |     0.6267 |      0.6023 |      0.6505 |            0.7614 |             440 |  0.2303 | 0.0508 |  0.5882 | 0.288  |      0.5863 |                    0.0011 |
| claude-fable-5-2 | zero_shot   | combined    | 1543 |     0.6209 |      0.5964 |      0.6447 |            0.7682 |             440 |  0.2525 | 0.1393 |  0.6025 | 0.2874 |      0.7566 |                    0.0011 |
| claude-fable-5-2 | zero_shot   | consistency | 1543 |     0.6235 |      0.599  |      0.6473 |            0.7545 |             440 |  0.3432 | 0.3098 |  0.5302 | 0.3627 |      0.9242 |                    0.0011 |
| claude-fable-5-2 | zero_shot   | stated      | 1543 |     0.6209 |      0.5964 |      0.6447 |            0.7682 |             440 |  0.2293 | 0.0324 |  0.6025 | 0.2874 |      0.589  |                    0.0011 |
| claude-haiku-5-5 | few_shot    | combined    | 1543 |     0.5327 |      0.5078 |      0.5575 |            0.6023 |             440 |  0.2781 | 0.1454 |  0.5377 | 0.4519 |      0.6782 |                    0.0016 |
| claude-haiku-5-5 | few_shot    | consistency | 1543 |     0.5379 |      0.513  |      0.5627 |            0.6    |             440 |  0.3644 | 0.2789 |  0.5253 | 0.4538 |      0.8143 |                    0.0016 |
| claude-haiku-5-5 | few_shot    | stated      | 1543 |     0.5386 |      0.5136 |      0.5633 |            0.6091 |             440 |  0.2484 | 0.0095 |  0.5259 | 0.4547 |      0.5422 |                    0.0016 |
| claude-haiku-5-5 | persona_sim | combined    | 1543 |     0.5321 |      0.5071 |      0.5569 |            0.5636 |             440 |  0.2788 | 0.1436 |  0.5331 | 0.4382 |      0.6757 |                    0.0018 |
| claude-haiku-5-5 | persona_sim | consistency | 1543 |     0.5321 |      0.5071 |      0.5569 |            0.5636 |             440 |  0.2788 | 0.1436 |  0.5331 | 0.4382 |      0.6757 |                    0.0018 |
| claude-haiku-5-5 | reasoning   | combined    | 1543 |     0.569  |      0.5442 |      0.5935 |            0.6523 |             440 |  0.2693 | 0.1545 |  0.5628 | 0.3838 |      0.7235 |                    0.0015 |
| claude-haiku-5-5 | reasoning   | consistency | 1543 |     0.5742 |      0.5494 |      0.5987 |            0.6614 |             440 |  0.357  | 0.3112 |  0.5369 | 0.4075 |      0.8821 |                    0.0014 |
| claude-haiku-5-5 | reasoning   | stated      | 1543 |     0.5664 |      0.5416 |      0.591  |            0.6409 |             440 |  0.2428 | 0.0185 |  0.5643 | 0.3855 |      0.5654 |                    0.0015 |
| claude-haiku-5-5 | zero_shot   | combined    | 1543 |     0.5515 |      0.5266 |      0.5762 |            0.6386 |             440 |  0.28   | 0.1583 |  0.5419 | 0.4135 |      0.7007 |                    0.0016 |
| claude-haiku-5-5 | zero_shot   | consistency | 1543 |     0.5392 |      0.5143 |      0.564  |            0.6182 |             440 |  0.372  | 0.3037 |  0.5388 | 0.4336 |      0.8429 |                    0.0016 |
| claude-haiku-5-5 | zero_shot   | stated      | 1543 |     0.5515 |      0.5266 |      0.5762 |            0.6364 |             440 |  0.2462 | 0.0163 |  0.5451 | 0.4128 |      0.5586 |                    0.0016 |
| gpt-6-luna       | few_shot    | combined    | 1543 |     0.5599 |      0.5351 |      0.5845 |            0.625  |             440 |  0.2865 | 0.1834 |  0.5473 | 0.4034 |      0.7309 |                    0.0016 |
| gpt-6-luna       | few_shot    | consistency | 1543 |     0.5535 |      0.5286 |      0.5781 |            0.5977 |             440 |  0.3885 | 0.3305 |  0.523  | 0.4328 |      0.8814 |                    0.0016 |
| gpt-6-luna       | few_shot    | stated      | 1543 |     0.5599 |      0.5351 |      0.5845 |            0.625  |             440 |  0.2456 | 0.0339 |  0.5475 | 0.4032 |      0.5804 |                    0.0016 |
| gpt-6-luna       | reasoning   | combined    | 1543 |     0.5606 |      0.5357 |      0.5852 |            0.6227 |             440 |  0.2815 | 0.1776 |  0.5558 | 0.3953 |      0.7375 |                    0.0016 |
| gpt-6-luna       | reasoning   | consistency | 1543 |     0.5489 |      0.524  |      0.5736 |            0.6091 |             440 |  0.3803 | 0.3412 |  0.5538 | 0.4214 |      0.8901 |                    0.0016 |
| gpt-6-luna       | reasoning   | stated      | 1543 |     0.5606 |      0.5357 |      0.5852 |            0.6227 |             440 |  0.2444 | 0.0258 |  0.5563 | 0.3952 |      0.5849 |                    0.0016 |
| gpt-6-luna       | zero_shot   | combined    | 1543 |     0.5749 |      0.55   |      0.5993 |            0.6432 |             440 |  0.2809 | 0.1786 |  0.5431 | 0.3825 |      0.7436 |                    0.0015 |
| gpt-6-luna       | zero_shot   | consistency | 1543 |     0.5625 |      0.5377 |      0.5871 |            0.6205 |             440 |  0.3808 | 0.3357 |  0.5377 | 0.4278 |      0.8983 |                    0.0016 |
| gpt-6-luna       | zero_shot   | stated      | 1543 |     0.5749 |      0.55   |      0.5993 |            0.6432 |             440 |  0.2431 | 0.0215 |  0.5432 | 0.3823 |      0.5889 |                    0.0015 |
| qwen3.6:35b      | few_shot    | combined    | 1543 |     0.5762 |      0.5513 |      0.6006 |            0.6682 |             440 |  0.2602 | 0.1221 |  0.5662 | 0.3683 |      0.6983 |                    0.0014 |
| qwen3.6:35b      | few_shot    | consistency | 1543 |     0.5742 |      0.5494 |      0.5987 |            0.6636 |             440 |  0.2922 | 0.1984 |  0.5666 | 0.3708 |      0.7726 |                    0.0014 |
| qwen3.6:35b      | few_shot    | stated      | 1543 |     0.5645 |      0.5396 |      0.589  |            0.6477 |             440 |  0.2466 | 0.0618 |  0.568  | 0.3802 |      0.6257 |                    0.0015 |
| qwen3.6:35b      | zero_shot   | combined    | 1543 |     0.571  |      0.5461 |      0.5955 |            0.675  |             440 |  0.2775 | 0.1665 |  0.5492 | 0.3913 |      0.7287 |                    0.0014 |
| qwen3.6:35b      | zero_shot   | consistency | 1543 |     0.5723 |      0.5474 |      0.5967 |            0.675  |             440 |  0.3108 | 0.2201 |  0.5466 | 0.3915 |      0.7924 |                    0.0014 |
| qwen3.6:35b      | zero_shot   | stated      | 1543 |     0.558  |      0.5331 |      0.5826 |            0.6614 |             440 |  0.2593 | 0.1103 |  0.5542 | 0.4074 |      0.6664 |                    0.0014 |
| qwen3.8:27b      | reasoning   | combined    | 1543 |     0.5813 |      0.5565 |      0.6057 |            0.6477 |             440 |  0.2882 | 0.202  |  0.535  | 0.3792 |      0.7582 |                    0.0014 |
| qwen3.8:27b      | reasoning   | consistency | 1543 |     0.569  |      0.5442 |      0.5935 |            0.6318 |             440 |  0.3798 | 0.3286 |  0.5269 | 0.4192 |      0.895  |                    0.0015 |
| qwen3.8:27b      | reasoning   | stated      | 1543 |     0.5813 |      0.5565 |      0.6057 |            0.6477 |             440 |  0.2454 | 0.0592 |  0.5354 | 0.379  |      0.6213 |                    0.0014 |
| qwen3:14b        | few_shot    | combined    | 1543 |     0.5399 |      0.5149 |      0.5646 |            0.6477 |             440 |  0.2847 | 0.1614 |  0.5337 | 0.4379 |      0.7013 |                    0.0016 |
| qwen3:14b        | few_shot    | consistency | 1543 |     0.545  |      0.5201 |      0.5697 |            0.6318 |             440 |  0.3442 | 0.2521 |  0.5245 | 0.4339 |      0.7965 |                    0.0016 |
| qwen3:14b        | few_shot    | stated      | 1543 |     0.5392 |      0.5143 |      0.564  |            0.625  |             440 |  0.255  | 0.0687 |  0.5317 | 0.4446 |      0.6077 |                    0.0016 |
| qwen3:14b        | reasoning   | combined    | 1543 |     0.5561 |      0.5312 |      0.5807 |            0.6205 |             440 |  0.305  | 0.2193 |  0.5193 | 0.4249 |      0.7544 |                    0.0016 |
| qwen3:14b        | reasoning   | consistency | 1543 |     0.545  |      0.5201 |      0.5697 |            0.5955 |             440 |  0.3932 | 0.3315 |  0.5208 | 0.4407 |      0.8746 |                    0.0017 |
| qwen3:14b        | reasoning   | stated      | 1543 |     0.5561 |      0.5312 |      0.5807 |            0.6205 |             440 |  0.257  | 0.0954 |  0.5195 | 0.4248 |      0.6342 |                    0.0016 |
| qwen3:14b        | zero_shot   | combined    | 1543 |     0.5541 |      0.5292 |      0.5788 |            0.6341 |             440 |  0.2951 | 0.1937 |  0.5427 | 0.4186 |      0.7478 |                    0.0016 |
| qwen3:14b        | zero_shot   | consistency | 1543 |     0.5509 |      0.526  |      0.5755 |            0.6318 |             440 |  0.3519 | 0.2846 |  0.5491 | 0.4252 |      0.8354 |                    0.0016 |
| qwen3:14b        | zero_shot   | stated      | 1543 |     0.5554 |      0.5305 |      0.58   |            0.6295 |             440 |  0.262  | 0.1073 |  0.5327 | 0.4252 |      0.6622 |                    0.0016 |

## Position bias and order consistency (greedy calls)

| model            | method      |   pairs |   order_consistency |   picked_first_rate |
|:-----------------|:------------|--------:|--------------------:|--------------------:|
| claude-fable-5-2 | few_shot    |    1543 |              0.871  |              0.5366 |
| claude-fable-5-2 | zero_shot   |    1543 |              0.8483 |              0.5596 |
| claude-haiku-5-5 | few_shot    |    1543 |              0.6241 |              0.397  |
| claude-haiku-5-5 | persona_sim |    1543 |            nan      |            nan      |
| claude-haiku-5-5 | reasoning   |    1543 |              0.7861 |              0.452  |
| claude-haiku-5-5 | zero_shot   |    1543 |              0.6863 |              0.4514 |
| gpt-6-luna       | few_shot    |    1543 |              0.7628 |              0.4631 |
| gpt-6-luna       | reasoning   |    1543 |              0.7802 |              0.4533 |
| gpt-6-luna       | zero_shot   |    1543 |              0.7965 |              0.476  |
| qwen3.6:35b      | few_shot    |    1543 |              0.6857 |              0.5347 |
| qwen3.6:35b      | zero_shot   |    1543 |              0.6954 |              0.4507 |
| qwen3.8:27b      | reasoning   |    1543 |              0.79   |              0.4734 |
| qwen3:14b        | few_shot    |    1543 |              0.6286 |              0.4621 |
| qwen3:14b        | reasoning   |    1543 |              0.7492 |              0.5366 |
| qwen3:14b        | zero_shot   |    1543 |              0.6753 |              0.4744 |

## Skipping policy (tau chosen on dev, target accuracy 0.8)

| model            | method      | signal      |   target_acc |      tau |   coverage |   n_skipped_tests |   selective_acc |   regret_per_skipped |   regret_per_pair |   tests_saved_share |
|:-----------------|:------------|:------------|-------------:|---------:|-----------:|------------------:|----------------:|---------------------:|------------------:|--------------------:|
| claude-fable-5-2 | few_shot    | combined    |          0.8 |   0.83   |    0.09721 |               150 |         0.84667 |              0.00039 |             4e-05 |             0.09721 |
| claude-fable-5-2 | few_shot    | consistency |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| claude-fable-5-2 | few_shot    | stated      |          0.8 |   0.66   |    0.09721 |               150 |         0.84667 |              0.00039 |             4e-05 |             0.09721 |
| claude-fable-5-2 | zero_shot   | combined    |          0.8 |   0.8375 |    0.07777 |               120 |         0.85    |              0.00045 |             3e-05 |             0.07777 |
| claude-fable-5-2 | zero_shot   | consistency |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| claude-fable-5-2 | zero_shot   | stated      |          0.8 |   0.675  |    0.07777 |               120 |         0.85    |              0.00045 |             3e-05 |             0.07777 |
| claude-haiku-5-5 | few_shot    | combined    |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| claude-haiku-5-5 | few_shot    | consistency |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| claude-haiku-5-5 | few_shot    | stated      |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| claude-haiku-5-5 | persona_sim | combined    |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| claude-haiku-5-5 | persona_sim | consistency |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| claude-haiku-5-5 | reasoning   | combined    |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| claude-haiku-5-5 | reasoning   | consistency |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| claude-haiku-5-5 | reasoning   | stated      |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| claude-haiku-5-5 | zero_shot   | combined    |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| claude-haiku-5-5 | zero_shot   | consistency |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| claude-haiku-5-5 | zero_shot   | stated      |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| gpt-6-luna       | few_shot    | combined    |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| gpt-6-luna       | few_shot    | consistency |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| gpt-6-luna       | few_shot    | stated      |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| gpt-6-luna       | reasoning   | combined    |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| gpt-6-luna       | reasoning   | consistency |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| gpt-6-luna       | reasoning   | stated      |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| gpt-6-luna       | zero_shot   | combined    |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| gpt-6-luna       | zero_shot   | consistency |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| gpt-6-luna       | zero_shot   | stated      |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| qwen3.6:35b      | few_shot    | combined    |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| qwen3.6:35b      | few_shot    | consistency |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| qwen3.6:35b      | few_shot    | stated      |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| qwen3.6:35b      | zero_shot   | combined    |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| qwen3.6:35b      | zero_shot   | consistency |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| qwen3.6:35b      | zero_shot   | stated      |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| qwen3.8:27b      | reasoning   | combined    |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| qwen3.8:27b      | reasoning   | consistency |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| qwen3.8:27b      | reasoning   | stated      |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| qwen3:14b        | few_shot    | combined    |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| qwen3:14b        | few_shot    | consistency |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| qwen3:14b        | few_shot    | stated      |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| qwen3:14b        | reasoning   | combined    |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| qwen3:14b        | reasoning   | consistency |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| qwen3:14b        | reasoning   | stated      |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| qwen3:14b        | zero_shot   | combined    |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| qwen3:14b        | zero_shot   | consistency |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |
| qwen3:14b        | zero_shot   | stated      |          0.8 | inf      |    0       |                 0 |       nan       |            nan       |             0     |             0       |

Figures: reliability.png, risk_coverage.png
