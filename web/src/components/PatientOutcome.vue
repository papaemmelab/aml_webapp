<template>
  <div class="outcome">
    <!-- Patient Summary -->
    <div
      is="sui-header"
      class="summary-header"
    >
      <i
        class="angle double left icon"
        @click="$store.commit('toggleSidebar')"
      ></i>
      Patient Summary:
    </div>
    <div class="patient-summary">
      <patient-summary />
    </div>

    <!-- Classification Info Tabs-->
    <sui-tab
      :menu="{ tabular: false, attached: true }"
      class="outcome-tabs"
    >
      <sui-tab-pane
        title="Patient Risk Assessment"
        :loading="loading"
        :disabled="!hasPatientClassification"
      >
        <state-plots v-if="hasPatientClassification" />
        <info-home v-else />
      </sui-tab-pane>

      <sui-tab-pane
        title="Contributing Factors"
        :loading="loading"
        :disabled="!hasPatientClassification"
      >
        <transition-plot />
        <beta-z-plots />
      </sui-tab-pane>

      <sui-tab-pane
        title="Risk Strata"
        :loading="averageLoading"
      >
        <risk-plots />
      </sui-tab-pane>

      <sui-tab-pane
        title="Forest Plots"
        :loading="loading"
        class="forest-plots"
      >
        <transition-plot />
        <img
          v-for="i in [1, 2, 3, 4, 5]"
          :key="i"
          :src="`https://aml-app.s3.amazonaws.com/static/forest_plot_${i}.png`"
          alt="forest_plots"
          width="1200"
          height="700"
        />
      </sui-tab-pane>
    </sui-tab>
  </div>
</template>

<script>
import PatientSummary from '@/components/PatientSummary'
import StatePlots from '@/components/StatePlots'
import RiskPlots from '@/components/RiskStrata'
import BetaZPlots from '@/components/BetaZPlots'
import TransitionPlot from '@/components/TransitionPlot'
import InfoHome from '@/components/InfoHome'
import { mapGetters } from 'vuex'
import { fetchAverages } from '@/utils/api'

export default {
  name: 'PatientOutcome',
  components: {
    StatePlots,
    RiskPlots,
    BetaZPlots,
    PatientSummary,
    TransitionPlot,
    InfoHome
  },
  created() {
    this.queryAverageRiskData()
  },
  computed: {
    ...mapGetters([
      'thisPatientLoading',
      'elnLoading',
      'newLoading',
      'averageLoading',
      'hasPatientClassification'
    ]),
    loading() {
      return this.thisPatientLoading || this.elnLoading || this.newLoading
    }
  },
  methods: {
    queryAverageRiskData() {
      this.$store.commit('setAverageLoading', true)
      fetchAverages()
        .then(response => this.$store.commit('updateAverageRisk', response))
        .finally(() => this.$store.commit('setAverageLoading', false))
    }
  }
}
</script>

<style lang="scss">
.outcome {
  margin: 24px;

  .ui.label {
    border-radius: 2px;
    border: 1px solid transparent;
    &.favorable {
      background-color: #039616;
      color: white;
    }
    &.intermediate {
      background-color: #f2994a;
      color: white;
    }
    &.adverse {
      background-color: #eb5757;
      color: white;
    }
    & {
      background-color: #2e68bd;
      color: white;
    }
  }

  .ui.button.blue {
    background-color: #2e68bd;
    &:hover {
      background-color: rgba(46, 104, 189, 0.8);
    }
  }

  .ui.header.summary-header {
    background: #f6f9ff;
    border: 1px solid #edeffa;
    border-radius: 4px 4px 0px 0px;
    color: #00113d;
    font-family: DM Sans;
    font-size: 22px;
    padding: 16px;
    margin: 0px;
    i {
      cursor: pointer;
      font-size: 16px;
      vertical-align: baseline;
    }
  }

  .forest-plots img {
    width: 100%;
    height: auto;
  }

  .patient-summary {
    display: flex;
    justify-content: space-between;
    border: 1px solid #edeffa;
    margin-bottom: 24px;
  }

  .outcome-tabs {
    // zoom: 90%;
    .ui.menu.attached,
    .ui.tab {
      border: 1px solid #edeffa;
    }
    .ui.menu .item {
      color: #7d859b;
      background: #f6f9ff;
      height: 50px;
      &.active {
        color: #1e4781;
        background: white;
        font-weight: bold;
      }
      span {
        font-family: DM Sans;
        font-size: 16px;
      }
    }
  }
}
</style>
