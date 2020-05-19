<template>
  <sui-container fluid>
    <!-- Patient Summary -->
    <h2 class="grey--text">Patient Risk Assesment:</h2>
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

      <sui-tab-pane title="Forest Plots" :loading="loading">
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
  </sui-container>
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
