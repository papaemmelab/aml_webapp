<template>
  <div
    ref="statePlots"
    id="state-plots"
    class="transition-plots"
  >
    <div v-if="this.thisPatientLoading">
      Input Patient Risk Assessment <img src="../assets/loader.gif" />
    </div>
    <div v-else-if="plotPatient">
      <!-- This Patient Graph -->
      <sui-button-group>
        <sui-button
          @click="toggleDiagnosisCR(true)"
          :class="[timeFromDiagnosis ? 'active' : 'inactive']"
        >from Diagnosis</sui-button>
        <sui-button
          @click="toggleDiagnosisCR(false)"
          :class="[!timeFromDiagnosis ? 'active' : 'inactive']"
        >from CR</sui-button>
      </sui-button-group>

      <h2 class="title">
        This Patient with
        <span :class="['ui label title-label']">{{ componentLabel }}</span>
        Molecular Classification
      </h2>
      <div
        id="patient-chart"
        class="center-flex"
      ></div>
    </div>

    <div v-if="this.newLoading">
      Average Patient by Risk Score <img src="../assets/loader.gif" />
    </div>
    <div v-else-if="plotNew || plotEln">
      <!-- Classification Graphs NEW/ELN -->
      <sui-button-group>
        <sui-button
          @click="toggleNewELN(true)"
          :class="[newProposal ? 'active' : 'inactive']"
        >Proposed Risk Score</sui-button>
        <sui-button
          @click="toggleNewELN(false)"
          :class="[!newProposal ? 'active' : 'inactive']"
        >ELN 2017 Risk Score</sui-button>
      </sui-button-group>

      <h2 class="title">
        Average
        <span
          :class="[
            'ui label title-label',
            newProposal ? newCategory : elnCategory,
          ]"
        >{{ newProposal ? newCategory : elnCategory }}</span>
        Patient in {{ newProposal ? 'Proposal' : 'ELN 2017' }}
        Risk Score
      </h2>
      <div
        id="average-chart"
        class="center-flex"
      ></div>
    </div>

    <div v-if="this.newLoading">
      Average Patient by Molecular Classification <img src="../assets/loader.gif" />
    </div>
    <div v-else-if="plotComponent">
      <!-- Main Component Graph -->
      <h2 class="title">
        Average Patient in
        <span :class="['ui label title-label']">
          {{ componentLabel }}
        </span>
        Molecular Classification
      </h2>
      <div
        id="component-chart"
        class="center-flex"
      ></div>
    </div>
  </div>
</template>

<script>
import { mapGetters } from 'vuex'
import transitionMixin from '@/mixins/transition'

const selectorsMap = {
  patient: '#patient-chart',
  average: '#average-chart',
  component: '#component-chart',
}

export default {
  name: 'StatePlots',

  props: {
    data: {
      type: Object,
      default: () => ({})
    }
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
        component: {}
      }
    }
  },
  mounted() {
    this.updatePlots()
  },
  updated() {
    this.updatePlots()
  },
  // watch: {
  //   plots() {
  //     this.updatePlots()
  //   }
  // },
  computed: {
    ...mapGetters([
      'thisPatient',
      'thisPatientLoading',
      'newLoading',
      'newClassification',
      'elnClassification',
      'newCategory',
      'elnCategory',
      'newPrincipleComponent'
    ]),
    plotPatient() {
      return Object.keys(this.thisPatient).length
    },
    plotNew() {
      return Object.keys(this.newClassification).length
    },
    plotEln() {
      return Object.keys(this.elnClassification).length
    },
    plotComponent() {
      return Object.keys(this.newClassification).length
    },
    componentLabel() {
      // if (this.newPrincipleComponent === 'no_events') {
      //   return 'NO'
      // } else {
      return this.newPrincipleComponent.replace(/_/g, ' ');
      // }
    },
    plots() {
      return this.avgPlots.concat(this.thisPatientPlots)
    },
    avgPlots() {
      const plots = []
      const xlabel = this.timeFromDiagnosis ? 'Diagnosis' : 'CR'

      const classifier =
        this.newProposal
          ? this.newClassification
          : this.elnClassification

      const averageData =
        xlabel === 'Diagnosis'
          ? classifier['average_ptA_diagnosis']
          : classifier['average_ptA_CR']

      // Average plot
      if (averageData) {
        plots.push({
          data: averageData,
          type: 'average',
          xlabel
        })
      }

      // By principle component
      if (this.plotComponent) {
        const componentData =
          xlabel === 'Diagnosis'
            ? this.newClassification['average_comp_ptA_diagnosis']
            : this.newClassification['average_comp_ptA_CR']

        plots.push({
          data: componentData,
          type: 'component',
          xlabel
        })
      }
      return plots
    },
    thisPatientPlots(){
      const plots = []
      const xlabel = this.timeFromDiagnosis ? 'Diagnosis' : 'CR'

      // This Patient Plot
      if (this.plotPatient) {
        const patientData =
          xlabel === 'Diagnosis'
            ? this.thisPatient['ptA_diagnosis']
            : this.thisPatient['ptA_CR']

        plots.push({
          data: patientData,
          type: 'patient',
          xlabel
        })
      }
      return plots
    },
    componentWidth() {
      return (this.$refs.statePlots && this.$refs.statePlots.clientWidth) || 800
    },
    curvesWidth() {
      return Math.floor((this.componentWidth * 2) / 3)
    }
  },
  mixins: [transitionMixin],
  methods: {
    toggleDiagnosisCR(timeFromDiagnosis) {
      this.timeFromDiagnosis = timeFromDiagnosis
      this.updateBarPlots(1)
    },
    toggleNewELN(newProposal) {
      this.newProposal = newProposal
      this.updateBarPlots(1)
    }
  }
}
</script>

<style lang="scss">
.transition-plots {
  .title {
    color: #00113d;
    margin-left: 12px;
    font-family: DM Sans;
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
  .ui.buttons {
    border: 1px solid #edeffa;
    border-radius: 5px;
    background: #f6f9ff;
    box-shadow: 0px 7px 20px rgba(130, 122, 132, 0.05);
    height: 40px;
    float: right;
    margin-right: 12px;
    .active {
      color: white;
      background: #2e68bd;
      border-radius: 5px;
      height: 34px;
      margin: 2px;
      box-shadow: 0px 7px 20px rgba(130, 122, 132, 0.05);
    }
    .inactive {
      color: #7d859b;
      background: transparent;
    }
  }
  .ui.label.title-label {
    line-height: 15px;
    vertical-align: top;
    text-transform: uppercase;
  }

  .center-flex {
    display: flex;
    justify-content: center;
    margin: 30px 0px;
  }

  h2.title {
    margin-top: 0;
  }
  .survival-odds {
    color: #fff;
    font-weight: bolder;
  }
}
</style>
