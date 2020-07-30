import axios from 'axios'

const apiUrl = window.API_URL
if (apiUrl) {
  console.log(`API is running on: ${apiUrl}`)
} else {
  console.log(`API is running locally`)
}

const apiHost =
  process.env.NODE_ENV === 'production'
    ? apiUrl || ''
    : `http://localhost:${process.env.API_PORT || 5000}`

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
      .catch((err) => reject(err))
  })
}

export const fetchCohort = () => {
  return callApi(`/cohort`, 'GET')
}

export const elnClassify = (data) => {
  return callApi(`/eln_classification`, 'POST', data)
}

export const newClassify = (data) => {
  return callApi(`/predict`, 'POST', data)
}

export const fetchAverages = () => {
  return callApi(`/average`, 'GET')
}
