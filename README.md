# AML risk prediction web app


r-runtime-3_6_0 arn:aws:lambda:us-east-1:131329294410:layer:r-runtime-3_6_0:13

how to build a custom layer / add packages:
1. install the package in juno by install.packages
2. go the the installation directory on juno '/home/zhouy1/R/x86_64-pc-linux-gnu-library/3.6' or '/juno/opt/common/CentOS_7/R/R-3.6.1/lib64/R/library'
3. copy the package folder to /aws-lambda-r-runtime/r/build/bin/library
4. add package name in aws-lambda-r-runtime/recommended/build.sh
5. run recommended/build.sh
6. run recommended/deploy.sh 3.6.2
7. add ARN to Lambda


