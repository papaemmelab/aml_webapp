<template>
  <sui-container fluid>
    <!-- Patient Summary  -->
    <div>
      <h2>
        <span class="grey--text">Patient Risk Assesment:</span>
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
                  <div
                    v-if="newCategory"
                    :class="['ui', 'label', categoryClass[newCategory]]"
                  >
                    {{ newCategory }}
                  </div>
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
                  <div
                    v-if="elnCategory"
                    :class="['ui', 'label', categoryClass[elnCategory]]"
                  >
                    {{ elnCategory }}
                  </div>
                </td>
              </tr>

              <tr v-if="Object.keys(newClassification).length">
                <td>
                  <h4 class="ui image header">
                    <div class="content">
                      Components
                      <div class="sub header"></div>
                    </div>
                  </h4>
                </td>
                <td>
                  {{ newClassification.components.join(', ') }}
                </td>
              </tr>

              <tr
                v-for="(fieldValue, fieldName) in patientData"
                :key="fieldName"
              >
                <td>
                  <h4 class="ui image header">
                    <div class="content">
                      {{ fields[fieldName].label }}
                      <div class="sub header"></div>
                    </div>
                  </h4>
                </td>
                <td>{{ fieldValue }} {{ fields[fieldName].units }}</td>
              </tr>
            </tbody>
          </table>
        </div>
        <div class="ten wide column">
          <div id="cohort_distribution"></div>
        </div>
      </div>
    </div>

    <!-- <cohort-plots :patientData="patientData" :fields="fields" /> -->

    <!-- Classification Info Tabs-->

    <sui-tab>
      <sui-tab-pane title="Patient Summary">
        <!-- <div class="ui big text loader">
          Loading Patient Model
          <br />Research Only...
        </div>-->
        <!-- <div id="patient-diagnosis-chart">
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
        </div> -->
        <state-plots :plots="plots" />
      </sui-tab-pane>

      <sui-tab-pane title="Contributing Factors">
        <p style="text-align:center;">
          <img
            src="https://aml-app.s3.amazonaws.com/static/transition.png"
            alt="transition"
            width="300"
            height="200"
          />
        </p>
        <div id="betaZ"></div>
      </sui-tab-pane>

      <sui-tab-pane title="Forest Plots">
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
      </sui-tab-pane>
    </sui-tab>
  </sui-container>
</template>

<script>
import CohortPlots from '@/components/CohortPlots'
import StatePlots from '@/components/StatePlots'

const categoryClass = {
  FAVORABLE: 'green',
  INTERMEDIATE: 'yellow',
  ADVERSE: 'red',
}
export default {
  name: 'PatientOutcome',
  components: {
    CohortPlots,
    StatePlots,
  },
  props: {
    patientData: {
      type: Object,
      default: () => ({}),
    },
    fields: {
      type: Object,
      required: true,
    },
    newClassification: {
      type: Object,
      default: () => ({}),
    },
    elnClassification: {
      type: Object,
      default: () => ({}),
    },
  },
  computed: {
    newCategory() {
      const value = this.newClassification.NEW_classification
      return value ? value.toUpperCase() : ''
    },
    elnCategory() {
      const value = this.elnClassification.eln_classification
      return value ? value.toUpperCase() : ''
    },
    plots() {
      const data = this.newClassification
      return data
        ? [
            // This patient
            {
              data: data['ptA_diagnosis'],
              title: data['summary_title'],
              selector: '#patient-diagnosis-chart',
              xlabel: 'Diagnosis',
            },
            {
              data: data['ptA_CR'],
              title: data['summary_title'],
              selector: '#patient-CR-chart',
              xlabel: 'CR',
            },
            // average patient in NEW classification
            {
              data: data['average_NEW_ptA_diagnosis'],
              title: `Average patient in ${data['NEW_classification']} (NEW classification)`,
              selector: '#NEW_average-diagnosis-chart',
              xlabel: 'Diagnosis',
            },
            {
              data: data['average_NEW_ptA_CR'],
              title: `Average patient in ${data['NEW_classification']} (NEW classification)`,
              selector: '#NEW_average-CR-chart',
              xlabel: 'CR',
            },
          ]
        : []
    },
  },
  data() {
    return {
      categoryClass,
    }
  },
}
</script>
