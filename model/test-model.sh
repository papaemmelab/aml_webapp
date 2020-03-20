aws lambda invoke --function-name aml_model \
    --payload '{"name":"Joe", "age":"25"}' response.txt

if grep "Hello Joe" response.txt
then echo "test pass"; rm response.txt
else echo "test failed, see response.txt"
fi
