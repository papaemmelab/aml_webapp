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

from api.utils import MUTATION_DICT, MUTATION_LIST, eln_2017_classification  # pylint: disable=no-name-in-module, import-error

load_dotenv()

APP = flask.Flask(__name__)
APP.config["DEBUG"] = True

CLIENT = boto3.client(
    "lambda",
    region_name="us-east-1",
    aws_access_key_id=os.environ["AWS_ACCESS_KEY_ID"],
    aws_secret_access_key=os.environ["AWS_SECRET_ACCESS_KEY"],
)
MOCK_RESPONSE = os.environ.get("MOCK_RESPONSE", True)
ROOT_DIR = dirname(abspath(__file__))
DATA_DIR = join(ROOT_DIR, "data")
TRANSITION_PNG = "/static/transition.png"
FOREST_PLOTS = [f"/static/forest_plot_{i}.png" for i in range(1, 6)]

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


def predict_outcome(data=None):
    """Run model in lamdba."""
    MOCK_RESPONSE=False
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
        api_response["patient_risk_classification"] = "intermediate"
        api_response["ptA_serialized"] = pd.read_csv(
            join(DATA_DIR, "ptA_average_favorable.csv")
        ).to_json(orient="columns")
        api_response["coefficients_list_serialized"] = json.dumps(
            {
                ".1": pd.read_csv(join(DATA_DIR, "betaZ.1.tsv"), sep="\t").to_dict(),
                ".2": pd.read_csv(join(DATA_DIR, "betaZ.2.tsv"), sep="\t").to_dict(),
                ".3": pd.read_csv(join(DATA_DIR, "betaZ.3.tsv"), sep="\t").to_dict(),
                ".4": pd.read_csv(join(DATA_DIR, "betaZ.4.tsv"), sep="\t").to_dict(),
                ".5": pd.read_csv(join(DATA_DIR, "betaZ.5.tsv"), sep="\t").to_dict(),
            }
        )
        api_response["components"] = ["NPM1", "ITD"]

    # part1 this patient
    ptA_serialized = api_response["ptA_serialized"]
    ptA_df = pd.read_json(ptA_serialized, orient="columns")
    if not MOCK_RESPONSE:
        ptA_df = ptA_df.rename(
            {
                "pstate1": "Alive",
                "pstate2": "Alive in CR",
                "pstate3": "Alive in Relapse",
                "pstate4": "Death in CR",
                "pstate5": "Death in Relapse",
                "pstate6": "Death without CR",
            },
            axis='columns'
        )
    ptA_df = ptA_df.to_json(orient="records")

    # part1 average patient
    patient_risk_classification = api_response["patient_risk_classification"]
    if patient_risk_classification == "favorable":
        patient_proposal_prob_trans = pd.read_csv(
            join(DATA_DIR, "ptA_average_favorable.csv")
        )
    elif patient_risk_classification == "intermediate":
        patient_proposal_prob_trans = pd.read_csv(
            join(DATA_DIR, "ptA_average_intermediate.csv")
        )
    elif patient_risk_classification == "adverse":
        patient_proposal_prob_trans = pd.read_csv(
            join(DATA_DIR, "ptA_average_adverse.csv")
        )
    patient_proposal_prob_trans = patient_proposal_prob_trans.to_json(orient="records")

    # betaZ plots
    betaZ = json.loads(api_response["coefficients_list_serialized"])
    for key, value in betaZ.items():
        df = pd.DataFrame(value)
        df = df[["Row.names", "BetaZ"]]
        df = df.rename(columns={"Row.names": "comp"})
        betaZ[key] = df.to_json(orient="records")

    # components
    components = api_response["components"]

    summary_title = "This patient with components: " + ', '.join(components)
    print(f"summary title= {summary_title}")
    
    return {
        "patient_risk_classification": patient_risk_classification,
        "patient_proposal_prob_trans": patient_proposal_prob_trans,
        "data": ptA_df,
        "summary_title" : summary_title,
        "betaZ_1": betaZ[".1"],
        "betaZ_2": betaZ[".2"],
        "betaZ_3": betaZ[".3"],
        "betaZ_4": betaZ[".4"],
        "betaZ_5": betaZ[".5"],
    }


@APP.route("/api/v1/predict", methods=["POST"])
def predict():
    """Run computation on patient data submission."""
    # if MOCK_RESPONSE:
    #     data = MOCK_DATA
    # else:
    #     data = json.loads(request.data)
    data = MOCK_DATA
    api_response = predict_outcome(data=data)
    return jsonify(api_response)


@APP.route("/api/v1/cohort", methods=["POST"])
def cohort():
    """
    Returns cohort clinical variables' values.
    (white cell count, platelet count, bone marrow blasts, hemoglobin, age)
    """
    cohort_tsv = join(DATA_DIR, "cohort.tsv")
    cohort_df = pd.read_csv(cohort_tsv, sep='\t')
    cohort_df = cohort_df.to_json(orient="records")

    return cohort_df


@APP.route("/api/v1/eln_classification", methods=["POST"])
def eln_classification():
    data = MOCK_DATA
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
