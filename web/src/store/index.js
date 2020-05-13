import Vue from 'vue'
import Vuex from 'vuex'

Vue.use(Vuex)

export default new Vuex.Store({
  state: {
    patientData: {},
    patientMutations: {},
    newClassification: {},
    elnClassification: {},
  },
  getters: {
    patientData: (state) => state.patientData,
    patientMutations: (state) => state.patientMutations,
    newClassification: (state) => state.newClassification,
    elnClassification: (state) => state.elnClassification,
    newCategory: (state) => state.newClassification.NEW_classification || '',
    elnCategory: (state) => state.elnClassification.eln_classification || '',
  },
  mutations: {
    updatePatientData(state, patientData) {
      state.patientData = { ...patientData }
    },
    updatePatientMutations(state, patientMutations) {
      state.patientMutations = { ...patientMutations }
    },
    updateNewClassification(state, response) {
      state.newClassification = response
    },
    updateElnClassification(state, response) {
      state.elnClassification = response
    },
  },
  actions: {},
})
