import flask
import boto3
from random import choice
from flask import request, jsonify, render_template
import json
import os
import codecs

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
    return "Hello!"

@app.route('/api/v1/test', methods=['GET', 'POST'])
def api_test():
    if request.method == 'GET':
        return render_template('aml_app.html')
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']

        payload = {"name": name, "age": age}

        result = client.invoke(
            FunctionName="aml_model", # name of the lambda function
            InvocationType='RequestResponse',
            Payload=json.dumps(payload)
        )
        api_response = json.loads(
            result['Payload'].read()
        )

        base64encoding = api_response['image']
        name =  api_response['name']
    
        return render_template('decoded.html', encoding=base64encoding, name=name)



if __name__ == '__main__':
    app.run()