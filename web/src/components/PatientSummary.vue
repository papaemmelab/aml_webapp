<template>
  <sui-grid
    class="summary"
    :columns="3"
  >
    <sui-grid-row>
      <!-- Classifications -->
      <sui-grid-column>
        <h4 class="summary-subheader">New Proposal Classification</h4>
        <div class="summary-content">
          <div v-if="newLoading">
            <img src="../assets/loader.gif" />
          </div>
          <div
            v-else-if="newCategory"
            :class="['ui label upper', newCategory]"
          >{{ newCategory }}</div>
        </div>
      </sui-grid-column>

      <sui-grid-column>
        <h4 class="summary-subheader">ELN Classification</h4>
        <div class="summary-content">
          <div v-if="elnLoading">
            <img src="../assets/loader.gif" />
          </div>
          <div
            v-else-if="elnCategory"
            :class="['ui label upper', elnCategory]"
          >{{ elnCategory }}</div>
        </div>
      </sui-grid-column>
      <sui-grid-column>
        <h4 class="summary-subheader">Principle Component</h4>
        <div class="summary-content">
          <div v-if="newLoading">
            <img src="../assets/loader.gif" />
          </div>
          <div
            v-else-if="newPrincipleComponent"
            :class="['ui label upper', newPrincipleComponent]"
          >{{ newPrincipleComponent.replace(/_/g, ' ') }}</div>
        </div>
      </sui-grid-column>
    </sui-grid-row>


    <sui-grid-row>
      <!-- Clinical Fields -->
      <sui-grid-column
        v-for="(fieldValue, fieldName) in patientData"
        :key="fieldName"
        v-show="fieldName in fieldDefinitions"
      >
        <span
          v-if="fieldName in fieldDefinitions"
          class="summary-field"
        >{{ fieldDefinitions[fieldName].label }}:</span>
        <span
          v-if="fieldName in fieldDefinitions"
          class="summary-value"
        >{{ fieldValue }} {{ fieldDefinitions[fieldName].units }}</span>
      </sui-grid-column>

      <!-- Mutations -->
      <sui-grid-column
        v-for="(mutationTypeList, mutationType) in patientMutations"
        :key="mutationType"
        v-show="mutationTypeList.length"
      >
        <span class="summary-field">{{ mutationType }} Mutations:</span>
        <span class="summary-value">{{ displayMutationList(mutationTypeList) }}</span>
      </sui-grid-column>
    </sui-grid-row>

    <!-- Cohort Plots -->
    <sui-grid-row class="cohort-row">
      <span class="cohort-title">Cohort Distribution (n=3569)</span>
      <cohort-plots />
    </sui-grid-row>
  </sui-grid>
</template>

<script>
import CohortPlots from '@/components/CohortPlots'
import fieldDefinitions from '@/utils/fields'
import { mutationList } from '@/utils/mutations'
import { mapGetters } from 'vuex'

export default {
  name: 'PatientSummary',
  data() {
    return {
      fieldDefinitions
    }
  },
  components: {
    CohortPlots
  },
  computed: {
    ...mapGetters([
      'patientData',
      'patientMutations',
      'thisPatient',
      'newClassification',
      'elnClassification',
      'newCategory',
      'elnCategory',
      'newPrincipleComponent',
      'thisPatientLoading',
      'elnLoading',
      'newLoading'
    ]),
    filteredPatientMutations() {
      return this.patientMutations
    }
  },
  methods: {
    displayMutationList(mutationTypeList) {
      const mutationTexts = mutationTypeList.map(mutation => {
        const match = mutationList.filter(m => m.key === mutation)
        return match.length ? match[0].text : ''
      })
      return mutationTexts.join(', ')
    }
  }
}
</script>

<style lang="scss">
.ui.grid.summary {
  font-size: 14px;
  padding: 14px;
  font-family: DM Sans;
  td,
  span {
    color: #00113d;
    &.summary-value {
      display: inline-block;
      font-weight: bold;
      min-width: 120px;
      margin-right: 8px;
    }
    &.summary-field {
      min-width: 190px;
      margin-right: 8px;
    }
  }
  h4.summary-subheader, div.summary-content {
    color: #00113d;
    font-weight: bold;
    min-width: 120px;
    text-align: center;
    margin-bottom: 4px;
  }
  .row {
    padding: 0;
    .column {
      margin-top: 0;
      margin-bottom: 0;
      border-top: 0px solid #edeffa;
      border-bottom: 1px solid #edeffa;
      padding-top: 14px;
      padding-bottom: 14px;
      line-height: 28px;
    }
    &:last-child {
      border-top: 1px solid #edeffa;
      margin: -1px;
    }
  }
  .upper {
    text-transform: uppercase;
  }
  span.cohort-title {
    font-weight: bold;
    min-width: 120px;
    margin-right: 8px;
    padding: 14px;
  }
  .cohort-row {
    justify-content: center;
  }
}
</style>
