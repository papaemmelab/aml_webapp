import Vue from 'vue'
import VueD3 from 'vue-d3'
import App from './App.vue'
import './registerServiceWorker'
import SuiVue from 'semantic-ui-vue'

Vue.config.productionTip = false
Vue.use(SuiVue)
Vue.use(VueD3)

new Vue({
  render: (h) => h(App),
}).$mount('#app')
