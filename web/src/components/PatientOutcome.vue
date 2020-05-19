<template>
  <div class="outcome">
    <!-- Patient Summary -->
    <div is="sui-header" class="summary-header">Patient Risk Assesment:</div>
    <patient-summary />
    <cohort-plots />

    <!-- Classification Info Tabs-->
    <sui-tab :menu="{ tabular: false, pointing: true }">
      <sui-tab-pane title="Patient Summary" :loading="loading">
        <state-plots />
      </sui-tab-pane>

      <sui-tab-pane title="Risk Strata" :loading="loading">
        <risk-plots />
      </sui-tab-pane>

      <sui-tab-pane title="Contributing Factors" :loading="loading">
        <p style="text-align:center;">
          <img
            src="https://aml-app.s3.amazonaws.com/static/transition.png"
            alt="transition"
            width="300"
            height="200"
          />
        </p>
        <div id="betaZ">
          <beta-z-plots />
        </div>
      </sui-tab-pane>

      <sui-tab-pane
        title="Forest Plots"
        :loading="loading"
        class="forest-plots"
      >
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
import CohortPlots from '@/components/CohortPlots'
import StatePlots from '@/components/StatePlots'
import RiskPlots from '@/components/RiskStrata'
import BetaZPlots from '@/components/BetaZPlots'
import { mapGetters } from 'vuex'

export default {
  name: 'PatientOutcome',
  components: {
    CohortPlots,
    StatePlots,
    RiskPlots,
    BetaZPlots,
    PatientSummary,
  },
  computed: {
    ...mapGetters(['newLoading', 'elnLoading']),
    loading() {
      return this.newLoading || this.elnLoading
    },
  },
}
</script>

<style lang="scss">
.outcome {
  margin: 24px;
  border: 1px solid #edeffa;

  .ui.label {
    border-radius: 2px;
    border: 1px solid transparent;
    &.favorable {
      background-color: #b0ed63;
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
  }

  .forest-plots img {
    width: 100%;
    height: auto;
  }
}
</style>
