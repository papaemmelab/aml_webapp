<template>
  <div>
    <h1 class="ui header">AML Risk Calculator</h1>
    <div class="ui hidden divider"></div>
    <div class="ui ordered vertical steps">
      <a class="step">
        <div class="content">
          <div class="title">Enter Clinical Variables</div>
          <div class="description">Description</div>
        </div>
      </a>
      <a class="step">
        <div class="content">
          <div class="title">Enter Genomic Mutations</div>
          <div class="description">Description</div>
        </div>
      </a>
      <a class="active step">
        <div class="content">
          <div class="title">Compute Outcome</div>
          <div class="description">Description</div>
        </div>
      </a>
    </div>
    <sui-form>
      <h4 class="ui dividing header">Clinical Information</h4>

      <div class="field">
        <label>Gender:</label>
        <div class="inline fields">
          <div class="field">
            <sui-checkbox
              radio
              v-model="data.gender"
              name="gender"
              value="male"
            />
            <label><i class="mars icon"></i>Male</label>
          </div>
          <div class="field">
            <sui-checkbox
              radio
              v-model="data.gender"
              name="gender"
              value="female"
            />
            <label><i class="venus icon"></i>Female</label>
          </div>
          <div class="field">
            <sui-checkbox
              radio
              v-model="data.gender"
              name="gender"
              value="NA"
            />
            <label><i class="genderless icon"></i>Unknown</label>
          </div>
        </div>
      </div>

      <div class="field">
        <label>AML Type:</label>
        <div class="inline fields">
          <div class="field">
            <sui-checkbox
              radio
              v-model="data.secondary"
              name="secondary"
              value="1"
            />
            <label>Primary</label>
          </div>
          <div class="field">
            <sui-checkbox
              radio
              v-model="data.secondary"
              name="secondary"
              value="2"
            />
            <label>Secondary</label>
          </div>
          <div class="field">
            <sui-checkbox
              radio
              v-model="data.secondary"
              name="secondary"
              value="3"
            />
            <label>Other</label>
          </div>
          <div class="field">
            <sui-checkbox
              radio
              v-model="data.secondary"
              name="secondary"
              value="NA"
            />
            <label>N/A</label>
          </div>
        </div>
      </div>

      <div class="field">
        <label>Antecedent of Hematological Disorder: (ex. MDS)</label>
        <div class="inline fields">
          <div class="field">
            <sui-checkbox radio v-model="data.ahd" name="ahd" value="1" />
            <label>Yes</label>
          </div>
          <div class="field">
            <sui-checkbox radio v-model="data.ahd" name="ahd" value="0" />
            <label>No</label>
          </div>
          <div class="field">
            <sui-checkbox radio v-model="data.ahd" name="ahd" value="NA" />
            <label>Unknown</label>
          </div>
        </div>
      </div>

      <div class="field">
        <label>Age at Diagnosis:</label>
        <div class="inline fields">
          <div class="eight wide field">
            <input
              type="number"
              v-model="data.age"
              name="age"
              placeholder="Enter Age"
            />
          </div>
          <div class="eight wide field">
            <span><i>years</i> [0-120]</span>
          </div>
        </div>
      </div>

      <div class="field">
        <label>White Cell Count:</label>
        <div class="inline fields">
          <div class="eight wide field">
            <input
              v-model="data.wbc"
              type="number"
              name="wbc"
              step="0.1"
              placeholder="Enter Value"
            />
          </div>
          <div class="eight wide field">
            <span><i>1e-9/l</i> [0.2-532.7]</span>
          </div>
        </div>
      </div>

      <div class="field">
        <label>Platelet Count:</label>
        <div class="inline fields">
          <div class="eight wide field">
            <input
              v-model="data.plt"
              type="number"
              name="plt"
              step="0.1"
              placeholder="Enter Value"
            />
          </div>
          <div class="eight wide field">
            <span><i>1e-9/l</i> [2-2000]</span>
          </div>
        </div>
      </div>

      <div class="field">
        <label>Bone Marrow Blasts</label>
        <div class="inline fields">
          <div class="eight wide field">
            <input
              v-model="data.bm_blasts"
              type="number"
              name="bm_blasts"
              step="0.1"
              placeholder="Enter Value"
            />
          </div>
          <div class="eight wide field">
            <span><i>%</i> [0-100]</span>
          </div>
        </div>
      </div>

      <div class="field">
        <label>Hemoglobin</label>
        <div class="inline fields">
          <div class="eight wide field">
            <input
              v-model="data.hb"
              type="number"
              name="hb"
              step="0.1"
              placeholder="Enter Value"
            />
          </div>
          <div class="eight wide field">
            <span><i>g/dl</i> [2.5-17.6]</span>
          </div>
        </div>
      </div>

      <div class="field">
        <label>Performance (ECOG):</label>
        <div class="inline fields">
          <div class="field">
            <sui-checkbox
              radio
              v-model="data.perf_status"
              name="perf_status"
              value="0"
            />
            <label>0</label>
          </div>
          <div class="field">
            <sui-checkbox
              radio
              v-model="data.perf_status"
              name="perf_status"
              value="1"
            />
            <label>1</label>
          </div>
          <div class="field">
            <sui-checkbox
              radio
              v-model="data.perf_status"
              name="perf_status"
              value="2"
            />
            <label>2</label>
          </div>

          <div class="field">
            <sui-checkbox
              radio
              v-model="data.perf_status"
              name="perf_status"
              value="3"
            />
            <label>3</label>
          </div>
          <div class="field">
            <sui-checkbox
              radio
              v-model="data.perf_status"
              name="perf_status"
              value="4"
            />
            <label>4</label>
          </div>
          <div class="field">
            <sui-checkbox
              radio
              v-model="data.perf_status"
              name="perf_status"
              value="NA"
            />
            <label>N/A</label>
          </div>
        </div>
      </div>

      <h4 class="ui dividing header">
        Known Driver Mutations
      </h4>

      <div
        v-for="mutationType in Object.keys(mutations)"
        :key="mutationType"
        class="mutation-fields"
      >
        <label>{{ mutationType }}</label>
        <sui-dropdown
          fluid
          multiple
          search
          :options="mutations[mutationType]"
          :placeholder="`Add ${mutationType}`"
          selection
          v-model="selectedMutations[mutationType]"
        />
      </div>

      <sui-message error :visible="hasErrors">
        <p
          v-for="({ label, min, max, units }, fieldName) in validationErrors"
          :key="fieldName"
        >
          <b>Invalid {{ label }}: {{ data[fieldName] }} {{ units }}. </b>
          Please select a value between {{ min }} and {{ max }} {{ units }}.
        </p>
      </sui-message>

      <div is="sui-button" class="ui button calculate" @click="computeOutcome">
        Calculate Patient Outcome
      </div>
      <div is="sui-button" class="ui button basic reset" @click="resetForm">
        Reset
      </div>
    </sui-form>
  </div>
</template>

<script>
import Vue from 'vue'
import _ from 'lodash'
import fieldDefinitions from '@/utils/fields'
import mutations from '@/utils/mutations'
import { newClassify, elnClassify, averageRisk } from '@/utils/api'

export default {
  name: 'PatientInput',
  data() {
    return {
      mutations,
      data: this.getDefaults(),
      validationErrors: {},
      fieldsToValidate: _.pickBy(fieldDefinitions, (i) => i.validation),
      selectedMutations: {},
    }
  },
  computed: {
    hasErrors() {
      return !!Object.keys(this.validationErrors).length
    },
  },
  methods: {
    getDefaults() {
      return Object.fromEntries(
        Object.entries(fieldDefinitions).map(([fieldName, prop]) => [
          fieldName,
          prop.default,
        ])
      )
    },
    resetForm() {
      this.data = this.getDefaults()
      this.validateFields()
    },
    computeOutcome() {
      this.validateFields()
      if (!this.hasErrors) {
        // Clean empty fields
        const formData = Object.fromEntries(
          Object.entries(this.data).filter(
            ([, value]) => value && value !== 'NA'
          )
        )

        // Update objects in store
        this.$store.commit('updatePatientData', formData)
        this.$store.commit('updatePatientMutations', this.selectedMutations)
        this.$store.commit('setElnLoading', true)
        this.$store.commit('setNewLoading', true)

        _.flatten(Object.values(this.selectedMutations)).forEach((mutation) => {
          formData[mutation] = 1
        })

        // Create queries
        elnClassify(formData)
          .then((response) =>
            this.$store.commit('updateElnClassification', response)
          )
          .finally(() => this.$store.commit('setElnLoading', false))
        newClassify(formData)
          .then((response) =>
            this.$store.commit('updateNewClassification', response)
          )
          .finally(() => this.$store.commit('setNewLoading', false))
        averageRisk()
          .then((response) => 
            this.$store.commit('updateAverageRisk', response)
          )
          .finally(() => this.$store.commit('setAverageLoading', false))
      }
    },
    validateFields() {
      this.validationErrors = {}
      Object.entries(this.fieldsToValidate).forEach(
        ([fieldName, fieldValues]) => {
          const { min, max } = fieldValues
          const value = Number(this.data[fieldName])
          if (value && (value < min || value > max)) {
            Vue.set(this.validationErrors, fieldName, fieldValues)
          }
        }
      )
    },
  },
}
</script>

<style lang="scss">
.mutation-fields .ui.label {
  font-weight: 200;
  color: white;
  background: #db2828;
}
</style>
