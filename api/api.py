"""Flask Api."""
import codecs
import json
import os
from os.path import abspath, dirname, join

import flask
import matplotlib.pyplot as plt
import pandas as pd
from dotenv import load_dotenv
from flask_cors import CORS, cross_origin
from flask_s3 import FlaskS3
from flask import Response, jsonify, render_template, request
from matplotlib.backends.backend_agg import FigureCanvasAgg
import sentry_sdk
from sentry_sdk.integrations.flask import FlaskIntegration

if os.environ.get("AWS_REGION"): # if running on AWS Lambda
    from utils import * # pylint: disable=no-name-in-module, import-error
else: # if running locally
    from .utils import * # pylint: disable=no-name-in-module, import-error


APP = flask.Flask(__name__)
APP.config["DEBUG"] = True

APP.config["FLASKS3_BUCKET_NAME"] = S3_BUCKET
s3 = FlaskS3(APP)
s3.init_app(APP)

sentry_sdk.init(
    dsn="https://00a8f69f5a414c5c98d04c264a233193@o150360.ingest.sentry.io/5575321",
    integrations=[FlaskIntegration()],
    traces_sample_rate=1.0
)

MOCK_DATA = {
    "age": "80",
    "bm_blasts": "80",
    "t_7_8": "1",
    "MLL": "1",
    "ITD": "1",
    "NPM1": "1",
}

MOCK_RESPONSE = False


def run_half_model(data=None):
    """
    Run a quick model in lamdba.

    Returns:
        NEW_classification
        average_NEW_ptA_diagnosis
        average_NEW_ptA_CR
        principle_component
    """
    if MOCK_RESPONSE:
        # Fake Computed Data
        NEW_classification = "intermediate"
        principle_component = "NPM1_ITD"
    else:
        # Get Computed Data from lambda
        data["full_model"] = "FALSE"
        result = CLIENT.invoke(
            FunctionName=MODEL_LAMBDA_FUNCTION_NAME,
            InvocationType="RequestResponse",
            Payload=json.dumps(data),
        )
        response = json.loads(result["Payload"].read())

        NEW_classification = response["NEW_classification"]
        principle_component = response["principle_component"]

    # Average patient
    average_NEW_ptA_diagnosis = pd.read_csv(
        open(
            join(PROPOSAL_CACHE_DIR, f"NEW_{NEW_classification}_diagnosis.csv") 
        ),
        skiprows=skip
    )
    average_NEW_ptA_CR = pd.read_csv(
        open(
            join(PROPOSAL_CACHE_DIR, f"NEW_{NEW_classification}_CR.csv")
        ),
        skiprows=skip
    )

    # Average patient by principle components
    average_comp_ptA_diagnosis = pd.read_csv(
        open(
            join(COMP_CACHE_DIR, f"{principle_component.replace('_ITD','ITD')}_diagnosis.csv")
        ),
        skiprows=skip
    )
    average_comp_ptA_CR = pd.read_csv(
        open(
            join(COMP_CACHE_DIR, f"{principle_component.replace('_ITD','ITD')}_CR.csv")
        ),
        skiprows=skip
    )

    average_NEW_ptA_diagnosis = rename_states(average_NEW_ptA_diagnosis)
    average_NEW_ptA_CR = rename_states(average_NEW_ptA_CR)
    average_comp_ptA_diagnosis = rename_states(average_comp_ptA_diagnosis)
    average_comp_ptA_CR = rename_states(average_comp_ptA_CR)

    return {
        "NEW_classification": NEW_classification,
        "average_ptA_diagnosis": average_NEW_ptA_diagnosis,
        "average_ptA_CR": average_NEW_ptA_CR,
        "average_comp_ptA_diagnosis": average_comp_ptA_diagnosis,
        "average_comp_ptA_CR": average_comp_ptA_CR,
        "principle_component": principle_component,
    }


def run_full_model(data=None):
    """
    Run the FULL prognosis model in lamdba.

    Returns:
        NEW_classification
        average_NEW_ptA_diagnosis
        average_NEW_ptA_CR
        ptA_diagnosis
        ptA_CR
        summary_title
        betaZ
        components
        principle_component
    """
    if MOCK_RESPONSE:
        # Fake Computed Data
        NEW_classification = "intermediate"
        ptA_diagnosis = pd.read_csv(open(join(MOCK_DIR, "mock_ptA_diagnosis.csv")))
        ptA_CR = pd.read_csv(open(join(MOCK_DIR, "mock_ptA_CR.csv")))
        betaZ = {
            ".1": pd.read_csv(open(join(MOCK_DIR, "betaZ.1.tsv")), sep="\t").to_dict(),
            ".2": pd.read_csv(open(join(MOCK_DIR, "betaZ.2.tsv")), sep="\t").to_dict(),
            ".3": pd.read_csv(open(join(MOCK_DIR, "betaZ.3.tsv")), sep="\t").to_dict(),
            ".4": pd.read_csv(open(join(MOCK_DIR, "betaZ.4.tsv")), sep="\t").to_dict(),
            ".5": pd.read_csv(open(join(MOCK_DIR, "betaZ.5.tsv")), sep="\t").to_dict(),
        }
        components = ["NPM1", "ITD"]
        principle_component = "NPM1_ITD"
    else:
        # Get Computed Data from lambda
        result = CLIENT.invoke(
            FunctionName=MODEL_LAMBDA_FUNCTION_NAME,
            InvocationType="RequestResponse",
            Payload=json.dumps(data),
        )
        response = json.loads(result["Payload"].read())

        NEW_classification = response["NEW_classification"]
        principle_component = response["principle_component"]
        ptA_diagnosis = pd.DataFrame(json.loads(response["ptA_diagnosis_serialized"]))
        ptA_CR = pd.DataFrame(json.loads(response["ptA_CR_serialized"]))
        betaZ = json.loads(response["coefficients_list_serialized"])
        components = json.loads(response["components"])

    ptA_diagnosis = rename_states(ptA_diagnosis)
    ptA_CR = rename_states(ptA_CR)
    
    # BetaZ plots
    for key, value in betaZ.items():
        df = pd.DataFrame(value)
        df = df[["Row.names", "BetaZ"]]
        df = df.rename(columns={"Row.names": "comp"})
        betaZ[key] = json.loads(df.to_json(orient="records"))

    # Components
    if components[0] == "no_events":
        summary_title = "This patient with no component"
    else:
        summary_title = "This patient with components: " + ", ".join(components)

    return {
        "NEW_classification": NEW_classification,
        "ptA_diagnosis": ptA_diagnosis,
        "ptA_CR": ptA_CR,
        "summary_title": summary_title,
        "betaZ": betaZ,
        "components": components,
        "principle_component": principle_component,
    }


@APP.route("/api/v1/predict", methods=["POST"])
@cross_origin()
def predict():
    """Run computation on patient data submission."""
    if MOCK_RESPONSE:
        input_data = MOCK_DATA
    else:
        input_data = json.loads(request.data)
    return run_full_model(data={"patient_input_data": input_data})


@APP.route("/api/v1/quick_predict", methods=["POST"])
@cross_origin()
def quick_predict():
    """Run quick computation on patient data submission."""
    if MOCK_RESPONSE:
        input_data = MOCK_DATA
    else:
        input_data = json.loads(request.data)
    return run_half_model(data={"patient_input_data": input_data})


@APP.route("/api/v1/cohort", methods=["GET"])
@cross_origin()
def cohort():
    """
    Return cohort clinical variables' values.

    ie: white cell count, platelet count, bone marrow blasts, hemoglobin, age.
    """
    cohort_tsv = join(DATA_DIR, "cohort.tsv")
    cohort_df = pd.read_csv(open(cohort_tsv), sep="\t")
    cohort = json.loads(cohort_df.to_json(orient="records"))
    return {"cohort": cohort}


@APP.route("/api/v1/eln_classification", methods=["POST"])
@cross_origin()
def eln_classification():
    if MOCK_RESPONSE:
        input_data = MOCK_DATA
    else:
        input_data = json.loads(request.data)

    column_names = [i["name"] for i in MUTATION_LIST]
    df = pd.DataFrame(
        columns=column_names + ["eln_2017"] + ["minus5", "del_5q", "minus17", "minus7"]
    )
    df = df.append(pd.Series(name="patient"))

    ELN_RENAME_MAP = {
        "del_5": ["minus5", "del_5q"],
        "del_17": ["minus17"],
        "del_7": ["minus7"]
    }
    for mutation, value in input_data.items():
        if mutation in ELN_RENAME_MAP.keys():
            for renamed_mutation in ELN_RENAME_MAP[mutation]:
                df.loc["patient", renamed_mutation] = value
        else:
            df.loc["patient", mutation] = value

    ELN_classification = eln_2017_classification(df)[0]

    # get cached df
    average_ELN_ptA_diagnosis = pd.read_csv(
        open(
            join(ELN_CACHE_DIR, f"eln_2017_{ELN_classification}_diagnosis.csv")
        ),
        skiprows=skip
    )
    average_ELN_ptA_CR = pd.read_csv(
        open(
            join(ELN_CACHE_DIR, f"eln_2017_{ELN_classification}_CR.csv")
        ),
        skiprows=skip
    )

    # change column names
    average_ELN_ptA_diagnosis = rename_states(average_ELN_ptA_diagnosis)
    average_ELN_ptA_CR = rename_states(average_ELN_ptA_CR)

    return {
        "eln_classification": ELN_classification,
        "average_ptA_diagnosis": average_ELN_ptA_diagnosis,
        "average_ptA_CR": average_ELN_ptA_CR,
    }

@APP.route("/", methods=["GET"])
def index():
    """Serve the main html."""
    return render_template("index.html")

if __name__ == "__main__":
    APP.run()
