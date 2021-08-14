# Sync s3/static folder with s3 bucket aml-risk-data/static
# needs to set up aws credentials first `aws configure`

aws s3 sync \
  s3/static/event_summary \
  s3://aml-risk-data/static/event_summary \
  --acl public-read
