// const deployedApi = 'http://localhost:5000'
// const deployedApi = 'http://aml.ngrok.io'
// const apiHost = 'https://6wf76n8qil.execute-api.us-east-1.amazonaws.com/dev'
const apiHost = 'https://6gxr7uk2g9.execute-api.us-east-1.amazonaws.com/dev2'
// const apiHost = 'http://localhost:5000'
// const deployedApi = 'https://llxv3g8nqh.execute-api.eu-west-2.amazonaws.com/dev'

// const apiHost =
//   process.env.NODE_ENV === 'production'
//     ? deployedApi
//     : `http://localhost:${process.env.API_PORT || 5000}`

const s3Bucket = 'aml-risk.s3.eu-west-2'

const config = {
  apiHost,
  staticUrl: `https://${s3Bucket}.amazonaws.com/static`,
}

export default config
