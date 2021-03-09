# Models Update

To update the cohort the following files and components need to be updated:

- [X] Forests Plots in repo. Use transition tsvs.
- [X] Numbers in Cohort Web.
- [X] Numbers in BetaZ plots. Use notebook matrix.
- [X] Cohort Distribution Caches in S3. Recreate json cache - 3201 patients
- [ ] BetaZ component cache
- [X] ITD shift in Notebook. Only for NPM1 cases.
    - [X] `code/classify_components.R`
    - [X] Order change in trisomies comp order.
- [ ] Other notebook improvements.
    - [X] Proper R formatter
- [ ] Pretrained Saved Models.
    - [ ] 64 cached models: 16 classes * 2 Diagnostic/CR * 2 ITD/non-ITD
    - [x] 12 cached average proposal models: 2* New/ELN * 3 classifications * 2 Diagnostic/CR
        - [x] Recreate merged  `average.json` and sync to S3. - 3471 -> 2719 datapoints per dataframe
- [] Regenerate Cached Dataframes
    - [X] `data/cfull.rds` - It didn't change
    - [X] `data/msdata.rds` - It changed
    - [X] `data/df_cardiff_personnalization.tsv` - Some rows changed classification
    - [X] `data/df_nejm_personnalization.tsv` - Some rows changed classification
    - [ ] `data/coef_data.csv`
    - [X] Add `./data/list_intensively_treated.rds` - Whitelist to select patients
