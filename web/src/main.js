import Vue from 'vue'
import App from './App.vue'
import './registerServiceWorker'
import VueD3 from 'vue-d3'
import SuiVue from 'semantic-ui-vue'
import store from './store'
import Driver from 'driver.js'
import { round } from './utils/filters'
import 'semantic-ui-css/semantic.min.css'
import 'driver.js/dist/driver.min.css'

Vue.config.productionTip = false
Vue.use(SuiVue)
Vue.use(VueD3)
Vue.filter('round', round)

const driver = new Driver({
  opacity: 0.75,
  allowClose: false,
})
Vue.prototype.$driver = driver

new Vue({
  store,
  render: (h) => h(App),
}).$mount('#app')
