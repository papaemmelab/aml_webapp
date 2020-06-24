# AML Risk Prediction Web App

## Run API in Development

    ./run_api      # start app development server on port 5000

## Web App Vue Development

    cd web
    yarn install   # install node dependencies
    yarn serve     # start web development server on port 8080

## Deploy api to AWS Lambda
    
    cd api
    sls deploy     # see config in serverless.yml
    sls logs -f app # see log if errors

## Deploy frontend

    cd web
    yarn build
    cd ../api
    sls client deploy

    # make sure the following is in serverless.yml
    plugin:
        - serverless-finch

    custom:
        client:
            bucketName: test-serverless-finch
            distributionFolder: templates
            indexDocument: index.html

## Lambda Config

Required arn are in model/update-handler.sh

build a basic r environment
go to aws-lambda-r-runtime
comment out lines of recommended
./build.sh 3.6.2

how to build a custom layer / add packages:

1. docker run --entrypoint '' -it -v `pwd`:/mnt lambda-r:build-3.6.2 bash
1. get where R lib are by `.libPaths()` /opt/R/library
1. install addtional packages in "/home" by setting `.libPaths(c("/home", .libPaths()))`
1. copy the package folder from /mnt to build/r/build/library
1. add package name in build/aml_app_n/build.sh (each layer is limited to 70MB. if a lot of packages, split into many layers. Max num layer is 5 and max cumulative size 250MB)
1. run build/build.sh
1. run build/deploy.sh 3.6.2
1. add ARN to Lambda

TODO:

1. Install all required packages:

# for analyses

install.packages("gridExtra")
finstall.packages("stringr")
install.packages("mstate")
install.packages("survival")
install.packages("lattice")

.libPaths(c("/home", .libPaths()))

recommended=(boot class cluster codetools foreign KernSmooth lattice MASS Matrix mgcv nlme nnet rpart spatial survival)

2. Run all the R code in container locally

3. Test all the R code in Lambda

4. encode images and send back to front

5. Front End design

Misc:
https://stackoverflow.com/questions/31373163/anaconda-runtime-error-python-is-not-installed-as-a-framework/44912322#44912322

python -m http.server 9000
http://0.0.0.0:9000/

https://bl.ocks.org/larsenmtl/e3b8b7c2ca4787f77d78f58d41c3da91

cfull is cached in model/data/cfull.csv by:

```
write.csv(
    data.frame(summary(cfull)$coefficients),
    "./data/cfull.csv",
    row.names=TRUE
)
```


# AWS setup
API Gateway: default zappa setting, with `dev` stage matching index api `fetch` ex. `fetch('/dev/predict'`. api.py routes remain `/predict` because api.py is relative to api deployment stage.

api-dev 2GB 2 min timeout
aml-model 2 50sec timeout
