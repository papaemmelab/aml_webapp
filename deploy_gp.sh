#!/usr/bin/env sh

# abort on errors
set -e

# build
export GITHUB_PAGES=true
export API_URL=https://6wf76n8qil.execute-api.us-east-1.amazonaws.com/dev/api/v1/cohort
yarn --cwd web build
unset GITHUB_PAGES
unset API_URL

# navigate into the build output directory
cd api/templates

# if you are deploying to a custom domain
# echo 'www.example.com' > CNAME

git init
git add -A
git commit -m '🎯frontend deploy'

# Deploying to https://<USERNAME>.github.io/<REPO>
git push -f git@github.com:papaemmelab/aml_webapp.git master:gh-pages

cd -
