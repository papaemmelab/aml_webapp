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
        :disabled="!hasResults"
      >
        <state-plots v-if="hasResults" />
        <info-home v-else />
      </sui-tab-pane>

      <sui-tab-pane
        title="Contributing Factors"
        :loading="thisPatientLoading"
        :disabled="!hasResults"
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
        title="Hazard Ratios"
        class="forest-plots"
      >
        <transition-plot />
        <forest-plots />
      </sui-tab-pane>

      <sui-tab-pane
        title="Supplementary"
        class="Suplementary"
      >
        <event-summaries />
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
import ForestPlots from '@/components/ForestPlots'
import EventSummaries from '@/components/EventSummaries'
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
    EventSummaries,
    ForestPlots,
    InfoHome,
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
      'hasResults'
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
        font-size: 14px;
      }
    }
  }
}
</style>
