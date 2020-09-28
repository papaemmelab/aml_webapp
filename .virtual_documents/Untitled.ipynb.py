import pandas as pd


paths = {
    "ELN_adverse_CR": "s3/static/data/eln/eln_2017_adverse_CR.csv",
    "ELN_adverse_diagnosis": "s3/static/data/eln/eln_2017_adverse_diagnosis.csv",
    "ELN_favorable_CR": "s3/static/data/eln/eln_2017_favorable_CR.csv",
    "ELN_favorable_diagnosis": "s3/static/data/eln/eln_2017_favorable_diagnosis.csv",
    "ELN_intermediate_CR": "s3/static/data/eln/eln_2017_intermediate_CR.csv",
    "ELN_intermediate_diagnosis": "s3/static/data/eln/eln_2017_intermediate_diagnosis.csv",
    "NEW_adverse_CR": "s3/static/data/proposal/NEW_adverse_CR.csv",
    "NEW_adverse_diagnosis": "s3/static/data/proposal/NEW_adverse_diagnosis.csv",
    "NEW_favorable_CR": "s3/static/data/proposal/NEW_favorable_CR.csv",
    "NEW_favorable_diagnosis": "s3/static/data/proposal/NEW_favorable_diagnosis.csv",
    "NEW_intermediate_CR": "s3/static/data/proposal/NEW_intermediate_CR.csv",
    "NEW_intermediate_diagnosis": "s3/static/data/proposal/NEW_intermediate_diagnosis.csv",
}

def rename_states(df):
    PSTATE_MAP = {
        "pstate1": "Alive",
        "pstate2": "Alive in CR",
        "pstate3": "Alive in Relapse",
        "pstate4": "Death in CR",
        "pstate5": "Death in Relapse",
        "pstate6": "Death without CR",
    }
    return json.loads(df.rename(PSTATE_MAP, axis='columns').to_json(orient="records"))


dfs = {}
for k,v in paths.items():
    dfs[k] = rename_states(pd.read_csv(v))


with open("s3/static/data/average.json", 'w') as f:
    json.dump(dfs, f)




