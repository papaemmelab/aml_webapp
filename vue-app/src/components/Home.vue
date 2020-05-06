<template>
  <div class="ui grid centered">
    <div class="three wide column sidebar">
      <h1 class="ui header">AML Risk Calculator</h1>

      <div class="ui hidden divider"></div>
      <div class="ui ordered vertical steps">
        <a class="step">
          <div class="content">
            <div class="title">Enter Clinical Variables</div>
            <!-- <div class="description">Description</div> -->
          </div>
        </a>
        <a class="step">
          <div class="content">
            <div class="title">Enter Genomic Mutations</div>
            <!-- <div class="description">Description</div> -->
          </div>
        </a>
        <a class="active step">
          <div class="content">
            <div class="title">Compute Outcome</div>
            <!-- <div class="description">Description</div> -->
          </div>
        </a>
      </div>

      <form class="ui form segment">
        <h4 class="ui dividing header">Clinical Information</h4>

        <div class="field">
          <label>Gender:</label>
          <div class="inline fields">
            <div class="field">
              <div class="ui radio checkbox">
                <input
                  type="radio"
                  name="gender"
                  value="male"
                  tabindex="0"
                  class="hidden"
                />
                <label><i class="mars icon"></i>Male</label>
              </div>
            </div>
            <div class="field">
              <div class="ui radio checkbox">
                <input
                  type="radio"
                  name="gender"
                  value="female"
                  tabindex="0"
                  class="hidden"
                />
                <label><i class="venus icon"></i>Female</label>
              </div>
            </div>
            <div class="field">
              <div class="ui radio checkbox">
                <input
                  type="radio"
                  name="gender"
                  value="NA"
                  checked=""
                  tabindex="0"
                  class="hidden"
                />
                <label><i class="genderless icon"></i>Unknown</label>
              </div>
            </div>
          </div>
        </div>

        <div class="field">
          <label>Age at Diagnosis:</label>
          <div class="inline fields">
            <div class="eight wide field">
              <input type="number" name="age" placeholder="Enter Age" />
            </div>
            <div class="eight wide field">
              <span><i>years</i> [0-120]</span>
            </div>
          </div>
        </div>

        <div class="field">
          <label>AML Type:</label>
          <div class="inline fields">
            <div class="field">
              <div class="ui radio checkbox">
                <input
                  type="radio"
                  name="secondary"
                  value="1"
                  tabindex="0"
                  class="hidden"
                />
                <label>Primary</label>
              </div>
            </div>
            <div class="field">
              <div class="ui radio checkbox">
                <input
                  type="radio"
                  name="secondary"
                  value="2"
                  tabindex="0"
                  class="hidden"
                />
                <label>Secondary</label>
              </div>
            </div>
            <div class="field">
              <div class="ui radio checkbox">
                <input
                  type="radio"
                  name="secondary"
                  value="3"
                  tabindex="0"
                  class="hidden"
                />
                <label>Other</label>
              </div>
            </div>
            <div class="field">
              <div class="ui radio checkbox">
                <input
                  type="radio"
                  name="secondary"
                  value="NA"
                  checked=""
                  tabindex="0"
                  class="hidden"
                />
                <label>N/A</label>
              </div>
            </div>
          </div>
        </div>

        <div class="field">
          <label>Antecedent of Hematological Disorder: (ex. MDS)</label>
          <div class="inline fields">
            <div class="field">
              <div class="ui radio checkbox">
                <input
                  type="radio"
                  name="ahd"
                  value="1"
                  tabindex="0"
                  class="hidden"
                />
                <label>Yes</label>
              </div>
            </div>
            <div class="field">
              <div class="ui radio checkbox">
                <input
                  type="radio"
                  name="ahd"
                  value="0"
                  tabindex="0"
                  class="hidden"
                />
                <label>No</label>
              </div>
            </div>
            <div class="field">
              <div class="ui radio checkbox">
                <input
                  type="radio"
                  name="ahd"
                  value="NA"
                  checked=""
                  tabindex="0"
                  class="hidden"
                />
                <label>Unknown</label>
              </div>
            </div>
          </div>
        </div>

        <div class="field">
          <label>White Cell Count:</label>
          <div class="inline fields">
            <div class="eight wide field">
              <input
                type="number"
                name="wbc"
                step="0.1"
                placeholder="Enter Value"
              />
            </div>
            <div class="eight wide field">
              <span><i>1e-9/l</i> [0.2-532.7]</span>
            </div>
          </div>
        </div>

        <div class="field">
          <label>Platelet Count:</label>
          <div class="inline fields">
            <div class="eight wide field">
              <input
                type="number"
                name="plt"
                step="0.1"
                placeholder="Enter Value"
              />
            </div>
            <div class="eight wide field">
              <span><i>1e-9/l</i> [2-2000]</span>
            </div>
          </div>
        </div>

        <div class="field">
          <label>Bone Marrow Blasts</label>
          <div class="inline fields">
            <div class="eight wide field">
              <input
                type="number"
                name="bm_blasts"
                step="0.1"
                placeholder="Enter Value"
              />
            </div>
            <div class="eight wide field">
              <span><i>%</i> [0-100]</span>
            </div>
          </div>
        </div>

        <div class="field">
          <label>Hemoglobin</label>
          <div class="inline fields">
            <div class="eight wide field">
              <input
                type="number"
                name="hb"
                step="0.1"
                placeholder="Enter Value"
              />
            </div>
            <div class="eight wide field">
              <span><i>g/dl</i> [2.5-17.6]</span>
            </div>
          </div>
        </div>

        <div class="field">
          <label>Performance (ECOG):</label>
          <div class="inline fields">
            <div class="field">
              <div class="ui radio checkbox">
                <input
                  type="radio"
                  name="perf_status"
                  value="0"
                  tabindex="0"
                  class="hidden"
                />
                <label>0</label>
              </div>
            </div>
            <div class="field">
              <div class="ui radio checkbox">
                <input
                  type="radio"
                  name="perf_status"
                  value="1"
                  tabindex="0"
                  class="hidden"
                />
                <label>1</label>
              </div>
            </div>
            <div class="field">
              <div class="ui radio checkbox">
                <input
                  type="radio"
                  name="perf_status"
                  value="2"
                  tabindex="0"
                  class="hidden"
                />
                <label>2</label>
              </div>
            </div>

            <div class="field">
              <div class="ui radio checkbox">
                <input
                  type="radio"
                  name="perf_status"
                  value="3"
                  tabindex="0"
                  class="hidden"
                />
                <label>3</label>
              </div>
            </div>
            <div class="field">
              <div class="ui radio checkbox">
                <input
                  type="radio"
                  name="perf_status"
                  value="4"
                  tabindex="0"
                  class="hidden"
                />
                <label>4</label>
              </div>
            </div>
            <div class="field">
              <div class="ui radio checkbox">
                <input
                  type="radio"
                  name="perf_status"
                  value="NA"
                  ran
                  checked=""
                  tabindex="0"
                  class="hidden"
                />
                <label>N/A</label>
              </div>
            </div>
          </div>
        </div>

        <h4 class="ui dividing header">
          Known Driver Mutations
        </h4>

        <div
          v-for="mutationType in Object.keys(mutations)"
          :key="mutationType"
          class="field"
        >
          <label>{{ mutationType }}</label>
          <div class="ui fluid multiple search selection dropdown mutated">
            <input type="hidden" :name="mutationType.toLowerCase()" />
            <i class="dropdown icon"></i>
            <div class="default text">Select mutation</div>
            <div class="menu">
              <div
                v-for="mutation in mutations[mutationType]"
                :key="mutation.label"
                :data-value="mutation.name"
                :data-text="mutation.label || mutation.name"
                class="item"
              >
                {{ mutation.label || mutation.name }}
              </div>
            </div>
          </div>
        </div>

        <div class="ui error message"></div>
        <div class="ui button calculate" id="calculate">
          Calculate Patient Outcome
        </div>
        <div class="ui button basic reset">Reset</div>
      </form>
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
    </div>

    <div class="eleven wide column">
      <!-- Patient Summary  -->
      <div>
        <h2>
          <span class="grey--text">Patient Risk Assesment: </span>
        </h2>

        <div class="ui grid">
          <div class="five wide column">
            <table class="ui very basic collapsing celled table">
              <tbody>
                <tr>
                  <td>
                    <h4 class="ui image header">
                      <div class="content">
                        New Proposal Classification
                        <div class="sub header"></div>
                      </div>
                    </h4>
                  </td>
                  <td>
                    <div class="ui label orange">INTERMEDIATE</div>
                  </td>
                </tr>
                <tr>
                  <td>
                    <h4 class="ui image header">
                      <div class="content">
                        ELN Classification
                        <div class="sub header"></div>
                      </div>
                    </h4>
                  </td>
                  <td>
                    <div class="ui label red">ADVERSE</div>
                  </td>
                </tr>
                <tr>
                  <td>
                    <h4 class="ui image header">
                      <div class="content">
                        Age
                        <div class="sub header"></div>
                      </div>
                    </h4>
                  </td>
                  <td>
                    62 years-old
                  </td>
                </tr>
                <tr>
                  <td>
                    <h4 class="ui image header">
                      <div class="content">
                        Bone Marrow Blasts
                        <div class="sub header"></div>
                      </div>
                    </h4>
                  </td>
                  <td>
                    25%
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
          <div class="ten wide column">
            <div id="cohort_distribution"></div>
          </div>
        </div>
      </div>

      <!-- Classification Info Tabs-->
      <div class="tab">
        <button class="tablinks active" onclick="openTab(event, 'tab1')">
          Patient Summary
        </button>
        <button class="tablinks" onclick="openTab(event, 'tab2')">
          Contributing Factors
        </button>
        <button class="tablinks" onclick="openTab(event, 'tab3')">
          Forest Plots
        </button>
      </div>
      <div id="tab1" class="tabcontent" style="display: block;">
        <div class="ui big text loader">
          Loading Patient Model
          <br />
          Research Only...
        </div>
        <div id="patient-diagnosis-chart">
          <h2 class="title"></h2>
        </div>
        <div id="patient-CR-chart">
          <h2 class="title"></h2>
        </div>
        <hr style="width:100%;text-align:left;margin-left:0" />
        <div id="average-diagnosis-chart">
          <h2 class="title"></h2>
        </div>
        <div id="average-CR-chart">
          <h2 class="title"></h2>
        </div>
      </div>
      <div id="tab2" class="tabcontent">
        <p style="text-align:center;">
          <img
            src="https://aml-app.s3.amazonaws.com/static/transition.png"
            alt="transition"
            width="300"
            height="200"
          />
        </p>
        <div id="betaZ"></div>
      </div>
      <div id="tab3" class="tabcontent">
        <img
          src="https://aml-app.s3.amazonaws.com/static/forest_plot_1.png"
          alt="forest_plots"
          width="1200"
          height="700"
        />
        <img
          src="https://aml-app.s3.amazonaws.com/static/forest_plot_2.png"
          alt="forest_plots"
          width="1200"
          height="700"
        />
        <img
          src="https://aml-app.s3.amazonaws.com/static/forest_plot_3.png"
          alt="forest_plots"
          width="1200"
          height="700"
        />
        <img
          src="https://aml-app.s3.amazonaws.com/static/forest_plot_4.png"
          alt="forest_plots"
          width="1200"
          height="700"
        />
        <img
          src="https://aml-app.s3.amazonaws.com/static/forest_plot_5.png"
          alt="forest_plots"
          width="1200"
          height="700"
        />
      </div>
    </div>
  </div>
</template>

<script>
import mutations from '@/utils/mutations'

// $(document).ready(() => {
//   fetch('/cohort')
//     .then((response) => response.json())
//     .then(({ cohort }) => renderCohortPlot({}, cohort))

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
  name: 'Home',
  data() {
    return {
      mutations,
    }
  },
}
</script>

<style lang="scss" scoped></style>
