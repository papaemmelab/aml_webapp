<template>
  <div id="app">
    <div class="main-container">
      <nav-bar />
      <div class="router-view">
        <router-view />
      </div>
    </div>
  </div>
</template>

<script>
import NavBar from '@/components/NavBar.vue'
import { fetchAverages } from '@/utils/api'

export default {
  name: 'App',
  components: {
    NavBar,
  },
  created() {
    this.queryAverageRiskData()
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
.router-view {
  margin-top: 80px;
  padding: 40px;
}

// Temporary for figures
g.curves-axis text {
  font-size: 14px;
}
.curves-plot text {
  font-size: 20px;
}
.transition-plots .state-plot-label {
  fill: #000;
  display: none;
}
path.vertical-line {
  /* display: none; */
  stroke-dasharray: 10;
  stroke-width: 2px !important;
}
text.barYlabel-text {
  display: none;
}
.barYlabel path.domain {
  d: path("M 0 340.5 H 0.5 V 10 H 0");
}

</style>
