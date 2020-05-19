<template>
  <div id="risk-plots">
    <sui-button-group>
      <sui-button
        @click="timeFromDiagnosis = true; updateBarPlots(1)"
        :class="[timeFromDiagnosis ? 'blue' : '']"
      >from Diagnosis</sui-button>
      <sui-button-or />
      <sui-button
        @click="timeFromDiagnosis = false; updateBarPlots(1)"
        :class="[!timeFromDiagnosis ? 'blue' : '']"
      >from CR</sui-button>
    </sui-button-group>

    <div></div>

    <sui-button-group>
      <sui-button
        @click="risk = 'favorable'; updateBarPlots(1)"
        :class="[risk === 'favorable' ? 'blue' : '']"
      >Favorable</sui-button>
      <sui-button-or />
      <sui-button
        @click="risk = 'intermediate'; updateBarPlots(1)"
        :class="[risk === 'intermediate' ? 'blue' : '']"
      >Intermediate</sui-button>
      <sui-button-or />
      <sui-button
        @click="risk = 'adverse'; updateBarPlots(1)"
        :class="[risk === 'adverse' ? 'blue' : '']"
      >Adverse</sui-button>
    </sui-button-group>

    <div id="eln-chart">
      <h2 class="title">
        Average patient in ELN classification
      </h2>
    </div>

    <div id="new-chart">
      <h2 class="title">
        Average patient in NEW classification
      </h2>
    </div>
  </div>
</template>

<script>
import { mapGetters } from "vuex";
import transitionMixin from "@/mixins/transition";
import {
  statesMap,
  updatedStatesMap,
  colorMap,
  margin,
  width,
  height
} from "@/mixins/constants";

const selectorsMap = {
  eln: "#eln-chart",
  new: "#new-chart"
};

export default {
  name: "RiskPlots",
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
      selector: "#risk-plots",
      timeFromDiagnosis: true,
      risk: 'favorable',
      elements: {
        eln: {},
        new: {}
      }
    };
  },
  mounted() {
    this.renderPlots();
  },
  watch: {
    plots() {
      this.renderPlots();
    }
  },
  computed: {
    ...mapGetters(["averageRisk"]),
    plots() {
      const data = this.averageRisk;
      const xlabel = this.timeFromDiagnosis ? "Diagnosis" : "CR";
      const elnData =
        xlabel === "Diagnosis" ? data[`ELN_${this.risk}_diagnosis`] : data[`ELN_${this.risk}_CR`];
      const newData =
        xlabel === "Diagnosis" ? data[`NEW_${this.risk}_diagnosis`] : data[`NEW_${this.risk}_CR`];

      const plots = [
        // ELN classification
        {
          data: elnData,
          type: "eln",
          xlabel
        },
        // NEW classification
        {
          data: newData,
          type: "new",
          xlabel
        }
      ];
      return data ? plots : [];
    }
  },
  mixins: [transitionMixin],
  methods: {}
};
</script>

<style lang="scss"></style>
