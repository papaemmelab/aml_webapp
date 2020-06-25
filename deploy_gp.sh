#!/usr/bin/env sh

# abort on errors
set -e

# build
export GITHUB_PAGES=true
yarn --cwd web build
unset GITHUB_PAGES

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
