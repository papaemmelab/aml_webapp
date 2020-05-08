<template>
  <div>
    <h1 class="ui header">AML Risk Calculator</h1>
    <div class="ui hidden divider"></div>
    <!-- <div class="ui ordered vertical steps">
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
    </div> -->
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
        class="field"
      >
        <label>{{ mutationType }}</label>
        <div class="ui fluid multiple search selection dropdown mutated">
          <input type="hidden" :name="mutationType.toLowerCase()" />
          <i class="dropdown icon"></i>
          <div class="default text">Select mutation</div>
          <div class="menu">
            <div
              v-for="mutation in mutations[mutationType]"
              :key="mutation.label"
              :data-value="mutation.name"
              :data-text="mutation.label || mutation.name"
              class="item"
            >
              {{ mutation.label || mutation.name }}
            </div>
          </div>
        </div>
      </div>

      <sui-message error :visible="hasErrors">
        <p
          v-for="{ identifier, label, min, max, units } in validationErrors"
          :key="identifier"
        >
          <b>Invalid {{ label }}: {{ data[identifier] }} {{ units }}. </b>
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
import mutations from '@/utils/mutations'

// Fields Definition
const fields = [
  {
    identifier: 'gender',
    label: 'Gender',
    default: 'NA',
  },
  {
    identifier: 'secondary',
    label: 'AML Type',
    default: 'NA',
  },
  {
    identifier: 'ahd',
    label: 'Antecedent of Hematological Disorder (ex. MDS)',
    default: 'NA',
  },
  {
    identifier: 'age',
    min: 0,
    max: 120,
    units: 'years',
    label: 'Age',
    validation: true,
    default: null,
  },
  {
    identifier: 'wbc',
    min: 0.2,
    max: 532.7,
    units: '1e-9/l',
    label: 'White Cell Count',
    validation: true,
    default: null,
  },
  {
    identifier: 'plt',
    min: 2,
    max: 2000,
    units: '1e-9/l',
    label: 'Platelet Count',
    validation: true,
    default: null,
  },
  {
    identifier: 'bm_blasts',
    min: 0,
    max: 100,
    units: '%',
    label: 'Bone Marrow Blasts',
    validation: true,
    default: null,
  },
  {
    identifier: 'hb',
    min: 2.5,
    max: 17.6,
    units: 'g/dl',
    label: 'Hemoglobin',
    validation: true,
    default: null,
  },
]

export default {
  name: 'PatientInput',
  data() {
    return {
      mutations,
      data: this.getDefaults(),
      validationErrors: {},
    }
  },
  computed: {
    hasErrors() {
      return !!Object.keys(this.validationErrors).length
    },
  },
  methods: {
    getDefaults() {
      return Object.fromEntries(fields.map((i) => [i.identifier, i.default]))
    },
    resetForm() {
      this.data = this.getDefaults()
      this.validateFields()
    },
    computeOutcome() {
      this.validateFields()
      if (!this.hasErrors) {
        // remove empty fields
        const formData = Object.fromEntries(
          Object.entries(this.data).filter(
            ([, value]) => value && value !== 'NA'
          )
        )

        // TODO: Add the mutations
        // let mutationTypes = Object.keys({}).map((i) => i.toLowerCase())

        // mutationTypes.forEach((mutationType) => {
        //   data[mutationType] &&
        //     data[mutationType]
        //       .split(',')
        //       .forEach((mutation) => (data[mutation] = 1))
        //   delete data[mutationType]
        // })

        this.$emit('compute-outcome', formData)
      }
    },
    validateFields() {
      this.validationErrors = {}
      fields
        .filter((i) => i.validation)
        .forEach((field) => {
          const { identifier, min, max } = field
          const value = Number(this.data[identifier])
          if (value && (value < min || value > max)) {
            Vue.set(this.validationErrors, identifier, field)
          }
        })
    },
  },
}
</script>
