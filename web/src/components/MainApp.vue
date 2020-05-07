<template>
  <sui-sidebar-pushable>
    <!-- @click="showSidebar = !showSidebar" -->
    <sui-menu
      is="sui-sidebar"
      :visible="showSidebar"
      animation="push"
      width="wide"
      vertical
    >
      <patient-input />
      <p>
        Made with
        <span class="redheart" style="font-size:100%;">&hearts;</span>
        by
        <a
          href="https://www.mskcc.org/research-areas/labs/elli-papaemmanuil"
          target="_blank"
        >
          Papaemmanuil Lab
        </a>
        @ MSKCC
      </p>
    </sui-menu>

    <sui-sidebar-pusher>
      <patient-outcome />
    </sui-sidebar-pusher>
  </sui-sidebar-pushable>
</template>

<script>
import PatientInput from '@/components/PatientInput'
import PatientOutcome from '@/components/PatientOutcome'

import {
  fetchCohort,
  // elnClassify,
  // newClassify
} from '@/utils/api'

// $(document).ready(() => {

//   // UI elements initialization
//   $('.ui.radio.checkbox').checkbox()
//   $('.ui.selection.dropdown').dropdown({ clearable: true })

//   // Attach button events
//   $('.ui.button.calculate').on('click', computeOutcome)
//   $('.ui.button.reset').on('click', resetForm)

//   // Form Validation
//   const fields = [
//     {
//       identifier: 'gender',
//       label: 'Gender',
//     },
//     {
//       identifier: 'gender',
//       label: 'Gender',
//     },
//     {
//       identifier: 'age',
//       min: 0,
//       max: 120,
//       units: 'years',
//       label: 'Age',
//       vaidation: true,
//     },
//     {
//       identifier: 'wbc',
//       min: 0.2,
//       max: 532.7,
//       units: '1e-9/l',
//       label: 'White Cell Count',
//       vaidation: true,
//     },
//     {
//       identifier: 'plt',
//       min: 2,
//       max: 2000,
//       units: '1e-9/l',
//       label: 'Platelet Count',
//       vaidation: true,
//     },
//     {
//       identifier: 'bm_blasts',
//       min: 0,
//       max: 100,
//       units: '%',
//       label: 'Bone Marrow Blasts',
//       vaidation: true,
//     },
//     {
//       identifier: 'hb',
//       min: 2.5,
//       max: 17.6,
//       units: 'g/dl',
//       label: 'Hemoglobin',
//       vaidation: true,
//     },
//   ]

//   const validationFields = fields
//     .filter((i) => i.validation)
//     .reduce((dict, { identifier, age, min, max, units, label }) => {
//       dict[identifier] = {
//         identifier,
//         optional: true,
//         rules: [
//           {
//             type: `range[${min},${max}]`,
//             prompt: `Please select a value between ${min} and ${max} (${units}) for ${label}.`,
//           },
//         ],
//       }
//       return dict
//     }, {})

//   $.fn.form.settings.rules.range = (value, args) => {
//     const [min, max] = args.split(',')
//     return value >= Number(min) && value <= Number(max)
//   }
//   $('.ui.form').form({ fields: validationFields })
// })

// const resetForm = () => {
//   $('.ui.form').form('reset')
//   $('.ui.form').form('validate form')
// }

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

//   fetch('/cohort')
//     .then((response) => response.json())
//     .then(({ cohort }) => renderCohortPlot(data, cohort))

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

export default {
  name: 'MainApp',
  components: {
    PatientInput,
    PatientOutcome,
  },
  data() {
    return {
      showSidebar: true,
    }
  },
  mounted() {
    fetchCohort().then(() => console.log('it works!'))
    // .then(({ cohort }) => renderCohortPlot({}, cohort))
  },
}
</script>

<style lang="scss" scoped></style>
