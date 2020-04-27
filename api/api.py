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
from flask import Response, jsonify, render_template, request
from matplotlib.backends.backend_agg import FigureCanvasAgg

from .utils import MUTATION_DICT, MUTATION_LIST, PSTATE_MAP, eln_2017_classification # pylint: disable=no-name-in-module, import-error

from flask_s3 import FlaskS3

APP = flask.Flask(__name__)
APP.config["DEBUG"] = True

APP.config['FLASKS3_BUCKET_NAME'] = 'aml-app'
s3 = FlaskS3(APP)
s3.init_app(APP)

CLIENT = boto3.client(
    "lambda",
    region_name="us-east-1",
    aws_access_key_id=os.environ["AWS_ACCESS_KEY_ID"],
    aws_secret_access_key=os.environ["AWS_SECRET_ACCESS_KEY"],
)

MOCK_RESPONSE = os.environ.get("MOCK_RESPONSE", True)
DATA_DIR = "https://aml-app.s3.amazonaws.com/static/data"
MOCK_DIR = join(DATA_DIR, "mock_response")
PROPOSAL_CACHE_DIR = join(DATA_DIR, "proposal")
ELN_CACHE_DIR = join(DATA_DIR, "eln")
COMP_CACHE_DIR = join(DATA_DIR, "comp")

TRANSITION_PNG = "https://aml-app.s3.amazonaws.com/static/transition.png"
FOREST_PLOTS = [f"https://aml-app.s3.amazonaws.com/static/forest_plot_{i}.png" for i in range(1, 6)]

MOCK_DATA = {
    "patient_input_data": {
        "age": "80",
        "bm_blasts": "80",
        "t_7_8": "1",
        "MLL": "1",
        "ITD": "1",
        "NPM1": "1",
    }
}

MOCK_RESPONSE = False

def predict_outcome(data=None):
    """Run model in lamdba."""
    if not MOCK_RESPONSE:
        # Run lambda function
        result = CLIENT.invoke(
            FunctionName="aml_model",
            InvocationType="RequestResponse",
            Payload=json.dumps(data),
        )
        api_response = json.loads(result["Payload"].read())
    else:
        # Fake Api Response
        api_response = {}
        api_response["statusCode"] = "200"
        api_response["NEW_classification"] = "intermediate"

        api_response["ptA_diagnosis_serialized"] = pd.read_csv(
            join(MOCK_DIR, "mock_ptA_diagnosis.csv")
        ).to_json(orient="columns")

        api_response["ptA_CR_serialized"] = pd.read_csv(
            join(MOCK_DIR, "mock_ptA_CR.csv")
        ).to_json(orient="columns")

        api_response["coefficients_list_serialized"] = json.dumps(
            {
                ".1": pd.read_csv(join(MOCK_DIR, "betaZ.1.tsv"), sep="\t").to_dict(),
                ".2": pd.read_csv(join(MOCK_DIR, "betaZ.2.tsv"), sep="\t").to_dict(),
                ".3": pd.read_csv(join(MOCK_DIR, "betaZ.3.tsv"), sep="\t").to_dict(),
                ".4": pd.read_csv(join(MOCK_DIR, "betaZ.4.tsv"), sep="\t").to_dict(),
                ".5": pd.read_csv(join(MOCK_DIR, "betaZ.5.tsv"), sep="\t").to_dict(),
            }
        )
        api_response["components"] = json.dumps(["NPM1", "ITD"])

    # part1 this patient
    ptA_diagnosis_serialized = api_response["ptA_diagnosis_serialized"]
    ptA_CR_serialized = api_response["ptA_CR_serialized"]

    ptA_diagnosis_df = pd.read_json(ptA_diagnosis_serialized, orient="columns")
    # ptA_diagnosis_df.to_csv("mock_ptA_diagnosis.csv", index=False)
    # if not MOCK_RESPONSE:
    ptA_diagnosis_df = ptA_diagnosis_df.rename(PSTATE_MAP, axis='columns')
    ptA_diagnosis_df = ptA_diagnosis_df.to_json(orient="records")

    ptA_CR_df = pd.read_json(ptA_CR_serialized, orient="columns")
    # ptA_CR_df.to_csv("mock_ptA_CR.csv", index=False)
    # if not MOCK_RESPONSE:
    ptA_CR_df = ptA_CR_df.rename(PSTATE_MAP, axis='columns')
    ptA_CR_df = ptA_CR_df.to_json(orient="records")

    # part1 average patient
    NEW_classification = api_response["NEW_classification"]
    if NEW_classification == "favorable":
        average_NEW_ptA_diagnosis = pd.read_csv(
            join(PROPOSAL_CACHE_DIR, "NEW_favorable_diagnosis.csv")
        )
        average_NEW_ptA_CR = pd.read_csv(
            join(PROPOSAL_CACHE_DIR, "NEW_favorable_CR.csv")
        )
    elif NEW_classification == "intermediate":
        average_NEW_ptA_diagnosis = pd.read_csv(
            join(PROPOSAL_CACHE_DIR, "NEW_intermediate_diagnosis.csv")
        )
        average_NEW_ptA_CR = pd.read_csv(
            join(PROPOSAL_CACHE_DIR, "NEW_intermediate_CR.csv")
        )
    elif NEW_classification == "adverse":
        average_NEW_ptA_diagnosis = pd.read_csv(
            join(PROPOSAL_CACHE_DIR, "NEW_adverse_diagnosis.csv")
        )
        average_NEW_ptA_CR = pd.read_csv(
            join(PROPOSAL_CACHE_DIR, "NEW_adverse_CR.csv")
        )

    average_NEW_ptA_diagnosis = average_NEW_ptA_diagnosis.rename(PSTATE_MAP, axis='columns').to_json(orient="records")
    average_NEW_ptA_CR = average_NEW_ptA_CR.rename(PSTATE_MAP, axis='columns').to_json(orient="records")

    # betaZ plots
    betaZ = json.loads(api_response["coefficients_list_serialized"])
    for key, value in betaZ.items():
        df = pd.DataFrame(value)
        df = df[["Row.names", "BetaZ"]]
        df = df.rename(columns={"Row.names": "comp"})
        betaZ[key] = df.to_json(orient="records")

    # components
    components = json.loads(api_response["components"])

    if components[0] == "no_events":
        summary_title = "This patient with no component"
    else:
        summary_title = "This patient with components: " + ', '.join(components)
    
    return {
        "NEW_classification": NEW_classification,
        "average_NEW_ptA_diagnosis": average_NEW_ptA_diagnosis,
        "average_NEW_ptA_CR": average_NEW_ptA_CR,
        "ptA_diagnosis_df": ptA_diagnosis_df,
        "ptA_CR_df": ptA_CR_df,
        "summary_title" : summary_title,
        "betaZ_1": betaZ[".1"],
        "betaZ_2": betaZ[".2"],
        "betaZ_3": betaZ[".3"],
        "betaZ_4": betaZ[".4"],
        "betaZ_5": betaZ[".5"],
    }


@APP.route("/predict", methods=["POST"])
def predict():
    """Run computation on patient data submission."""
    if MOCK_RESPONSE:
        data = MOCK_DATA
    else:
        data = json.loads(request.data)

    api_response = predict_outcome(data=data)
    return jsonify(api_response)


@APP.route("/cohort", methods=["POST"])
def cohort():
    """
    Returns cohort clinical variables' values.
    (white cell count, platelet count, bone marrow blasts, hemoglobin, age)
    """
    if MOCK_RESPONSE:
        data = MOCK_DATA
    else:
        data = json.loads(request.data)
    
    cohort_tsv = join(DATA_DIR, "cohort.tsv")
    cohort_df = pd.read_csv(cohort_tsv, sep='\t')
    cohort_df = cohort_df.to_json(orient="records")

    return jsonify({'patient_input_data': data['patient_input_data'], "cohort_df": cohort_df})


@APP.route("/eln_classification", methods=["POST"])
def eln_classification():
    if MOCK_RESPONSE:
        data = MOCK_DATA
    else:
        data = json.loads(request.data)

    patient_input_data = data['patient_input_data']

    column_names = [i['name'] for i in MUTATION_LIST]
    df = pd.DataFrame(columns = column_names + ['eln_2017'])
    df = df.append(pd.Series(name='patient'))
    for mutation, value in patient_input_data.items():
        df.loc['patient', mutation] = value

    eln_classification = eln_2017_classification(df)[0]

    return jsonify(eln_classification)


@APP.route("/", methods=["GET"])
def index():
    """Serve the main html."""
    return render_template(
        "html/index.html",
        mutations=MUTATION_DICT,
        transition_png=TRANSITION_PNG,
        forest_plots=FOREST_PLOTS
    )


if __name__ == "__main__":
    APP.run()
