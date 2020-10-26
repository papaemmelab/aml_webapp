import Vue from 'vue'
import App from './App.vue'
import './registerServiceWorker'
import VueD3 from 'vue-d3'
import SuiVue from 'semantic-ui-vue'
import store from './store'
import router from './router'
import Driver from 'driver.js'
import { round } from './utils/filters'
import 'semantic-ui-css/semantic.min.css'
import 'driver.js/dist/driver.min.css'
import config from '@/utils/config'

Vue.config.productionTip = false
Vue.use(SuiVue)
Vue.use(VueD3)
Vue.filter('round', round)

const driver = new Driver({
  opacity: 0.75,
  allowClose: false,
})
Vue.prototype.$driver = driver
Vue.prototype.$config = config

// Great Blue #05122D
// MSK Blue #2e68bd
new Vue({
  store,
  router,
  render: (h) => h(App),
}).$mount('#app')
