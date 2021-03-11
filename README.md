Current URL: aml-risk-calculator.com

# AML Risk Prediction Web App

An webapp that takes in demographic/clinical/genetic variables of an AML patient, and output risk classifications (new soon-to-be-published and ELN) as well as chort-level risk stratifications.

## Development

```bash
# Install python deps and start flask api
pip install -r requirements.txt
./run_api                # On port 5000

# Install node deps and start Vue dev server
yarn --cwd web install
yarn --cwd web serve     # On port 8080
```

## Deployments

* **Install deployment tools:** Make sure you have [aws-cli](https://aws.amazon.com/cli/) and [serverless](https://www.serverless.com/framework/docs/getting-started#via-npm) installed:

```bash
# Install serveless
npm i -g serverless

# Install serverless plugins
sls plugin install -n serverless-finch
sls plugin install -n serverless-wsgi
sls plugin install -n serverless-python-requirements
```

* **Authenticate:** The different components are deployed in several AWS services, and using serverless. Make sure to have in your environment the following variables:

```bash
# .env
export AWS_ACCESS_KEY_ID=<aws-access-key-id>
export AWS_SECRET_ACCESS_KEY=<aws-secret-key>

export SERVERLESS_ACCESS_KEY=<serverless-secret-key>
```

❗️ Make sure to authenticate to both, by running `aws configure` and `sls login`.

* **API and Web:** The API and Web are deployed using serverless to AWS lambda and AWS S3, respectively.

```bash
# Deploy API to lambda
sls deploy

# Deploy Web to S3 bucket
yarn --cwd web install       # build the js bundle app
sls client deploy
```

* **Risk Model**: the R script is deployed to AWS lambda as a function:

```bash
cd model
sh update-handler.sh
```

* **Static assets**: like cached dataframes and images are deployed to an S3 bucket:
```bash
sh sync-s3.sh
```


## Other useful information
### Deploy to Custom Domain

Register a domain using AWS Route 53
Create a frontend bucket with the same name as the custom domain, enable public access and static web hosting
Add records in Route 53 to create alias to the S3 Bucket (Record type: A - Routes traffic to IPv4)

### Lambda Config

Required ARN are in model/update-handler.sh

build a basic r environment
go to aws-lambda-r-runtime
comment out lines of recommended
./build.sh 3.6.2

how to build a custom R layer and add packages:

1. docker run --entrypoint '' -it -v `pwd`:/mnt lambda-r:build-3.6.2 bash
1. get where R lib are by `.libPaths()` /opt/R/library
1. install addtional packages in "/home" by setting `.libPaths(c("/home", .libPaths()))`
1. copy the package folder from /mnt to build/r/build/library
1. add package name in build/aml_app_n/build.sh (each layer is limited to 70MB. if a lot of packages, split into many layers. Max num layer is 5 and max cumulative size 250MB)
1. run build/build.sh
1. run build/deploy.sh 3.6.2
1. add ARN to Lambda


### Upload static Data to AWS S3

```
aws s3 sync s3/static s3://aml-app/static
```

## Quickly create aml-model Lambda function
You can use the aml-model.yaml file to quickly create the aml-model Lambda function using AWS CloudFormation


### Cloudwatch

Debug Queries in AWS [console](
https://console.aws.amazon.com/cloudwatch/home?region=us-east-1#logsV2:log-groups/log-group/$252Faws$252Flambda$252Fapi-test-app).



