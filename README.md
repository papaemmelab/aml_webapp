
# AML Risk Prediction Web App 

Web app Risk Calculator that takes in demographic / clinical / genetic variables of an AML patient, and outputs risk classifications: Tazi et al. (TBP) and the ELN 2017. As well as cohort-level risk stratifications.

<img src="https://user-images.githubusercontent.com/7906289/110693324-4fa1ce80-81b5-11eb-89db-0f470f807028.png" alt="AML Web Logo" height="20px" > See it live at: [https://aml-risk-calculator.com](http://aml-risk-calculator.com)

## Run API in Development

    ./run_api      # start app development server on port 5000

## Web App Vue Development

    cd web
    yarn install   # install node dependencies
    yarn serve     # start web development server on port 8080

## Deploy api to AWS Lambda using Serverless

make sure sls is installed: `npm install -g serverless`, and install serverless-python-requirements: `sls plugin install -n serverless-python-requirements`

    cd api
    sls deploy      # see config in serverless.yml
    sls logs -f app # see log if errors

## Deploy frontend

    cd web
    yarn build
    cd ../api
    sls client deploy

make sure the following is in serverless.yml

    plugin:
        - serverless-finch

    custom:
        client:
            bucketName: test-serverless-finch
            distributionFolder: templates
            indexDocument: index.html

## Sync files on S3

    bash sync-s3.sh

    make sure you have the correct credientials: AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY with `aws configure`. Contact an engineer to request a pair.


## Deploy to Custom Domain

Register a domain using AWS Route 53
Create a frontend bucket with the same name as the custom domain, enable public access and static web hosting
Add records in Route 53 to create alias to the S3 Bucket (Record type: A - Routes traffic to IPv4)

## Lambda Config

Required ARN are in model/update-handler.sh

build a basic r environment
go to aws-lambda-r-runtime
comment out lines of recommended
./build.sh 3.6.2

how to build a custom R layer and add packages:

1. Use docker lambda R image: `docker run --entrypoint '' -it -v ``pwd``:/mnt lambda-r:build-3.6.2 bash`.
1. Get where R lib are by `.libPaths()` `/opt/R/library`.
1. Install addtional packages in `"/home"` by setting `.libPaths(c("/home", .libPaths()))`.
1. Copy the package folder from `/mnt` to `build/r/build/library`
1. Add package name in `build/aml_app_n/build.sh` (each layer is limited to 70MB. If the script has a lot of packages, split it into many layers. The maximum number of layers is 5 and the max cumulative size is 250MB)
1. Run `build/build.sh`
1. Run `build/deploy.sh 3.6.2`
1. Add ARN to Lambda


## Upload static Data to AWS S3

```
aws s3 sync s3/static s3://aml-app/static
```

## Quicly create aml-model Lambda function
You can use the aml-model.yaml file to quickly create the aml-model Lambda function using AWS CloudFormation


## Cloudwatch

Debug Queries:
https://console.aws.amazon.com/cloudwatch/home?region=us-east-1#logsV2:log-groups/log-group/$252Faws$252Flambda$252Fapi-test-app
