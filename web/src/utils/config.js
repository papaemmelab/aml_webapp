// const testApi = 'https://g4rfhs6puh.execute-api.us-east-1.amazonaws.com/test'
const productionApi = 'https://api.aml-risk-calculator.com'

// const apiHost =
//   process.env.NODE_ENV === 'production'
//     ? testApi
//     : `http://localhost:${process.env.API_PORT || 5000}`

const apiHost = productionApi
// const apiHost = `http://localhost:${process.env.API_PORT || 5000}`
const s3Bucket = 'aml-risk-data.s3'

const config = {
  apiHost,
  staticUrl: `https://${s3Bucket}.amazonaws.com/static`,
}

export default config
