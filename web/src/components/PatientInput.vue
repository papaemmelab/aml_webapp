<template>
  <div id="welcome-step" class="form-container">
    <sui-form >

      <div is="sui-header" @click.stop="start">
        Clinical Information
        <!-- <sui-button basic primary circular icon="question" /> -->
      </div>

      <div class="input-fields">

        <div id="gender-step">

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
                <i class="mars icon"></i>Male
              </div>
              <div class="field">
                <sui-checkbox
                  radio
                  v-model="data.gender"
                  name="gender"
                  value="female"
                />
                <i class="venus icon"></i>Female
              </div>
              <div class="field">
                <sui-checkbox
                  radio
                  v-model="data.gender"
                  name="gender"
                  value="NA"
                />
                <i class="genderless icon"></i>Unknown
              </div>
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
                  label="Primary"
                  name="secondary"
                  value="1"
                />
              </div>
              <div class="field">
                <sui-checkbox
                  radio
                  v-model="data.secondary"
                  label="Secondary"
                  name="secondary"
                  value="2"
                />
              </div>
              <div class="field">
                <sui-checkbox
                  radio
                  v-model="data.secondary"
                  label="Other"
                  name="secondary"
                  value="3"
                />
              </div>
              <div class="field">
                <sui-checkbox
                  radio
                  v-model="data.secondary"
                  label="N/A"
                  name="secondary"
                  value="NA"
                />
              </div>
            </div>
          </div>

          <div class="field">
            <label>Antecedent of Hematological Disorder: (ex. MDS)</label>
            <div class="inline fields">
              <div class="field">
                <sui-checkbox
                  radio
                  v-model="data.ahd"
                  label="Yes"
                  name="ahd"
                  value="1"
                />
              </div>
              <div class="field">
                <sui-checkbox
                  radio
                  v-model="data.ahd"
                  label="No"
                  name="ahd"
                  value="0"
                />
              </div>
              <div class="field">
                <sui-checkbox
                  radio
                  v-model="data.ahd"
                  label="Unknown"
                  name="ahd"
                  value="NA"
                />
              </div>
            </div>
          </div>

        <div id="age-step">
          <sui-form-field :error="'age' in validationErrors">
          <label>Age at Diagnosis:</label>
          <div class="inline fields">
            <div class="eight wide field">
              <input
                type="number"
                v-model="data.age"
                name="age"
                placeholder="Enter Age"
                @blur="validateFields"
              />
            </div>
            <div class="eight wide field">
              <span class="field-units">
                <i>years</i> [0-120]
              </span>
            </div>
          </div>
          </sui-form-field>
        </div>

        <sui-form-field :error="'wbc' in validationErrors">
          <label>White Cell Count:</label>
          <div class="inline fields">
            <div class="eight wide field">
              <input
                v-model="data.wbc"
                type="number"
                name="wbc"
                step="0.1"
                placeholder="Enter Value"
                @blur="validateFields"
              />
            </div>
            <div class="eight wide field">
              <span class="field-units">
                <i>1e-9/l</i> [0.2-532.7]
              </span>
            </div>
          </div>
        </sui-form-field>

        <sui-form-field :error="'plt' in validationErrors">
          <label>Platelet Count:</label>
          <div class="inline fields">
            <div class="eight wide field">
              <input
                v-model="data.plt"
                type="number"
                name="plt"
                step="0.1"
                placeholder="Enter Value"
                @blur="validateFields"
              />
            </div>
            <div class="eight wide field">
              <span class="field-units">
                <i>1e-9/l</i> [2-2000]
              </span>
            </div>
          </div>
        </sui-form-field>

        <sui-form-field :error="'bm_blasts' in validationErrors">
          <label>Bone Marrow Blasts:</label>
          <div class="inline fields">
            <div class="eight wide field">
              <input
                v-model="data.bm_blasts"
                type="number"
                name="bm_blasts"
                step="0.1"
                placeholder="Enter Value"
                @blur="validateFields"
              />
            </div>
            <div class="eight wide field">
              <span class="field-units">
                <i>%</i> [0-100]
              </span>
            </div>
          </div>
        </sui-form-field>

        <sui-form-field :error="'hb' in validationErrors">
          <label>Hemoglobin:</label>
          <div class="inline fields">
            <div class="eight wide field">
              <input
                v-model="data.hb"
                type="number"
                name="hb"
                step="0.1"
                placeholder="Enter Value"
                @blur="validateFields"
              />
            </div>
            <div class="eight wide field">
              <span class="field-units">
                <i>g/dl</i> [2.5-17.6]
              </span>
            </div>
          </div>
        </sui-form-field>

        <div class="field">
          <label>Performance (ECOG):</label>
          <div class="inline fields">
            <div class="field">
              <sui-checkbox
                radio
                v-model="data.perf_status"
                label="0"
                name="perf_status"
                value="0"
              />
            </div>
            <div class="field">
              <sui-checkbox
                radio
                v-model="data.perf_status"
                label="1"
                name="perf_status"
                value="1"
              />
            </div>
            <div class="field">
              <sui-checkbox
                radio
                v-model="data.perf_status"
                label="2"
                name="perf_status"
                value="2"
              />
            </div>

            <div class="field">
              <sui-checkbox
                radio
                v-model="data.perf_status"
                label="3"
                name="perf_status"
                value="3"
              />
            </div>
            <div class="field">
              <sui-checkbox
                radio
                v-model="data.perf_status"
                label="4"
                name="perf_status"
                value="4"
              />
            </div>
            <div class="field">
              <sui-checkbox
                radio
                v-model="data.perf_status"
                label="N/A"
                name="perf_status"
                value="NA"
              />
            </div>
          </div>
        </div>

        <div id="molecular-step">
          <div is="sui-header">Known Driver Mutations</div>

          <div
            v-for="mutationType in Object.keys(mutations)"
            :key="mutationType"
            class="mutation-fields field"
          >
            <label>{{ mutationType }}:</label>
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
        </div>

        <sui-message
          error
          :visible="hasErrors"
        >
          <p
            v-for="({ label, min, max, units }, fieldName) in validationErrors"
            :key="fieldName"
          >
            <b>Invalid {{ label }}: {{ data[fieldName] }} {{ units }}.</b>
            Please select a value between {{ min }} and {{ max }} {{ units }}.
          </p>
        </sui-message>

        <div
          id="calculate-step"
          is="sui-button"
          :class="[
          'ui button calculate',
          elnLoading || thisPatientLoading ? 'loading' : '',
        ]"
          @click="computeOutcome"
          :disabled="disabled"
        >Calculate Patient Outcome</div>
        <div
          is="sui-button"
          class="ui button reset"
          @click="resetForm"
        >Reset</div>
      </div>
    </sui-form>
  </div>
</template>

<script>
import Vue from 'vue'
import _ from 'lodash'
import fieldDefinitions from '@/utils/fields'
import mutations from '@/utils/mutations'
import { predict, newClassify, elnClassify } from '@/utils/api'
import { mapGetters } from 'vuex'
import Driver from 'driver.js'

const driver = new Driver({
  opacity: 0.75,
  allowClose: false
})

export default {
  name: 'PatientInput',
  data() {
    return {
      mutations,
      data: this.getDefaults(),
      validationErrors: {},
      fieldsToValidate: _.pickBy(fieldDefinitions, i => i.validation),
      selectedMutations: {}
    }
  },
  mounted() {
    driver.defineSteps([
      {
        element: '#welcome-step',
        popover: {
          className: 'first-step-popover-class',
          title: 'Welcome to the AML Calculator Demo',
          description: `
            The AML Risk Model is run on Patient Clinical attributes.
            The first step is to input any known data.
          `,
          position: 'right',
          offset: 40,
        }
      },
      {
        element: '#gender-step',
        popover: {
          title: 'Select Gender if known',
          description: `
            Every field is optional, but the model accuracy relies on more
            complete data. Select one option, as an example.
          `,
          position: 'right'
        }
      },
      {
        element: '#age-step',
        popover: {
          title: `Enter patient's age`,
          description: `
            The model accounts for certain ranges, i.e. from 0 to 120 years.
            You will get a validation error if the value it's ouside the range
          `,
          position: 'right'
        }
      },
      {
        element: '#molecular-step',
        popover: {
          title: `Enter patient's molecular results`,
          description: `
            These are classified as Genetic (SNVs or indels),
            CNA (Copy-Number Alterations), and Fusions. The input allows you to scroll
            and click to add more than 1 choices, or type a substring to search and
            filter the available choices. Type TP in Genetic to see some matches.
          `,
          position: 'right'
        }
      },
      {
        element: '#calculate-step',
        popover: {
          title: `Calculate and get the patient's risk Model`,
          description: `
            If there're not validation errors, hit the button 'Calculate' to get
            the patient risk classification and its main risk component.

            And please be patient! This can take up to 8 seconds.
          `,
          position: 'right-bottom'
        }
      },
      {
        element: '#classification-eln',
        popover: {
          title: `Wait for Classification to be returned`,
          description: `
            You will see both ELN and Yanis et al. Classification results,
            according the patient's data.
          `,
          position: 'left'
        }
      },
    ])
  },
  computed: {
    ...mapGetters(['thisPatientLoading', 'elnLoading']),
    hasErrors() {
      return !!Object.keys(this.validationErrors).length
    },
    disabled() {
      return this.elnLoading || this.thisPatientLoading || this.hasErrors
    }
  },
  methods: {
    getDefaults() {
      return Object.fromEntries(
        Object.entries(fieldDefinitions).map(([fieldName, prop]) => [
          fieldName,
          prop.default
        ])
      )
    },
    resetForm() {
      this.data = this.getDefaults()
      this.validateFields()
    },
    computeOutcome() {
      if (!this.disabled) {
        // this.$store.commit('setElnLoading', true)
        // this.$store.commit('setNewLoading', true)
        // this.$store.commit('setThisPatientLoading', true)

        // Clean Empty input fields
        const formData = Object.fromEntries(
          Object.entries(this.data).filter(
            ([, value]) => value && value !== 'NA'
          )
        )

        // Clean Non-Valid Mutations from Selection Dropdown
        Object.entries(this.selectedMutations).forEach(
          ([mutationType, mutationList]) => {
            this.selectedMutations[mutationType] = mutationList.filter(
              mutation => {
                if (
                  this.mutations[mutationType]
                    .map(i => i.key)
                    .includes(mutation)
                ) {
                  formData[mutation] = 1
                  return true
                } else {
                  return false
                }
              }
            )
          }
        )

        // Update objects in store
        this.$store.commit('updatePatientData', formData)
        this.$store.commit('updatePatientMutations', this.selectedMutations)

        // Create queries
        // elnClassify(formData)
        //   .then(response =>
        //     this.$store.commit('updateElnClassification', response)
        //   )
        //   .finally(() => this.$store.commit('setElnLoading', false))
        // newClassify(formData)
        //   .then(response =>
        //     this.$store.commit('updateNewClassification', response)
        //   )
        //   .finally(() => this.$store.commit('setNewLoading', false))
        // predict(formData)
        //   .then(response =>
        //     this.$store.commit('updateThisPatient', response)
        //   )
        //   .finally(() => this.$store.commit('setThisPatientLoading', false))
      }
      window.analytics.track('computeOutcome')
      window.analytics.identify({name: 'anonymous'})
    },
    start() {
      // driver.highlight({
      //   element: '#p-form',
      //   popover: {
      //     title: 'This is a test',
      //     description: 'Description for it',
      //     position: 'right'
      //   }
      // })

      driver.start()
      Vue.nextTick(() => {
        // driver.moveNext()
        // driver.overlay.refresh();
        // driver.refresh ()
        window.driver =  driver
      })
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
    }
  }
}
</script>

<style lang="scss">
.form-container {
  border: 1px solid #edeffa;
  color: #5a6071;
  margin: 24px;

  form {
    background: white;
  }

  .input-fields {
    zoom: 100%; // Change main app width too
  }

  .ui.header {
    background: #f6f9ff;
    border: 1px solid #edeffa;
    border-radius: 4px 4px 0px 0px;
    color: #00113d;
    font-family: DM Sans;
    font-size: 22px;
    padding: 16px;
  }
  .ui.form .field {
    padding-left: 16px;
    padding-right: 16px;
    font-family: DM Sans;

    input {
      border: 1px solid #dfe3ee;
      border-radius: 2px;
      color: #00113d;
      &:not(.search) {
        height: 50px;
      }
      &::placeholder {
        color: #c1c8d4;
        font-family: DM Sans;
      }
      &:focus {
        border-color: #2e68bd;
        border-radius: 2px;
      }
    }
    i.icon {
      color: #1e4781;
      font-size: 18px;
    }
    label {
      color: #00113d;
      font-family: DM Sans;
      font-size: 16px;
    }
    .inline.fields .field {
      margin: 16px 0px;
      label {
        color: #5a6071;
        font-family: DM Sans;
        font-size: 14px;
        padding-left: 36px;
      }
      span {
        color: #5a6071;
      }
    }

    &.mutation-fields {
      .dropdown {
        border: 1px solid #dfe3ee;
        border-radius: 2px;
        i {
          border: 0px;
        }
        &.icon {
          padding: 8px;
        }
      }
      input.search {
        width: 80px;
      }
      .ui.label {
        font-weight: 200;
        color: white;
        background: #2e68bd;
        border: 1px solid #dfe3ee;
        border-radius: 2px;
        i {
          color: white;
          font-size: 9px;
          margin-left: 10px;
          opacity: 0.7;
          vertical-align: 2px;
        }
      }
    }
  }
  .ui.radio.checkbox label:before {
    border: 1px solid #dfe3ee;
    width: 24px;
    height: 24px;
    top: -3px;
  }
  .ui.radio.checkbox input:checked ~ label:after {
    background: #2e68bd;
    width: 30px;
    height: 30px;
    top: -6px;
    left: -3px;
  }
  .ui.button {
    border: 1px solid transparent;
    padding: 18px 15px;
    border-radius: 2px;
    color: white;
    margin: 16px;
    &.calculate {
      background: #f2994a;
      width: 240px;
      &:hover {
        color: white;
        background: rgba(242, 153, 74, 0.8);
      }
      &.disabled {
        cursor: not-allowed;
        pointer-events: all !important;
      }
    }
    &.reset {
      background: white;
      color: #00113d;
      float: right;
      width: 80px;
      &:hover {
        border: 1px solid #dfe3ee;
      }
    }
  }
  .ui.error.message {
    background-color: #ff252511;
    color: #ff2525;
    border: 1px solid #ff2525;
    border-radius: 0px;
    box-shadow: none;
  }
  .ui.form .field.error label {
    color: #ff2525;
    font-weight: 400;
  }
  .ui.form .field.error {
    input[type='number'],
    input[type='number']:focus {
      color: #ff2525;
      background-color: #ff252511;
      border-color: #ff2525;
    }
  }
}
</style>
