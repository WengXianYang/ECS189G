# Persona simulation diagnostics: test

- Calls: 61720; parsed: 61708 (99.98%); errors: 0
- Position bias: personas picked the first-listed headline 61.1% of the time
- Pairs: 1543; vote ties (20/20): 75
- Majority-vote accuracy (ties = 0.5): 0.529
- Vote margin: median 0.30; unanimous pairs 0.5%; split 60/40 or closer 40.4%
- Per-persona accuracy (single votes, both orders): min 0.463, median 0.527, max 0.544
- Accuracy on significant pairs (n=440): 0.561
- vs claude-haiku-5-5 zero_shot (n=1543): persona_sim 0.532 vs 0.552; only-sim-right 255, only-ref-right 285; exact McNemar p = 0.212
- vs claude-fable-5-2 few_shot (n=1543): persona_sim 0.532 vs 0.627; only-sim-right 260, only-ref-right 406; exact McNemar p = 1.7e-08

| persona | accuracy |
|---|---|
| a 28-year-old marketing coordinator in New York City, liberal, follows pop culture, femini | 0.544 |
| a 19-year-old college student in Texas studying nursing, moderate politics, mostly scrolls | 0.544 |
| a 22-year-old recent graduate looking for work in Atlanta, progressive, interested in race | 0.542 |
| a 24-year-old barista and aspiring musician in Portland, Oregon, progressive, shares posts | 0.539 |
| a 26-year-old Army veteran in North Carolina studying engineering on the GI Bill, moderate | 0.532 |
| a 33-year-old graphic designer in Los Angeles, liberal, drawn to clever, visual and LGBTQ- | 0.532 |
| a 42-year-old high school history teacher in Chicago, liberal, interested in education, ci | 0.531 |
| a 36-year-old stay-at-home parent of two young kids in Ohio, moderate, looks for parenting | 0.530 |
| a 37-year-old environmental scientist in Colorado, liberal, follows climate, science and a | 0.528 |
| a 45-year-old social worker in Minneapolis, progressive, follows poverty, healthcare and c | 0.527 |
| a 30-year-old first-generation immigrant from Mexico working in construction in Denver, mo | 0.527 |
| a 55-year-old truck driver from rural Tennessee, conservative, checks Facebook during brea | 0.522 |
| a 63-year-old retired nurse in Florida, moderate, likes health news, grandchildren photos  | 0.516 |
| a 70-year-old retired factory worker in Michigan, moderate, reads about veterans, local ne | 0.512 |
| a 49-year-old police sergeant in Pennsylvania, conservative, reads about public safety, co | 0.511 |
| a 58-year-old church volunteer and part-time bookkeeper in Alabama, conservative, shares u | 0.505 |
| a 39-year-old ER doctor in Boston, moderate-liberal, little free time, clicks only when a  | 0.501 |
| a 47-year-old small-business owner (auto repair shop) in Arizona, conservative, cares abou | 0.495 |
| a 51-year-old accountant in suburban New Jersey, conservative-leaning, skeptical of emotio | 0.483 |
| a 31-year-old software engineer in Seattle, independent voter, skims headlines quickly and | 0.463 |
