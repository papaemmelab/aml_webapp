"""Flask Api."""
import codecs
import io
import json
import os
import pickle
from os.path import abspath, dirname, join
from random import choice

import boto3
import flask
import matplotlib.pyplot as plt
import pandas as pd
from dotenv import load_dotenv
from flask_cors import CORS, cross_origin
from flask_s3 import FlaskS3
from flask import Response, jsonify, render_template, request
from matplotlib.backends.backend_agg import FigureCanvasAgg

# if running on AWS Lambda
if os.environ.get("AWS_REGION"):
    from utils import (  # pylint: disable=no-name-in-module, import-error
        MUTATION_LIST,
        PSTATE_MAP,
        rename_states,
        eln_2017_classification,
    )

    AWS_ACCESS_KEY_ID = os.environ["ACCESS_KEY"]
    AWS_SECRET_ACCESS_KEY = os.environ["SECRET_ACCESS"]

# if running locally
else:
    from .utils import (  # pylint: disable=no-name-in-module, import-error
        MUTATION_LIST,
        PSTATE_MAP,
        rename_states,
        eln_2017_classification,
    )

    AWS_ACCESS_KEY_ID = os.environ["AWS_ACCESS_KEY_ID"]
    AWS_SECRET_ACCESS_KEY = os.environ["AWS_SECRET_ACCESS_KEY"]

APP = flask.Flask(__name__)
APP.config["DEBUG"] = True
# APP.config['SECRET_KEY'] = 'the quick brown fox jumps over the lazy   dog'
# APP.config['CORS_HEADERS'] = 'Content-Type'

# cors = CORS(
#     APP,
#     resources={r"/api/v1/*": {"origins": "*"}},
#         # "http://localhost/*",
#         # "http://aml.ngrok.io/*",
#         # "https://aml.ngrok.io/*",
#         # "http://965630057a5b.ngrok.io/*"
#     # ]}},
#     headers="Content-Type"
# )
# logging.getLogger('flask_cors').level = logging.DEBUG

APP.config["FLASKS3_BUCKET_NAME"] = "aml-app"
s3 = FlaskS3(APP)
s3.init_app(APP)


CLIENT = boto3.client(
    "lambda",
    region_name="us-east-1",
    aws_access_key_id=AWS_ACCESS_KEY_ID,
    aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
)

MOCK_RESPONSE = os.environ.get("MOCK_RESPONSE", True)
DATA_DIR = "https://aml-app.s3.amazonaws.com/static/data"
MOCK_DIR = join(DATA_DIR, "mock_response")
PROPOSAL_CACHE_DIR = join(DATA_DIR, "proposal")
ELN_CACHE_DIR = join(DATA_DIR, "eln")
COMP_CACHE_DIR = join(DATA_DIR, "comp")

MOCK_DATA = {
    "age": "80",
    "bm_blasts": "80",
    "t_7_8": "1",
    "MLL": "1",
    "ITD": "1",
    "NPM1": "1",
}

MOCK_RESPONSE = False


def predict_outcome(data=None, full_model=True):
    if full_model:
        return run_full_model(data)
    else:
        return run_half_model(data)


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
            FunctionName="aml_model",
            InvocationType="RequestResponse",
            Payload=json.dumps(data),
        )
        response = json.loads(result["Payload"].read())

        NEW_classification = response["NEW_classification"]
        principle_component = response["principle_component"]

    # Average patient
    average_NEW_ptA_diagnosis = pd.read_csv(
        join(PROPOSAL_CACHE_DIR, f"NEW_{NEW_classification}_diagnosis.csv")
    )
    average_NEW_ptA_CR = pd.read_csv(
        join(PROPOSAL_CACHE_DIR, f"NEW_{NEW_classification}_CR.csv")
    )

    # Average patient by principle components
    average_comp_ptA_diagnosis = pd.read_csv(
        join(
            COMP_CACHE_DIR, f"{principle_component.replace('_ITD','ITD')}_diagnosis.csv"
        )
    )
    average_comp_ptA_CR = pd.read_csv(
        join(COMP_CACHE_DIR, f"{principle_component.replace('_ITD','ITD')}_CR.csv")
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
    else:
        # Get Computed Data from lambda
        result = CLIENT.invoke(
            FunctionName="aml_model",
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

    # Average patient
    average_NEW_ptA_diagnosis = pd.read_csv(
        join(PROPOSAL_CACHE_DIR, f"NEW_{NEW_classification}_diagnosis.csv")
    )
    average_NEW_ptA_CR = pd.read_csv(
        join(PROPOSAL_CACHE_DIR, f"NEW_{NEW_classification}_CR.csv")
    )

    # Average patient by principle components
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
        "average_ptA_diagnosis": average_NEW_ptA_diagnosis,
        "average_ptA_CR": average_NEW_ptA_CR,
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
    return predict_outcome(data={"patient_input_data": input_data})


@APP.route("/api/v1/new_classification", methods=["POST"])
@cross_origin()
def new_classification():
    """Run computation on patient data submission."""
    if MOCK_RESPONSE:
        input_data = MOCK_DATA
    else:
        input_data = json.loads(request.data)
    return predict_outcome(data={"patient_input_data": input_data}, full_model=False)


@APP.route("/api/v1/cohort", methods=["GET"])
@cross_origin()
def cohort():
    """
    Return cohort clinical variables' values.

    ie: white cell count, platelet count, bone marrow blasts, hemoglobin, age.
    """
    cohort_tsv = join(DATA_DIR, "cohort.tsv")
    cohort_df = pd.read_csv(cohort_tsv, sep="\t")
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
    df = pd.DataFrame(columns=column_names + ["eln_2017"])
    df = df.append(pd.Series(name="patient"))

    for mutation, value in input_data.items():
        df.loc["patient", mutation] = value

    ELN_classification = eln_2017_classification(df)[0]

    # get cached df
    average_ELN_ptA_diagnosis = pd.read_csv(
        join(ELN_CACHE_DIR, f"eln_2017_{ELN_classification}_diagnosis.csv")
    )
    average_ELN_ptA_CR = pd.read_csv(
        join(ELN_CACHE_DIR, f"eln_2017_{ELN_classification}_CR.csv")
    )

    # change column names
    average_ELN_ptA_diagnosis = rename_states(average_ELN_ptA_diagnosis)
    average_ELN_ptA_CR = rename_states(average_ELN_ptA_CR)

    return {
        "eln_classification": ELN_classification,
        "average_ptA_diagnosis": average_ELN_ptA_diagnosis,
        "average_ptA_CR": average_ELN_ptA_CR,
    }


@APP.route("/api/v1/average_ELN", methods=["GET"])
@cross_origin()
def average_ELN():
    # 6 cached ELN dataframes
    ELN_favorable_diagnosis = pd.read_csv(
        join(ELN_CACHE_DIR, f"eln_2017_favorable_diagnosis.csv")
    )
    ELN_favorable_CR = pd.read_csv(join(ELN_CACHE_DIR, f"eln_2017_favorable_CR.csv"))
    ELN_intermediate_diagnosis = pd.read_csv(
        join(ELN_CACHE_DIR, f"eln_2017_intermediate_diagnosis.csv")
    )
    ELN_intermediate_CR = pd.read_csv(
        join(ELN_CACHE_DIR, f"eln_2017_intermediate_CR.csv")
    )
    ELN_adverse_diagnosis = pd.read_csv(
        join(ELN_CACHE_DIR, f"eln_2017_adverse_diagnosis.csv")
    )
    ELN_adverse_CR = pd.read_csv(join(ELN_CACHE_DIR, f"eln_2017_adverse_CR.csv"))

    ELN_favorable_diagnosis = rename_states(ELN_favorable_diagnosis)
    ELN_favorable_CR = rename_states(ELN_favorable_CR)
    ELN_intermediate_diagnosis = rename_states(ELN_intermediate_diagnosis)
    ELN_intermediate_CR = rename_states(ELN_intermediate_CR)
    ELN_adverse_diagnosis = rename_states(ELN_adverse_diagnosis)
    ELN_adverse_CR = rename_states(ELN_adverse_CR)

    return {
        "ELN_favorable_diagnosis": ELN_favorable_diagnosis,
        # "ELN_favorable_CR": ELN_favorable_CR,
        # "ELN_intermediate_diagnosis": ELN_intermediate_diagnosis,
        # "ELN_intermediate_CR": ELN_intermediate_CR,
        # "ELN_adverse_diagnosis": ELN_adverse_diagnosis,
        # "ELN_adverse_CR": ELN_adverse_CR,
    }


@APP.route("/api/v1/average_PROPOSAL", methods=["GET"])
@cross_origin()
def average_PROPOSAL():
    # 6 cached NEW dataframes
    NEW_favorable_diagnosis = pd.read_csv(
        join(PROPOSAL_CACHE_DIR, f"NEW_favorable_diagnosis.csv")
    )
    NEW_favorable_CR = pd.read_csv(join(PROPOSAL_CACHE_DIR, f"NEW_favorable_CR.csv"))
    NEW_intermediate_diagnosis = pd.read_csv(
        join(PROPOSAL_CACHE_DIR, f"NEW_intermediate_diagnosis.csv")
    )
    NEW_intermediate_CR = pd.read_csv(
        join(PROPOSAL_CACHE_DIR, f"NEW_intermediate_CR.csv")
    )
    NEW_adverse_diagnosis = pd.read_csv(
        join(PROPOSAL_CACHE_DIR, f"NEW_adverse_diagnosis.csv")
    )
    NEW_adverse_CR = pd.read_csv(join(PROPOSAL_CACHE_DIR, f"NEW_adverse_CR.csv"))

    NEW_favorable_diagnosis = rename_states(NEW_favorable_diagnosis)
    NEW_favorable_CR = rename_states(NEW_favorable_CR)
    NEW_intermediate_diagnosis = rename_states(NEW_intermediate_diagnosis)
    NEW_intermediate_CR = rename_states(NEW_intermediate_CR)
    NEW_adverse_diagnosis = rename_states(NEW_adverse_diagnosis)
    NEW_adverse_CR = rename_states(NEW_adverse_CR)

    return {
        "NEW_favorable_diagnosis": NEW_favorable_diagnosis,
        "NEW_favorable_CR": NEW_favorable_CR,
        "NEW_intermediate_diagnosis": NEW_intermediate_diagnosis,
        "NEW_intermediate_CR": NEW_intermediate_CR,
        "NEW_adverse_diagnosis": NEW_adverse_diagnosis,
        "NEW_adverse_CR": NEW_adverse_CR,
    }


@APP.route("/", methods=["GET"])
def index():
    """Serve the main html."""
    return render_template("index.html")


if __name__ == "__main__":
    APP.run()
