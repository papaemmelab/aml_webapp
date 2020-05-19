<template>
  <div id="risk-plots" class="transition-plots">
    <sui-button-group>
      <sui-button
        @click="
          timeFromDiagnosis = true
          updateBarPlots(1)
        "
        :class="[timeFromDiagnosis ? 'active' : 'inactive']"
        >from Diagnosis</sui-button
      >
      <sui-button
        @click="
          timeFromDiagnosis = false
          updateBarPlots(1)
        "
        :class="[!timeFromDiagnosis ? 'active' : 'inactive']"
        >from CR</sui-button
      >
    </sui-button-group>

    <sui-button-group>
      <sui-button
        @click="
          risk = 'favorable'
          updateBarPlots(1)
        "
        :class="[risk === 'favorable' ? 'active' : 'inactive']"
        >Favorable</sui-button
      >
      <sui-button
        @click="
          risk = 'intermediate'
          updateBarPlots(1)
        "
        :class="[risk === 'intermediate' ? 'active' : 'inactive']"
        >Intermediate</sui-button
      >
      <sui-button
        @click="
          risk = 'adverse'
          updateBarPlots(1)
        "
        :class="[risk === 'adverse' ? 'active' : 'inactive']"
        >Adverse</sui-button
      >
    </sui-button-group>

    <h2 class="title">
      Average
      <span :class="['ui label title-label', risk]">{{ risk }}</span>
      Patient in ELN Classification
    </h2>
    <div id="eln-chart" class="center-flex"></div>

    <h2 class="title">
      Average
      <span :class="['ui label title-label', risk]">{{ risk }}</span>
      Patient in New Classification
    </h2>

    <div id="new-chart" class="center-flex"></div>
  </div>
</template>

<script>
import { mapGetters } from 'vuex'
import transitionMixin from '@/mixins/transition'

const selectorsMap = {
  eln: '#eln-chart',
  new: '#new-chart',
}

export default {
  name: 'RiskPlots',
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
      selector: '#risk-plots',
      timeFromDiagnosis: true,
      risk: 'favorable',
      elements: {
        eln: {},
        new: {},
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
    ...mapGetters(['averageRisk']),
    plots() {
      const data = this.averageRisk
      const xlabel = this.timeFromDiagnosis ? 'Diagnosis' : 'CR'
      const elnData =
        xlabel === 'Diagnosis'
          ? data[`ELN_${this.risk}_diagnosis`]
          : data[`ELN_${this.risk}_CR`]
      const newData =
        xlabel === 'Diagnosis'
          ? data[`NEW_${this.risk}_diagnosis`]
          : data[`NEW_${this.risk}_CR`]

      const plots = [
        // ELN classification
        {
          data: elnData,
          type: 'eln',
          xlabel,
        },
        // NEW classification
        {
          data: newData,
          type: 'new',
          xlabel,
        },
      ]
      return data ? plots : []
    },
  },
  mixins: [transitionMixin],
}
</script>

<style lang="scss"></style>
