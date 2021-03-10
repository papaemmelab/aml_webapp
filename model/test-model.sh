aws lambda invoke \
  --function-name aml_model \
  --payload '{ "patient_input_data": { "age": "80", "bm_blasts": "80", "t_7_8": "1", "TP53": "1", "del_7": "1", "add_8": "1", "gender": "male" }, "full_model": "FALSE" }' response.txt

if grep "200" response.txt
then echo "test pass"; rm response.txt
else echo "test failed, see response.txt"
fi
