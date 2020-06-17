import Vue from 'vue'
import Vuex from 'vuex'

Vue.use(Vuex)

export default new Vuex.Store({
  state: {
    patientData: {},
    patientMutations: {},
    newClassification: {},
    elnClassification: {},
    averageRisk: {},
    newLoading: false,
    elnLoading: false,
    averageLoading: false,
    isSidebarVisible: true,
  },
  getters: {
    patientData: (state) => state.patientData,
    patientMutations: (state) => state.patientMutations,
    newClassification: (state) => state.newClassification,
    averageRisk: (state) => state.averageRisk,
    elnClassification: (state) => state.elnClassification,
    newCategory: (state) => state.newClassification.NEW_classification || '',
    elnCategory: (state) => state.elnClassification.eln_classification || '',
    newLoading: (state) => state.newLoading,
    elnLoading: (state) => state.elnLoading,
    averageLoading: (state) => state.averageLoading,
    isSidebarVisible: (state) => state.isSidebarVisible,
    hasPatientClassification: (state) =>
      !!Object.keys(state.newClassification).length,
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
    updateAverageRisk(state, response) {
      state.averageRisk = response
    },
    setNewLoading(state, value) {
      state.newLoading = value
    },
    setElnLoading(state, value) {
      state.elnLoading = value
    },
    setAverageLoading(state, value) {
      state.averageLoading = value
    },
    toggleSidebar(state) {
      state.isSidebarVisible = !state.isSidebarVisible
    },
  },
  actions: {},
})
