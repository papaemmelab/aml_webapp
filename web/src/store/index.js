import Vue from 'vue'
import Vuex from 'vuex'

Vue.use(Vuex)

export default new Vuex.Store({
  state: {
    patientData: {},
    patientMutations: {},
    newClassification: {},
    elnClassification: {},
    newLoading: false,
    elnLoading: false,
  },
  getters: {
    patientData: (state) => state.patientData,
    patientMutations: (state) => state.patientMutations,
    newClassification: (state) => state.newClassification,
    elnClassification: (state) => state.elnClassification,
    newCategory: (state) => state.newClassification.NEW_classification || '',
    elnCategory: (state) => state.elnClassification.eln_classification || '',
    newLoading: (state) => state.newLoading,
    elnLoading: (state) => state.elnLoading,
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
    setNewLoading(state, value) {
      state.newLoading = value
    },
    setElnLoading(state, value) {
      state.elnLoading = value
    },
  },
  actions: {},
})
