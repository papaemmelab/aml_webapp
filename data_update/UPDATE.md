
## Code to Update Calculator Caches

To Update use the python notebook `data_update/UpdateData.ipyb`.

The following lines need to be added to the R notebook to export main caches:

```R
# For handler.R
saveRDS(cfull, file = "cfull.rds")
saveRDS(msdata, file = "msdata.rds")

# S3 cache and average.json
write.csv(ptA_eln_favorable[[1]], 'data/ptA_eln_favorable.csv')
write.csv(ptA_eln_intermediate[[1]], 'data/ptA_eln_intermediate.csv')
write.csv(ptA_eln_adverse[[1]], 'data/ptA_eln_adverse.csv')
write.csv(ptA_proposal_favorable[[1]], 'data/ptA_new_favorable.csv')
write.csv(ptA_proposal_intermediate[[1]], 'data/ptA_new_intermediate.csv')
write.csv(ptA_proposal_adverse[[1]], 'data/ptA_new_adverse.csv')

# S3 cache components
write.csv(ptA_full_component_t_15_17[[1]], "components/t_15_17.csv")
write.csv(ptA_full_component_t_15_17_ITD[[1]], "components/t_15_17_ITD.csv")
write.csv(ptA_full_component_inv_16[[1]], "components/inv_16.csv")
write.csv(ptA_full_component_inv_16_ITD[[1]], "components/inv_16_ITD.csv")
write.csv(ptA_full_component_t_8_21[[1]], "components/t_8_21.csv")
write.csv(ptA_full_component_t_8_21_ITD[[1]], "components/t_8_21_ITD.csv")
write.csv(ptA_full_component_t_11[[1]], "components/t_11.csv")
write.csv(ptA_full_component_t_11_ITD[[1]], "components/t_11_ITD.csv")
write.csv(ptA_full_component_t_6_9[[1]], "components/t_6_9.csv")
write.csv(ptA_full_component_t_6_9_ITD[[1]], "components/t_6_9_ITD.csv")
write.csv(ptA_full_component_inv_3[[1]], "components/inv_3.csv")
write.csv(ptA_full_component_inv_3_ITD[[1]], "components/inv_3_ITD.csv")
write.csv(ptA_full_component_Trisomies[[1]], "components/Trisomies.csv")
write.csv(ptA_full_component_Trisomies_ITD[[1]], "components/Trisomies_ITD.csv")
write.csv(ptA_full_component_TP53_complex[[1]], "components/TP53_complex.csv")
write.csv(ptA_full_component_TP53_complex_ITD[[1]], "components/TP53_complex_ITD.csv")
write.csv(ptA_full_component_NPM1[[1]], "components/NPM1.csv")
write.csv(ptA_full_component_NPM1_ITD[[1]], "components/NPM1_ITD.csv")
write.csv(ptA_full_component_CEBPA_bi[[1]], "components/CEBPA_bi.csv")
write.csv(ptA_full_component_CEBPA_bi_ITD[[1]], "components/CEBPA_bi_ITD.csv")
write.csv(ptA_full_component_DNMT3A_IDH1_2[[1]], "components/DNMT3A_IDH1_2.csv")
write.csv(ptA_full_component_DNMT3A_IDH1_2_ITD[[1]], "components/DNMT3A_IDH1_2_ITD.csv")
write.csv(ptA_full_component_WT1[[1]], "components/WT1.csv")
write.csv(ptA_full_component_WT1_ITD[[1]], "components/WT1_ITD.csv")
write.csv(ptA_full_component_sAML2[[1]], "components/sAML2.csv")
write.csv(ptA_full_component_sAML2_ITD[[1]], "components/sAML2_ITD.csv")
write.csv(ptA_full_component_sAML1[[1]], "components/sAML1.csv")
write.csv(ptA_full_component_sAML1_ITD[[1]], "components/sAML1_ITD.csv")
write.csv(ptA_full_component_mNOS[[1]], "components/mNOS.csv")
write.csv(ptA_full_component_mNOS_ITD[[1]], "components/mNOS_ITD.csv")
write.csv(ptA_full_component_no_events[[1]], "components/no_events.csv")
write.csv(ptA_full_component_no_events_ITD[[1]], "components/no_events_ITD.csv")

# For handler.R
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
- [X] Pretrained Saved Models.
    - [X] 64 cached models: 16 classes * 2 Diagnostic/CR * 2 ITD/non-ITD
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

## Other improvements
- Display error message when quick_predict or predict fails.

## Pending Questions.
- What is this file `skiprows.csv` and how do I update it?

## Update Components in Production
- [X] Resync S3 cached files
- [X] Deploy new version of front
- [X] Deploy new version the R classificator to lambda
- [ ] Deploy new version of the python api to lambda

## Pending
- [ ] Elastic/Redis Chache
- [ ] AWS Experts
- [ ] Update cBioPortal Dataset
