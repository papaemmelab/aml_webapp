# AML risk prediction web app


r-runtime-3_6_0 arn:aws:lambda:us-east-1:131329294410:layer:r-runtime-3_6_0:13
arn:aws:lambda:us-east-1:630379097529:layer:r-recommended-3_6_2:4

how to build a custom layer / add packages:
1. install the package in juno by install.packages
2. go the the installation directory on juno '/home/zhouy1/R/x86_64-pc-linux-gnu-library/3.6' or '/juno/opt/common/CentOS_7/R/R-3.6.1/lib64/R/library'
3. copy the package folder to /aws-lambda-r-runtime/r/build/bin/library
4. add package name in aws-lambda-r-runtime/recommended/build.sh
5. run recommended/build.sh
6. run recommended/deploy.sh 3.6.2
7. add ARN to Lambda


TODO:
1. Install all required packages:
    library(Hmisc)
    library(gridExtra)
    library(survminer) 
    library(dplyr)
    library(stringr)
    library(tidyr)
    library(cmprsk)
    library(ggrepel)
    library(DT)
    library(mstate)
    library(miceadds)

2. Run all the R code in container locally

3. Test all the R code in Lambda

4. encode images and send back to front

5. Front End design