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
                <td v-if="fieldName in fieldDefinitions">
                  <h4 class="ui image header">
                    <div class="content">
                      {{ fieldDefinitions[fieldName].label }}
                      <div class="sub header"></div>
                    </div>
                  </h4>
                </td>
                <td v-if="fieldName in fieldDefinitions">
                  {{ fieldValue }} {{ fieldDefinitions[fieldName].units }}
                </td>
              </tr>

              <tr
                v-for="(mutationTypeList, mutationType) in patientMutations"
                :key="mutationType"
              >
                <td>
                  <h4 class="ui image header">
                    <div class="content">
                      {{ mutationType }}
                      <div class="sub header"></div>
                    </div>
                  </h4>
                </td>
                <td>
                  {{ displayMutationList(mutationTypeList) }}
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

    <cohort-plots />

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
        <state-plots :data="newClassification" />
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
        <div id="betaZ">
          <betaZ-plots :data="newClassification" />
        </div>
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
import BetaZPlots from '@/components/BetaZPlots'
import fieldDefinitions from '@/utils/fields'
import { mutationList } from '@/utils/mutations'
import { mapGetters } from 'vuex'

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
    BetaZPlots
  },
  computed: {
    ...mapGetters([
      'patientData',
      'patientMutations',
      'newClassification',
      'elnClassification',
      'newCategory',
      'elnCategory',
    ]),
  },
  data() {
    return {
      categoryClass,
      fieldDefinitions,
    }
  },
  methods: {
    displayMutationList(mutationTypeList) {
      const mutationTexts = mutationTypeList.map((mutation) => {
        const match = mutationList.filter((m) => m.key === mutation)
        return match.length ? match[0].text : ''
      })
      return mutationTexts.join(', ')
    },
  },
}
</script>
