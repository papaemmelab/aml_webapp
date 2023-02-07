[![doi badge][doi_badge]][doi_link]

[![Website Health][health_check_badge]][site_link]

[![Test mutations of API][test_badge]][test_link]


# AML Risk Prediction Web App

Web app Risk Calculator that takes in demographic / clinical / genetic variables of an AML patient, and outputs risk classifications: [Tazi et al. Nature Communications 2022](https://doi.org/10.1038/s41467-022-32103-8) and the ELN 2017. As well as cohort-level risk stratifications.

<img src="https://user-images.githubusercontent.com/7906289/110693324-4fa1ce80-81b5-11eb-89db-0f470f807028.png" alt="AML Web Logo" height="20px" > See it live at: [https://aml-risk-model.com](http://aml-risk-model.com)

## 👩🏼‍💻 Development

```bash
# Install python deps and start flask api
pip install -r requirements.txt
./run_api                # On port 5000

# Install node deps and start Vue dev server
nvm use v14.21
yarn --cwd web install
yarn --cwd web serve     # On port 8080
```

## 🚀 Deployments

* **Install deployment tools:** Make sure you have [aws-cli](https://aws.amazon.com/cli/) and [serverless](https://www.serverless.com/framework/docs/getting-started#via-npm) installed:

```bash
# Install serveless
nvm use v14.21
npm i -g serverless

# Install serverless plugins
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

### 🗃️ Backend

* **Python API:** The API is deployed using [serverless](https://www.serverless.com) to AWS lambda and API Gateway.

```bash
nvm use v14.21
sls deploy
```

* **R Risk Model**: the R script is deployed to AWS lambda as a function:

```bash
cd model
sh update-handler.sh
```

* **Static assets**: like cached dataframes and images are deployed to an S3 bucket:
```bash
sh sync-s3.sh
# or
aws s3 sync s3/static s3://aml-app/static --acl public-read
```

### 🖼 Frontend

* **Vue Webapp:** It has CI/CD to be automatically deployed through AWS Amplify. Even each Pull Request get its own Preview hosted site. So you just need to commit to master or create a new PR to get this deployed.


## Other useful information
### 🌐 Deploy to Custom Domain

Register a domain using AWS Route 53, and register a subdomain `api.<your-domain>` as a simple

### 🦾 Lambda Config

Required ARN are in `model/update-handler.sh` to build a basic R lambda layer.

How to build a custom R layer and add packages:

1. Use docker lambda R image: `docker run --entrypoint '' -it -v $PWD:/mnt lambda-r:build-3.6.2 bash`.
1. Get where R lib are by `.libPaths()` `/opt/R/library`.
1. Install addtional packages in `/home` by setting `.libPaths(c("/home", .libPaths()))`.
1. Copy the package folder from `/mnt` to `build/r/build/library`
1. Add package name in `build/aml_app_n/build.sh` (each layer is limited to 70MB. If the script has a lot of packages, split it into many layers. The maximum number of layers is 5 and the max cumulative size is 250MB)
1. Run `build/build.sh`
1. Run `build/deploy.sh 3.6.2`
1. Add ARN to Lambda


### 🧮 Quickly create aml-model Lambda function
You can use the `aml-model.yaml` file to quickly create the aml-model Lambda function using AWS CloudFormation


### 👀 Cloudwatch

Debug Queries in AWS [console](
https://console.aws.amazon.com/cloudwatch/home?region=us-east-1#logsV2:log-groups/log-group/$252Faws$252Flambda$252Fapi-test-app).



<!-- References -->
[doi_badge]: https://img.shields.io/static/v1?label=DOI&message=10.1038/s41467-022-32103-8&color=orange
[doi_link]: https://www.nature.com/articles/s41467-022-32103-8
[test_badge]: https://github.com/papaemmelab/aml_webapp/actions/workflows/testApi.yml/badge.svg
[test_link]: https://github.com/papaemmelab/aml_webapp/actions/workflows/testApi.yml
[health_check_badge]: https://cronitor.io/badges/bgNIMT/production/VDaS7kdI9QEBeifkXhYAiLzD4lk.svg
[site_link]: https://aml-risk-model.com
