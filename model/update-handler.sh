chmod 755 handler.R
zip function.zip handler.R

region=us-east-1

runtime_layer=arn:aws:lambda:$region:131329294410:layer:r-runtime-3_6_0:13
recommended_layer=arn:aws:lambda:$region:131329294410:layer:r-recommended-3_6_0:13

aws lambda update-function-code --function-name aml_model \
    --zip-file fileb://function.zip

rm function.zip