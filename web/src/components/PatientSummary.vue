<template>
  <div class="ui grid">
    <div class="five wide column">
      <table class="ui very basic collapsing celled table">
        <tbody>
          <tr>
            <td>
              <h4 class="ui image header">
                <div class="content">
                  New Proposal Classification
                  <div class="sub header"></div>
                </div>
              </h4>
            </td>
            <td>
              <div
                v-if="newCategory"
                :class="['ui', 'label', categoryClass[newCategory]]"
              >
                {{ newCategory.toUpperCase() }}
              </div>
            </td>
          </tr>
          <tr>
            <td>
              <h4 class="ui image header">
                <div class="content">
                  ELN Classification
                  <div class="sub header"></div>
                </div>
              </h4>
            </td>
            <td>
              <div
                v-if="elnCategory"
                :class="['ui', 'label', categoryClass[elnCategory]]"
              >
                {{ elnCategory.toUpperCase() }}
              </div>
            </td>
          </tr>

          <tr v-if="Object.keys(newClassification).length">
            <td>
              <h4 class="ui image header">
                <div class="content">
                  Components
                  <div class="sub header"></div>
                </div>
              </h4>
            </td>
            <td>
              {{ newClassification.components.join(', ') }}
            </td>
          </tr>

          <tr v-for="(fieldValue, fieldName) in patientData" :key="fieldName">
            <td v-if="fieldName in fieldDefinitions">
              <h4 class="ui image header">
                <div class="content">
                  {{ fieldDefinitions[fieldName].label }}
                  <div class="sub header"></div>
                </div>
              </h4>
            </td>
            <td v-if="fieldName in fieldDefinitions">
              {{ fieldValue }} {{ fieldDefinitions[fieldName].units }}
            </td>
          </tr>

          <tr
            v-for="(mutationTypeList, mutationType) in patientMutations"
            :key="mutationType"
          >
            <td>
              <h4 class="ui image header">
                <div class="content">
                  {{ mutationType }}
                  <div class="sub header"></div>
                </div>
              </h4>
            </td>
            <td>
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

const categoryClass = {
  favorable: 'green',
  intermediate: 'yellow',
  adverse: 'red',
}

export default {
  name: 'PatientSummary',
  data() {
    return {
      categoryClass,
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
