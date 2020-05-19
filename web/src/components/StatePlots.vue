<template>
  <div ref="statePlots" id="state-plots">
    <sui-button-group>
      <sui-button
        @click="
          timeFromDiagnosis = true
          updateBarPlots(1)
        "
        :class="[timeFromDiagnosis ? 'active' : 'inactive']"
      >
        from Diagnosis
      </sui-button>
      <sui-button
        @click="
          timeFromDiagnosis = false
          updateBarPlots(1)
        "
        :class="[!timeFromDiagnosis ? 'active' : 'inactive']"
      >
        from CR
      </sui-button>
    </sui-button-group>

    <div id="patient-chart">
      <h2 class="title">{{ newClassification.summary_title }}</h2>
    </div>

    <sui-button-group>
      <sui-button
        @click="
          newProposal = true
          updateBarPlots(1)
        "
        :class="[newProposal ? 'active' : 'inactive']"
      >
        New Proposal
      </sui-button>
      <sui-button
        @click="
          newProposal = false
          updateBarPlots(1)
        "
        :class="[!newProposal ? 'active' : 'inactive']"
      >
        ELN
      </sui-button>
    </sui-button-group>

    <div id="average-chart">
      <h2 class="title">
        Average
        <span
          :class="[
            'ui label title-label',
            newClassification.NEW_classification,
          ]"
          >{{ newClassification.NEW_classification }}</span
        >
        patient in {{ newProposal ? 'New' : 'ELN' }}
        classification
      </h2>
    </div>
  </div>
</template>

<script>
import { mapGetters } from 'vuex'
import transitionMixin from '@/mixins/transition'
import {
  statesMap,
  updatedStatesMap,
  colorMap,
  margin,
  width,
  height,
} from '@/mixins/constants'

const selectorsMap = {
  patient: '#patient-chart',
  average: '#average-chart',
}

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
      selector: '#state-plots',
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
    componentWidth() {
      return (this.$refs.statePlots && this.$refs.statePlots.clientWidth) || 800
    },
    curvesWidth() {
      return Math.floor((this.componentWidth * 2) / 3)
    },
  },
  mixins: [transitionMixin],
  methods: {},
}
</script>

<style lang="scss">
#state-plots {
  .title {
    color: #00113d;
  }
  text {
    font-family: DM Sans;
    fill: #00113d;
  }
  .state-plot-label {
    fill: #000;
  }
  .curves-axis {
    path {
      stroke: #ccc;
    }
    .tick line {
      stroke: #ccc;
    }
  }
  .ui.label.title-label {
    line-height: 11px;
    vertical-align: text-bottom;
  }
  .ui.buttons {
    border: 1px solid #edeffa;
    border-radius: 5px;
    background: #f6f9ff;
    box-shadow: 0px 7px 20px rgba(130, 122, 132, 0.05);
    height: 40px;
    float: right;
    .active {
      color: #1e4781;
      background: white;
      border-radius: 5px;
      height: 34px;
      margin: 3px;
      box-shadow: 0px 7px 20px rgba(130, 122, 132, 0.05);
    }
    .inactive {
      color: #a8b1c7;
      background: transparent;
    }
  }
}
</style>
