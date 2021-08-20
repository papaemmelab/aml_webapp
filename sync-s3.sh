# Sync s3/static folder with s3 bucket aml-risk-data/static
# needs to set up aws credentials first `aws configure`

aws s3 sync \
  s3/static \
  s3://aml-risk-data/static \
  --acl public-read
