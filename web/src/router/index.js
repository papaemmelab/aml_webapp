import Vue from 'vue'
import VueRouter from 'vue-router'
import Home from '@/views/Home.vue'
import Calculator from '@/views/Calculator.vue'

import EventSummaries from '@/components/EventSummaries'
import RiskPlots from '@/components/RiskStrata'

Vue.use(VueRouter)

export default new VueRouter({
  mode: 'history',
  routes: [
    {
      path: '/',
      name: 'home',
      component: EventSummaries,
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
