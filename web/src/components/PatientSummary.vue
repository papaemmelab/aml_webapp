<template>
  <div class="ui grid summary">
    <div class="four wide column">
      <table class="ui very basic collapsing celled table">
        <tbody>
          <tr>
            <td class="summary-field">New Proposal Classification</td>
            <td class="summary-value">
              <div v-if="newLoading">
                <img src="../assets/loader.gif" />
              </div>
              <div
                v-else-if="newCategory"
                :class="['ui label upper', newCategory]"
              >
                {{ newCategory }}
              </div>
            </td>
          </tr>
          <tr>
            <td class="summary-field">ELN Classification</td>
            <td class="summary-value">
              <div v-if="elnLoading">
                <img src="../assets/loader.gif" />
              </div>
              <div
                v-else-if="elnCategory"
                :class="['ui label upper', elnCategory]"
              >
                {{ elnCategory }}
              </div>
            </td>
          </tr>

          <tr v-if="Object.keys(newClassification).length">
            <td class="summary-field">Components</td>
            <td class="summary-value">
              {{ newClassification.components.join(', ') }}
            </td>
          </tr>

          <tr v-for="(fieldValue, fieldName) in patientData" :key="fieldName">
            <td v-if="fieldName in fieldDefinitions" class="summary-field">
              {{ fieldDefinitions[fieldName].label }}
            </td>
            <td v-if="fieldName in fieldDefinitions" class="summary-value">
              {{ fieldValue }} {{ fieldDefinitions[fieldName].units }}
            </td>
          </tr>

          <tr
            v-for="(mutationTypeList, mutationType) in patientMutations"
            :key="mutationType"
          >
            <td class="summary-field">{{ mutationType }} Mutations</td>
            <td class="summary-value">
              {{ displayMutationList(mutationTypeList) }}
            </td>
          </tr>
        </tbody>
      </table>
    </div>
    <div class="ten wide column">
      <div id="cohort_distribution"></div>
    </div>
  </div>
</template>

<script>
import fieldDefinitions from '@/utils/fields'
import { mutationList } from '@/utils/mutations'
import { mapGetters } from 'vuex'

export default {
  name: 'PatientSummary',
  data() {
    return {
      fieldDefinitions,
    }
  },
  computed: {
    ...mapGetters([
      'patientData',
      'patientMutations',
      'newClassification',
      'elnClassification',
      'newCategory',
      'elnCategory',
      'newLoading',
      'elnLoading',
    ]),
  },
  methods: {
    displayMutationList(mutationTypeList) {
      const mutationTexts = mutationTypeList.map((mutation) => {
        const match = mutationList.filter((m) => m.key === mutation)
        return match.length ? match[0].text : ''
      })
      return mutationTexts.join(', ')
    },
  },
}
</script>

<style lang="scss">
.ui.grid.summary {
  // color: #00113d;
  font-size: 14px;
  padding: 16px;
  font-family: DM Sans;
  td {
    color: #00113d;
    &.summary-value {
      font-weight: bold;
    }
    &.summary-field {
      min-width: 190px;
    }
  }
  .upper {
    text-transform: uppercase;
  }
}
</style>
