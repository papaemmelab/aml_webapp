
## Code to Update Calculator Caches

To Update use the python notebook `data_update/UpdateData.ipyb`.

The following lines need to be added to the R notebook to export main caches:

```R
saveRDS(cfull, file = "cfull.rds")
saveRDS(msdata, file = "msdata.rds")

write.csv(ptA_eln_favorable[[1]], 'data/ptA_eln_favorable.csv')
write.csv(ptA_eln_intermediate[[1]], 'data/ptA_eln_intermediate.csv')
write.csv(ptA_eln_adverse[[1]], 'data/ptA_eln_adverse.csv')
write.csv(ptA_proposal_favorable[[1]], 'data/ptA_new_favorable.csv')
write.csv(ptA_proposal_intermediate[[1]], 'data/ptA_new_intermediate.csv')
write.csv(ptA_proposal_adverse[[1]], 'data/ptA_new_adverse.csv')

write.csv(coef_data, 'data/coef_data.csv')
```

## Models Update Tasks

With the cohort update the following files and components need to be updated:

- [X] Forests Plots in repo. Use transition tsvs.
- [X] Numbers in Cohort Web.
- [X] Numbers in BetaZ plots. Use notebook matrix.
- [X] Cohort Distribution Caches in S3. Recreate json cache - 3201 patients
- [X] BetaZ component cache - Not cached. Taken from patient calculation
- [X] ITD shift in Notebook. Only for NPM1 cases.
    - [X] `code/classify_components.R`
    - [X] Order change in trisomies comp order.
- [X] Other notebook improvements.
    - [X] Proper R formatter
- [ ] Pretrained Saved Models.
    - [ ] 64 cached models: 16 classes * 2 Diagnostic/CR * 2 ITD/non-ITD
    - [x] 12 cached average proposal models: 2* New/ELN * 3 classifications * 2 Diagnostic/CR
        - [x] Replace the 6 new and 6 proposal csvs. - 3471 -> 2719 datapoints per dataframe
        - [x] Recreate merged  `average.json` and sync to S3.
- [X] Regenerate Cached Dataframes
    - [X] `data/cfull.rds` - It didn't change
    - [X] `data/msdata.rds` - It changed
    - [X] `data/df_cardiff_personnalization.tsv` - Some rows changed classification
    - [X] `data/df_nejm_personnalization.tsv` - Some rows changed classification
    - [X] `data/coef_data.csv`
    - [X] Add `./data/list_intensively_treated.rds` - Whitelist to select patients

## Pending Questions.
- What is this file `skiprows.csv` and how do I update it?

## Update Components in Production
- [X] Resync S3 cached files
- [X] Deploy new version of front
- [X] Deploy new version of model with cached files to lambda

## Pending
- [ ] Elastic/Redis Chache
- [ ] AWS Experts
- [ ] Update cBioPortal Dataset
