<template>
  <div
    ref="statePlots"
    id="state-plots"
    class="transition-plots"
  >
    <sui-button-group>
      <sui-button
        @click="
          timeFromDiagnosis = true
          updateBarPlots(1)
        "
        :class="[timeFromDiagnosis ? 'active' : 'inactive']"
      >from Diagnosis</sui-button>
      <sui-button
        @click="
          timeFromDiagnosis = false
          updateBarPlots(1)
        "
        :class="[!timeFromDiagnosis ? 'active' : 'inactive']"
      >from CR</sui-button>
    </sui-button-group>

    <h2 class="title">
      This Patient with
      <span
        :class="[
          'ui label title-label',
        ]"
      >{{ (newPrincipleComponent === "no_events") ? "NO" : newPrincipleComponent }}</span>
      Component
    </h2>
    <div
      id="patient-chart"
      class="center-flex"
    ></div>

    <sui-button-group>
      <sui-button
        @click="
          newProposal = true
          updateBarPlots(1)
        "
        :class="[newProposal ? 'active' : 'inactive']"
      >New Proposal</sui-button>
      <sui-button
        @click="
          newProposal = false
          updateBarPlots(1)
        "
        :class="[!newProposal ? 'active' : 'inactive']"
      >ELN</sui-button>
    </sui-button-group>

    <h2 class="title">
      Average
      <span
        :class="[
          'ui label title-label',
          newProposal ? newCategory : elnCategory,
          ,
        ]"
      >{{ newProposal ? newCategory : elnCategory }}</span>
      Patient in {{ newProposal ? 'New' : 'ELN' }}
      Classification
    </h2>
    <div
      id="average-chart"
      class="center-flex"
    ></div>

    <h2 class="title">
      Average
      Patient in 
      <span
        :class="[
          'ui label title-label',
        ]"
      >{{ (newPrincipleComponent === "no_events") ? "NO" : newPrincipleComponent }}</span>
      Component
    </h2>
    <div
      id="component-chart"
      class="center-flex"
    ></div>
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
    this.renderPlots()
  },
  watch: {
    plots() {
      this.renderPlots()
    }
  },
  computed: {
    ...mapGetters([
      'thisPatient',
      'newClassification',
      'elnClassification',
      'newCategory',
      'elnCategory',
      'newPrincipleComponent'
    ]),
    plots() {
      const data = this.thisPatient
      const xlabel = this.timeFromDiagnosis ? 'Diagnosis' : 'CR'
      const patientData =
        xlabel === 'Diagnosis' ? data['ptA_diagnosis'] : data['ptA_CR']

      var averageData = null
      if (this.newProposal) {
        averageData =
          xlabel === 'Diagnosis'
            ? this.thisPatient['average_ptA_diagnosis']
            : this.thisPatient['average_ptA_CR']
      } else {
        averageData =
          xlabel === 'Diagnosis'
            ? this.elnClassification['average_ptA_diagnosis']
            : this.elnClassification['average_ptA_CR']
      }

      const componentData = 
        xlabel === 'Diagnosis' ? this.newClassification['average_comp_ptA_diagnosis'] : this.newClassification['average_comp_ptA_CR']

      const plots = [
        // This patient
        {
          data: patientData,
          type: 'patient',
          xlabel
        },
        // Average patient
        {
          data: averageData,
          type: 'average',
          xlabel
        },
        // By principle component
        {
          data: componentData,
          type: 'component',
          xlabel
        }
      ]
      return data ? plots : []
    },
    componentWidth() {
      return (this.$refs.statePlots && this.$refs.statePlots.clientWidth) || 800
    },
    curvesWidth() {
      return Math.floor((this.componentWidth * 2) / 3)
    }
  },
  mixins: [transitionMixin]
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
