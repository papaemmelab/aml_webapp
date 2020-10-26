const testApi = 'https://6gxr7uk2g9.execute-api.us-east-1.amazonaws.com/dev2'
// const productionApi = 
// const apiHost =
//   process.env.NODE_ENV === 'production'
//     ? testApi
//     : `http://localhost:${process.env.API_PORT || 5000}`

const apiHost = testApi
// const apiHost = `http://localhost:${process.env.API_PORT || 5000}`
const s3Bucket = 'aml-risk.s3.eu-west-2'

const config = {
  apiHost,
  staticUrl: `https://${s3Bucket}.amazonaws.com/static`,
}

export default config
