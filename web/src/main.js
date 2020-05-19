import Vue from 'vue'
import App from './App.vue'
import './registerServiceWorker'
import VueD3 from 'vue-d3'
import SuiVue from 'semantic-ui-vue'
import store from './store'
import 'semantic-ui-css/semantic.min.css'

Vue.config.productionTip = false
Vue.use(SuiVue)
Vue.use(VueD3)

new Vue({
  store,
  render: (h) => h(App),
}).$mount('#app')
