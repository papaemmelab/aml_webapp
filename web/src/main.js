import Vue from 'vue'
import App from './App.vue'
import './registerServiceWorker'
import VueD3 from 'vue-d3'
import SuiVue from 'semantic-ui-vue'
import store from './store'
import VueDriver from 'vue-driver.js'

import { round } from './utils/filters'
import 'semantic-ui-css/semantic.min.css'
import 'driver.js/dist/driver.min.css'

Vue.config.productionTip = false
Vue.use(SuiVue)
Vue.use(VueD3)
Vue.use(VueDriver)

Vue.filter('round', round)

new Vue({
  store,
  render: (h) => h(App),
}).$mount('#app')
