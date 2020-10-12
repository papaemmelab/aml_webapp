chmod 755 handler.R
zip -r function.zip handler.R code data

region=eu-west-2

runtime_layer=arn:aws:lambda:us-east-1:630379097529:layer:r-runtime-3_6_2:4
aml_app_layer=arn:aws:lambda:us-east-1:630379097529:layer:r-aml_app_1-3_6_2:10

aws lambda update-function-code --function-name aml_model \
    --zip-file fileb://function.zip

rm function.zip
