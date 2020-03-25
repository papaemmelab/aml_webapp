import flask
import boto3
from random import choice
from flask import request, jsonify, render_template, Response
import json
import os
import codecs
import matplotlib.pyplot as plt
import pandas as pd
import pickle
from matplotlib.backends.backend_agg import FigureCanvasAgg
import io

app = flask.Flask(__name__)
app.config['DEBUG'] = True

client = boto3.client(
    'lambda',
    region_name="us-east-1",
    aws_access_key_id=os.environ['AWS_ACCESS_KEY_ID'],
    aws_secret_access_key=os.environ['AWS_SECRET_ACCESS_KEY']
)

@app.route('/', methods=['GET'])
def hello():
    return "Hello api.py !"

@app.route('/api/v1/test', methods=['GET', 'POST'])
def api_test():
    if request.method == 'GET':
        return render_template('aml_app.html')
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']

        payload = {"name": name, "age": age}

        # result = client.invoke(
        #     FunctionName="aml_model", # name of the lambda function
        #     InvocationType='RequestResponse',
        #     Payload=json.dumps(payload)
        # )
        # api_response = json.loads(
        #     result['Payload'].read()
        # )

        # return visualize()
        # return api_response

        return render_template('decoded.html', name=name)


def visualize():
    # ptA = api_response['ptA_serialized']
    with open("ptA.pickle", 'rb') as f:
        ptA = pickle.load(f)

    df = pd.read_json(ptA, orient='columns')

    fig = create_plot(df)

    output = io.BytesIO()
    FigureCanvasAgg(fig).print_png(output)

    return Response(output.getvalue(), mimetype="image/png")


def create_plot(df):
    fig = plt.figure()
    for i in range(2, 7):
        v = df[df.columns[1:i]].aggregate(sum, axis=1)
        plt.plot(df['time'], v)
    plt.xlim(0,10)
    plt.ylim(0,1)

    return fig



if __name__ == '__main__':
    app.run()