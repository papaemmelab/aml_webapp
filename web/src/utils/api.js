import axios from 'axios'

// const apiHost =
//   process.env.NODE_ENV === 'production'
//     ? 'https://6wf76n8qil.execute-api.us-east-1.amazonaws.com/dev'
//     : `http://localhost:${process.env.API_PORT || 5000}`

// const apiHost = 'https://6wf76n8qil.execute-api.us-east-1.amazonaws.com/dev'
const apiHost = 'https://662w1zxv3d.execute-api.us-east-1.amazonaws.com/dev'

export async function callApi(endpoint, method, data, headers = {}) {
  const options = {
    url: `${apiHost}/api/v1${endpoint}`,
    method,
    headers,
  }

  if (data) {
    options.headers['Content-Type'] = 'application/json'
    options.data = data
  }
  return new Promise((resolve, reject) => {
    axios(options)
      .then((response) => {
        resolve(response.data)
      })
      .catch((err) => {
        alert(
          `Oops, there's an error with our API. Please contact an engineer.`
        )
        reject(err)
      })
  })
}

export const fetchCohort = () => {
  return callApi(`/cohort`, 'GET')
}

export const elnClassify = (data) => {
  return callApi(`/eln_classification`, 'POST', data)
}

export const newClassify = (data) => {
  return callApi(`/new_classification`, 'POST', data)
}

export const predict = (data) => {
  return callApi(`/predict`, 'POST', data)
}

export const fetchAverages = () => {
  var proxyUrl = 'https://cors-anywhere.herokuapp.com/'
  var targetUrl = 'https://aml-app.s3.amazonaws.com/static/data/average.json'

  return fetch(proxyUrl + targetUrl).then((response) => response.json())
}
