# Sync s3/static folder with s3 bucket aml-app/static

aws s3 sync s3/static s3://aml-risk/static --acl public-read
