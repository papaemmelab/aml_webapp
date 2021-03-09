# Models Update

To update the cohort the following files and components need to be updated:

- [X] Forests Plots in repo
- [X] Numbers in Cohort Web
- [X] Numbers in BetaZ plots
- [X] Cohort Distribution Caches in S3
- [] BetaZ component cache
- [] ITD shift in Notebook. Only for NPM1 cases.
- [] Other notebook improvements.
- [] Pretrained Saved Models.
    - [] 64 cached models: 16 classes * 2 Diagnostic/CR * 2 ITD/non-ITD
    - [x] 12 cached average proposal models: 2* New/ELN * 3 classifications * 2 Diagnostic/CR
        - [x] Generate merged  `average.json` and sync to S3
