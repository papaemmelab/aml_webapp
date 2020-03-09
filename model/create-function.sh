chmod 755 handler.R
zip function.zip handler.R

region=us-east-1

runtime_layer=arn:aws:lambda:$region:131329294410:layer:r-runtime-3_6_0:13
recommended_layer=arn:aws:lambda:$region:131329294410:layer:r-recommended-3_6_0:13

aws lambda create-function --function-name aml_model \
    --zip-file fileb://function.zip --handler handler.lambda_handler \
    --runtime provided --timeout 3 \
    --layers ${runtime_layer} \
    --role arn:aws:iam::630379097529:role/lambda_basic_role


rm function.zip