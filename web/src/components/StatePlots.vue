<template>
  <div id="state-plots">
    <sui-button-group>
      <sui-button
        @click="timeFromDiagnosis = true; updateBarPlots(1)"
        :class="[timeFromDiagnosis ? 'blue' : '']"
      >
        from Diagnosis
      </sui-button>
      <sui-button-or />
      <sui-button
        @click="timeFromDiagnosis = false; updateBarPlots(1)"
        :class="[!timeFromDiagnosis ? 'blue' : '']"
      >
        from CR
      </sui-button>
    </sui-button-group>

    <div id="patient-chart">
      <h2 class="title">{{ data.summary_title }}</h2>
    </div>

    <sui-button-group>
      <sui-button
        @click="newProposal = true; updateBarPlots(1)"
        :class="[newProposal ? 'blue' : '']"
      >
        New Proposal
      </sui-button>
      <sui-button-or />
      <sui-button
        @click="newProposal = false; updateBarPlots(1)"
        :class="[!newProposal ? 'blue' : '']"
      >
        ELN
      </sui-button>
    </sui-button-group>

    <div id="average-chart">
      <h2 class="title">
        Average <span>{{ data.NEW_classification }}</span> patient in ({{
          newProposal ? 'New' : 'ELN'
        }}
        classification)
      </h2>
    </div>
  </div>
</template>

<script>
import { mapGetters } from 'vuex'
import transitionMixin from '@/mixins/transition'
import { statesMap, updatedStatesMap, colorMap, margin, width, height } from '@/mixins/constants'

const selectorsMap = {
  patient: '#patient-chart',
  average: '#average-chart',
}

const barsWidth = width / 2
const barHeight = 50

export default {
  name: 'StatePlots',
  props: {
    data: {
      type: Object,
      default: () => ({}),
    },
  },
  data() {
    return {
      d3: this.$d3,
      selectorsMap: selectorsMap,
      selector: "#state-plots",
      timeFromDiagnosis: true,
      newProposal: true,
      elements: {
        patient: {},
        average: {},
      },
    }
  },
  mounted() {
    this.renderPlots()
  },
  watch: {
    plots() {
      this.renderPlots()
    },
  },
  computed: {
    ...mapGetters(['newClassification', 'elnClassification']),
    plots() {
      const data = this.newClassification
      const xlabel = this.timeFromDiagnosis ? 'Diagnosis' : 'CR'
      const patientData =
        xlabel === 'Diagnosis' ? data['ptA_diagnosis'] : data['ptA_CR']

      var averageData = null
      if (this.newProposal) {
        averageData =
          xlabel === 'Diagnosis'
            ? this.newClassification['average_ptA_diagnosis']
            : this.newClassification['average_ptA_CR']
      } else {
        averageData =
          xlabel === 'Diagnosis'
            ? this.elnClassification['average_ptA_diagnosis']
            : this.elnClassification['average_ptA_CR']
      }

      const plots = [
        // This patient
        {
          data: patientData,
          type: 'patient',
          xlabel,
        },
        // Average patient
        {
          data: averageData,
          type: 'average',
          xlabel,
        },
      ]
      return data ? plots : []
    },
  },
  mixins: [transitionMixin],
  methods: {},
}
</script>

<style lang="scss">
#state-plots {
  text {
    font-family: DM Sans;
    fill: #00113d;
  }
  .state-plot-label {
    fill: #000;
  }
}
</style>
