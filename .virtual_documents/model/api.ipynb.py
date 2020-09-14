import sys
sys.path.append("/Users/zhouy1/repos/aml_webapp/api")

from api import *


import os
import boto3
import json
import pandas as pd
import time
from os.path import join

AWS_ACCESS_KEY_ID = "AKIAZFRMFVW4RS224K7P"
AWS_SECRET_ACCESS_KEY = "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"

CLIENT = boto3.client(
    "lambda",
    region_name="us-east-1",
    aws_access_key_id=AWS_ACCESS_KEY_ID,
    aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
)

DATA_DIR = "https://aml-app.s3.amazonaws.com/static/data"
MOCK_DIR = join(DATA_DIR, "mock_response")
PROPOSAL_CACHE_DIR = join(DATA_DIR, "proposal")
ELN_CACHE_DIR = join(DATA_DIR, "eln")
COMP_CACHE_DIR = join(DATA_DIR, "comp")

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


def predict_outcome(data=None):
    """Run model in lamdba."""
    s = time.time()
    if MOCK_RESPONSE:
        # Fake Computed Data
        NEW_classification = "intermediate"
        ptA_diagnosis = pd.read_csv(join(MOCK_DIR, "mock_ptA_diagnosis.csv"))
        ptA_CR = pd.read_csv(join(MOCK_DIR, "mock_ptA_CR.csv"))
        betaZ = {
            ".1": pd.read_csv(join(MOCK_DIR, "betaZ.1.tsv"), sep="\t").to_dict(),
            ".2": pd.read_csv(join(MOCK_DIR, "betaZ.2.tsv"), sep="\t").to_dict(),
            ".3": pd.read_csv(join(MOCK_DIR, "betaZ.3.tsv"), sep="\t").to_dict(),
            ".4": pd.read_csv(join(MOCK_DIR, "betaZ.4.tsv"), sep="\t").to_dict(),
            ".5": pd.read_csv(join(MOCK_DIR, "betaZ.5.tsv"), sep="\t").to_dict(),
        }
        components = ["NPM1", "ITD"]
        principle_component = "NPM1_ITD"
        t = []
    else:
        # Get Computed Data from lambda
        result = CLIENT.invoke(
            FunctionName="aml_model",
            InvocationType="RequestResponse",
            Payload=json.dumps(data),
        )
        response = json.loads(result["Payload"].read())

        NEW_classification = response["NEW_classification"]
        ptA_diagnosis = pd.DataFrame(json.loads(response["ptA_diagnosis_serialized"]))
        ptA_CR = pd.DataFrame(json.loads(response["ptA_CR_serialized"]))
        betaZ = json.loads(response["coefficients_list_serialized"])
        components = json.loads(response["components"])
        principle_component = response["principle_component"]
        t = response['time']
    print("1", time.time()-s)

    # Average patient
    s = time.time()
    average_NEW_ptA_diagnosis = pd.read_csv(
        join(PROPOSAL_CACHE_DIR, f"NEW_{NEW_classification}_diagnosis.csv")
    )
    average_NEW_ptA_CR = pd.read_csv(
        join(PROPOSAL_CACHE_DIR, f"NEW_{NEW_classification}_CR.csv")
    )
    print("2", time.time()-s)

    # Average patient by principle components
    s = time.time()
    average_comp_ptA_diagnosis = pd.read_csv(
        join(
            COMP_CACHE_DIR, f"{principle_component.replace('_ITD','ITD')}_diagnosis.csv"
        )
    )
    average_comp_ptA_CR = pd.read_csv(
        join(COMP_CACHE_DIR, f"{principle_component.replace('_ITD','ITD')}_CR.csv")
    )

    ptA_diagnosis = rename_states(ptA_diagnosis)
    ptA_CR = rename_states(ptA_CR)
    average_NEW_ptA_diagnosis = rename_states(average_NEW_ptA_diagnosis)
    average_NEW_ptA_CR = rename_states(average_NEW_ptA_CR)
    print("3", time.time()-s)
    
    # BetaZ plots
    s = time.time()
    for key, value in betaZ.items():
        df = pd.DataFrame(value)
        df = df[["Row.names", "BetaZ"]]
        df = df.rename(columns={"Row.names": "comp"})
        betaZ[key] = json.loads(df.to_json(orient="records"))
    print("4", time.time()-s)

    # Components
    if components[0] == "no_events":
        summary_title = "This patient with no component"
    else:
        summary_title = "This patient with components: " + ", ".join(components)

    return {
        "NEW_classification": NEW_classification,
        "average_ptA_diagnosis": average_NEW_ptA_diagnosis,
        "average_ptA_CR": average_NEW_ptA_CR,
        "ptA_diagnosis": ptA_diagnosis,
        "ptA_CR": ptA_CR,
        "summary_title": summary_title,
        "betaZ": betaZ,
        "components": components,
        "principle_component": principle_component,
        'time': t
    }


data = {
    "patient_input_data":{
        "age": "30",
        "gender": "male"
    }
}
data = {"patient_input_data": {}}
MOCK_RESPONSE = False

s = time.time()
a = predict_outcome(data=data)
print("total", time.time()-s)


a['time']



