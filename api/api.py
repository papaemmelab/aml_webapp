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

from api.utils import MUTATION_DICT  # pylint: disable=no-name-in-module, import-error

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
TEMPLATES_DIR = join(ROOT_DIR, "templates")

MOCK_DATA = {
    'data': {
        'gender': 'male',
        'age': '100',
        'secondary': '1',
        'ahd': '1',
        'wbc': '3',
        'plt': '3',
        'bm_blasts': '3',
        'hb': '3',
        'perf_status': '0',
        'ATRX': 1,
        'del_3': 1,
        'del_7': 1
    }
}

def predict_outcome(data=None):
    """Run model in lamdba."""
    # MOCK_RESPONSE=False
    if not MOCK_RESPONSE:
        print(f"json.dumps(data)={json.dumps(data)}")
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
            join(TEMPLATES_DIR, "ptA_average_intermediate.csv")
        ).to_json(orient="columns")
        api_response["coefficients_list_serialized"] = json.dumps(
            {
                ".1": pd.read_csv(
                    join(TEMPLATES_DIR, "betaZ.1.tsv"), sep="\t"
                ).to_dict(),
                ".2": pd.read_csv(
                    join(TEMPLATES_DIR, "betaZ.2.tsv"), sep="\t"
                ).to_dict(),
                ".3": pd.read_csv(
                    join(TEMPLATES_DIR, "betaZ.3.tsv"), sep="\t"
                ).to_dict(),
                ".4": pd.read_csv(
                    join(TEMPLATES_DIR, "betaZ.4.tsv"), sep="\t"
                ).to_dict(),
                ".5": pd.read_csv(
                    join(TEMPLATES_DIR, "betaZ.5.tsv"), sep="\t"
                ).to_dict(),
            }
        )

    # part1 this patient
    ptA_serialized = api_response["ptA_serialized"]
    ptA_df = pd.read_json(ptA_serialized, orient="columns")
    ptA_df = ptA_df.to_json(orient="records")

    # part1 average patient
    patient_risk_classification = api_response["patient_risk_classification"]
    if patient_risk_classification == "favorable":
        patient_proposal_prob_trans = pd.read_csv(
            join(TEMPLATES_DIR, "ptA_average_favorable.csv")
        )
    elif patient_risk_classification == "intermediate":
        patient_proposal_prob_trans = pd.read_csv(
            join(TEMPLATES_DIR, "ptA_average_intermediate.csv")
        )
    elif patient_risk_classification == "adverse":
        patient_proposal_prob_trans = pd.read_csv(
            join(TEMPLATES_DIR, "ptA_average_adverse.csv")
        )
    patient_proposal_prob_trans = patient_proposal_prob_trans.to_json(orient="records")

    # betaZ plots
    betaZ = json.loads(api_response["coefficients_list_serialized"])
    for key, value in betaZ.items():
        df = pd.DataFrame(value)
        df = df[["Row.names", "BetaZ"]]
        df = df.rename(columns={"Row.names": "comp"})
        betaZ[key] = df.to_json(orient="records")

    betaZ_1 = betaZ[".1"]
    betaZ_2 = betaZ[".2"]
    betaZ_3 = betaZ[".3"]
    betaZ_4 = betaZ[".4"]
    betaZ_5 = betaZ[".5"]

    return \
    {
        "patient_risk_classification":patient_risk_classification,
        "patient_proposal_prob_trans":patient_proposal_prob_trans,
        "data":ptA_df,
        "betaZ_1":betaZ_1,
        "betaZ_2":betaZ_2,
        "betaZ_3":betaZ_3,
        "betaZ_4":betaZ_4,
        "betaZ_5":betaZ_5,
    }


@APP.route("/api/v1/predict", methods=["POST"])
def predict():
    """Run computation on patient data submission."""
    data = json.loads(request.data)
    
    api_response = predict_outcome(data=MOCK_DATA)
    return json.dumps(api_response)


@APP.route("/", methods=["GET"])
def index():
    """Serve the main html."""
    return render_template("index.html", mutations=MUTATION_DICT)
    # api_response = predict_outcome(MOCK_DATA)



if __name__ == "__main__":
    APP.run()
