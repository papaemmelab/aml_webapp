import flask
import boto3
from random import choice
from flask import request, jsonify, render_template
import json
import os

app = flask.Flask(__name__)
app.config['DEBUG'] = True

client = boto3.client(
    'lambda',
    region_name="us-east-1",
    aws_access_key_id=os.environ['AWS_ACCESS_KEY_ID'],
    aws_secret_access_key=os.environ['AWS_SECRET_ACCESS_KEY']
)

test = [
    {
        'name': 'Joe',
        'age': 25
    },
    {
        'name': 'John',
        'age': 21
    }
]

@app.route('/api/v1/test', methods=['GET', 'POST'])
def api_test():
    # if request.method == 'GET':
    #     template_path = os.path.join(
    #         os.path.dirname(os.path.abspath(__file__)), 
    #         'templates', 'aml_app.html'
    #     )
    #     result = 'result'
    #     form = 'form'
    #     return render_template('aml_app.html', result=result, form=form)
    payload = {'name': 'Joe'}
    result = client.invoke(
        FunctionName="shopping",
        InvocationType='RequestResponse',
        Payload=json.dumps(payload)
    )
    api_response = json.loads(
        result['Payload'].read()
    )
    return jsonify(api_response)

app.run()