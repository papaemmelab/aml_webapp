import Vue from 'vue'
import VueRouter from 'vue-router'
import Home from '@/views/Home.vue'
import Calculator from '@/views/Calculator.vue'
import Supplementary from '@/views/Supplementary.vue'

import RiskPlots from '@/components/RiskStrata'

Vue.use(VueRouter)

export default new VueRouter({
  mode: 'history',
  routes: [
    {
      path: '/home',
      name: 'home',
      component: Home,
    },
    {
      path: '/supplementary',
      name: 'supplementary',
      component: Supplementary,
    },
    {
      path: '/stratification',
      name: 'stratification',
      component: RiskPlots,
    },
    {
      path: '/calculator',
      name: 'calculator',
      component: Calculator,
    },
  ],
})
