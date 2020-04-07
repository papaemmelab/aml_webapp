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


@APP.route("/test", methods=["GET"])
def test():
    """Test Flask app is on."""
    return "Hello api.py !"


@APP.route("/", methods=["GET"])
def api():
    """Serve the main html."""
    if not MOCK_RESPONSE:
        # Run lambda function
        result = CLIENT.invoke(
            FunctionName="aml_model",
            InvocationType="RequestResponse",
            Payload=json.dumps({}),
        )
        api_response = json.loads(result["Payload"].read())

        print(api_response["time"])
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

    if api_response["statusCode"] != "200":
        print("error!!!!")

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
        print(df)
        df = df[["Row.names", "BetaZ"]]
        df = df.rename(columns={"Row.names": "comp"})
        betaZ[key] = df.to_json(orient="records")

    betaZ_1 = betaZ[".1"]
    betaZ_2 = betaZ[".2"]
    betaZ_3 = betaZ[".3"]
    betaZ_4 = betaZ[".4"]
    betaZ_5 = betaZ[".5"]

    return render_template(
        "index.html",
        patient_risk_classification=patient_risk_classification,
        patient_proposal_prob_trans=patient_proposal_prob_trans,
        data=ptA_df,
        betaZ_1=betaZ_1,
        betaZ_2=betaZ_2,
        betaZ_3=betaZ_3,
        betaZ_4=betaZ_4,
        betaZ_5=betaZ_5,
        page3="Page3_favorable.pdf",
    )


def visualize():
    # ptA = api_response['ptA_serialized']
    with open("ptA.pickle", "rb") as f:
        ptA = pickle.load(f)

    df = pd.read_json(ptA, orient="columns")

    fig = create_plot(df)

    output = io.BytesIO()
    FigureCanvasAgg(fig).print_png(output)

    return Response(output.getvalue(), mimetype="image/png")


def create_plot(df):
    fig = plt.figure()
    for i in range(2, 7):
        v = df[df.columns[1:i]].aggregate(sum, axis=1)
        plt.plot(df["time"], v)
    plt.xlim(0, 10)
    plt.ylim(0, 1)

    return fig


if __name__ == "__main__":
    APP.run()
