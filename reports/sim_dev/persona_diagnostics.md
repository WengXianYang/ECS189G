# Persona simulation diagnostics: dev

- Calls: 15440; parsed: 15439 (99.99%); errors: 0
- Position bias: personas picked the first-listed headline 60.7% of the time
- Pairs: 386; vote ties (20/20): 20
- Majority-vote accuracy (ties = 0.5): 0.521
- Vote margin: median 0.30; unanimous pairs 2.1%; split 60/40 or closer 43.5%
- Per-persona accuracy (single votes, both orders): min 0.473, median 0.503, max 0.552
- Accuracy on significant pairs (n=111): 0.536
- vs claude-haiku-5-5 zero_shot (n=379): persona_sim 0.517 vs 0.596; only-sim-right 51, only-ref-right 81; exact McNemar p = 0.0113
- vs claude-fable-5-2 few_shot (n=379): persona_sim 0.517 vs 0.639; only-sim-right 66, only-ref-right 112; exact McNemar p = 0.0007

| persona | accuracy |
|---|---|
| a 28-year-old marketing coordinator in New York City, liberal, follows pop culture, femini | 0.552 |
| a 24-year-old barista and aspiring musician in Portland, Oregon, progressive, shares posts | 0.544 |
| a 22-year-old recent graduate looking for work in Atlanta, progressive, interested in race | 0.543 |
| a 19-year-old college student in Texas studying nursing, moderate politics, mostly scrolls | 0.541 |
| a 33-year-old graphic designer in Los Angeles, liberal, drawn to clever, visual and LGBTQ- | 0.536 |
| a 42-year-old high school history teacher in Chicago, liberal, interested in education, ci | 0.518 |
| a 37-year-old environmental scientist in Colorado, liberal, follows climate, science and a | 0.518 |
| a 36-year-old stay-at-home parent of two young kids in Ohio, moderate, looks for parenting | 0.517 |
| a 45-year-old social worker in Minneapolis, progressive, follows poverty, healthcare and c | 0.505 |
| a 63-year-old retired nurse in Florida, moderate, likes health news, grandchildren photos  | 0.504 |
| a 30-year-old first-generation immigrant from Mexico working in construction in Denver, mo | 0.501 |
| a 70-year-old retired factory worker in Michigan, moderate, reads about veterans, local ne | 0.499 |
| a 49-year-old police sergeant in Pennsylvania, conservative, reads about public safety, co | 0.496 |
| a 39-year-old ER doctor in Boston, moderate-liberal, little free time, clicks only when a  | 0.495 |
| a 51-year-old accountant in suburban New Jersey, conservative-leaning, skeptical of emotio | 0.494 |
| a 55-year-old truck driver from rural Tennessee, conservative, checks Facebook during brea | 0.494 |
| a 26-year-old Army veteran in North Carolina studying engineering on the GI Bill, moderate | 0.492 |
| a 58-year-old church volunteer and part-time bookkeeper in Alabama, conservative, shares u | 0.490 |
| a 31-year-old software engineer in Seattle, independent voter, skims headlines quickly and | 0.474 |
| a 47-year-old small-business owner (auto repair shop) in Arizona, conservative, cares abou | 0.473 |
