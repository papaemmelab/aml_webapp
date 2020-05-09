<template>
  <sui-sidebar-pushable style="height: 100vh">
    <!-- @click="showSidebar = !showSidebar" -->
    <sui-menu
      is="sui-sidebar"
      :visible="showSidebar"
      animation="push"
      width="wide"
      vertical
    >
      <patient-input @compute-outcome="computeOutcome" />
      <input-footer />
    </sui-menu>

    <sui-sidebar-pusher>
      <patient-outcome
        :patient-data="patientData"
        :new-classification="newClassification"
        :eln-classification="elnClassification"
      />
    </sui-sidebar-pusher>
  </sui-sidebar-pushable>
</template>

<script>
// $(document).ready(() => {

// const setLoading = (value) => {
//   if (value) {
//     document.querySelector('.loader').classList.add('active')
//     document.querySelector('.calculate').classList.add('disabled')
//   } else {
//     document.querySelector('.loader').classList.remove('active')
//     document.querySelector('.calculate').classList.remove('disabled')
//   }
// }

// // Query API
// const computeOutcome = () => {
//   // Don't run if it's loading
//   const isLoading = document
//     .querySelector('.loader')
//     .classList.contains('active')
//   if (isLoading) return

//   // Run validation
//   $('.ui.form').form('validate form')
//   if (!$('.ui.form').form('is valid')) return

//   setLoading(true)

//   // Get form data and filter empty values
//   let data = $('.ui.form').form('get values')
//   data = Object.fromEntries(
//     Object.entries(data).filter(([field, value]) => value && value !== 'NA')
//   )

//   let mutationTypes = Object.keys({}).map((i) => i.toLowerCase())

//   mutationTypes.forEach((mutationType) => {
//     data[mutationType] &&
//       data[mutationType].split(',').forEach((mutation) => (data[mutation] = 1))
//     delete data[mutationType]
//   })

//   fetch('/eln_classification', {
//     method: 'post',
//     body: JSON.stringify(data),
//   })
//     .then((response) => response.json())
//     .then(({ eln_classification }) => {
//       // Display Classification
//       document.getElementById('risk-classification').style.display = 'block'
//       document.getElementById(
//         'eln-classification-label'
//       ).innerHTML = eln_classification
//     })

//   fetch('/predict', {
//     method: 'post',
//     body: JSON.stringify(data),
//   })
//     .then((response) => response.json())
//     .then((data) => {
//       setLoading(false)

//       // Patient Plots
//       const plots = [
//         // This patient
//         {
//           data: data['ptA_diagnosis'],
//           title: data['summary_title'],
//           selector: '#patient-diagnosis-chart',
//           xlabel: 'Diagnosis',
//         },
//         {
//           data: data['ptA_CR'],
//           title: data['summary_title'],
//           selector: '#patient-CR-chart',
//           xlabel: 'CR',
//         },
//         // average patient in NEW classification
//         {
//           data: data['average_NEW_ptA_diagnosis'],
//           title: `Average patient in ${data['NEW_classification']} (NEW classification)`,
//           selector: '#average-diagnosis-chart',
//           xlabel: 'Diagnosis',
//         },
//         {
//           data: data['average_NEW_ptA_CR'],
//           title: `Average patient in ${data['NEW_classification']} (NEW classification)`,
//           selector: '#average-CR-chart',
//           xlabel: 'CR',
//         },
//       ]

//       renderCurvePlots(plots)

//       // Beta Plots
//       renderBarPlot(data.betaZ['.1'], '1. Alive --> Alive in CR')
//       renderBarPlot(data.betaZ['.3'], '2. Alive in CR --> Alive with Relapse')
//       renderBarPlot(data.betaZ['.2'], '3. Alive --> Death without CR')
//       renderBarPlot(data.betaZ['.4'], '4. Alive in CR --> Death in CR')
//       renderBarPlot(
//         data.betaZ['.5'],
//         '5. Alive with Relapse --> Death with Relapse'
//       )

//       // Display Classification with Color Label
//       const category = data['NEW_classification']
//       const labelColors = {
//         adverse: 'red',
//         intermediate: 'orange',
//         favorable: 'yellow',
//       }

//       const labelEl = document.querySelector('#new-risk-classification')
//       labelEl.innerHTML = category.toUpperCase()
//       Object.keys(labelColors).forEach((color) =>
//         labelEl.classList.remove(color)
//       )
//       labelEl.classList.add('ui', 'label', labelColors[category])
//     })
// }

// // Tabs
// const openTab = (evt, tabId) => {
//   document
//     .querySelectorAll('.tabcontent')
//     .forEach((el) => (el.style.display = 'none'))
//   document
//     .querySelectorAll('.tablinks')
//     .forEach((el) => el.classList.remove('active'))
//   document.getElementById(tabId).style.display = 'block'
//   evt.currentTarget.classList.add('active')
// }

import PatientInput from '@/components/PatientInput'
import PatientOutcome from '@/components/PatientOutcome'
import InputFooter from '@/components/InputFooter'

import { newClassify, elnClassify } from '@/utils/api'

export default {
  name: 'MainApp',
  components: {
    PatientInput,
    PatientOutcome,
    InputFooter
  },
  data() {
    return {
      showSidebar: true,
      patientData: {},
      newClassification: {},
      elnClassification: {}
    }
  },
  methods: {
    computeOutcome(formData) {
      this.patientData = formData
      newClassify(formData).then(
        response => (this.newClassification = response)
      )
      elnClassify(formData).then(
        response => (this.elnClassification = response)
      )
    }
  }
}
</script>

<style lang="scss" scoped></style>
