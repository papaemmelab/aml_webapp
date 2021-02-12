<template>
  <div class="forest-plots">
    <sui-dropdown
      class="event-dropdown"
      fluid
      :options="stateOptions"
      search
      selection
      text="Select Transition"
      v-model="transition"
    />

    <h4 class="titles" v-html="tableTitle"></h4>

    <sui-table size="small" compact="very" celled padded>
      <sui-table-header>
        <sui-table-row text-align="center">
          <sui-table-header-cell single-line
            >Component</sui-table-header-cell
          >
          <!-- <sui-table-header-cell>Category</sui-table-header-cell> -->
          <sui-table-header-cell>Hazard Ratio (95% CI)</sui-table-header-cell>
          <sui-table-header-cell>Hazard Ratio</sui-table-header-cell>
          <sui-table-header-cell>p-value</sui-table-header-cell>
        </sui-table-row>
      </sui-table-header>

      <sui-table-body>
        <sui-table-row
          v-for="([field, fieldData]) in tableData"
          :key="field"
        >
          <sui-table-cell>
            <h5 is="sui-header" text-align="left" style="padding-left: 12px; font-size: 10px">
              {{ field | parseField }}
            </h5>
          </sui-table-cell>
          <!-- <sui-table-cell>
            <div>(n=1806)</div>
          </sui-table-cell> -->
          <sui-table-cell text-align="center">
            <div v-if="fieldData.hr === 'ref'">
              reference
            </div>
            <div v-else>
              {{ fieldData.hr | round(3) }}, [{{ fieldData.lower | round(3)}} - {{ fieldData.upper | round(3)}}]
            </div>
          </sui-table-cell>
          <sui-table-cell text-align="right">
            <svg :width="width + 8" height="30" class="plot-cell">
              <g>
                <line :x1="getPosx(2)" y1="0" :x2="getPosx(2)" y2="30"></line>
                <line :x1="getPosx(1)" y1="0" :x2="getPosx(1)" y2="30" class="bolder"></line>
                <line :x1="getPosx(0.5)" y1="0" :x2="getPosx(0.5)" y2="30"></line>
                <line :x1="getPosx(0.2)" y1="0" :x2="getPosx(0.2)" y2="30"></line>
              </g>
              <g v-if="fieldData.hr === 'ref'">
                <rect width="8" height="8" :transform="`translate(${getPosx(1) - 4}, 11)`" class="square"></rect>
              </g>
              <g v-else>
                <rect width="8" height="8" :transform="`translate(${getPosx(fieldData.hr) - 4}, 11)`" class="square"></rect>
                <rect width="1" height="8" :transform="`translate(${getPosx(fieldData.lower) - 1}, 11)`" class="square"></rect>
                <rect width="1" height="8" :transform="`translate(${getPosx(fieldData.upper) - 1}, 11)`" class="square"></rect>
                <rect :width="`${getPosx(fieldData.upper) - getPosx(fieldData.lower)}`" height="1" :transform="`translate(${getPosx(fieldData.lower)}, 14.5)`" class="square"></rect>
              </g>
            </svg>
          </sui-table-cell>
          <sui-table-cell style="padding-left: 12px">
            <div>{{ fieldData.pval | parsePValue }}</div>
          </sui-table-cell>
        </sui-table-row>
        <sui-table-row>
          <sui-table-cell>
          </sui-table-cell>
          <!-- <sui-table-cell>
          </sui-table-cell> -->
          <sui-table-cell>
          </sui-table-cell>
          <sui-table-cell text-align="right">
            <svg :width="width + 8" height="50" class="plot-cell">
              <line :x1="getPosx(2)" y1="0" :x2="getPosx(2)" y2="30"></line>
              <line :x1="getPosx(1)" y1="0" :x2="getPosx(1)" y2="30" class="bolder"></line>
              <line :x1="getPosx(0.5)" y1="0" :x2="getPosx(0.5)" y2="30"></line>
              <line :x1="getPosx(0.2)" y1="0" :x2="getPosx(0.2)" y2="30"></line>

              <text :x="getPosx(0.2)" y="42">0.2</text>
              <text :x="getPosx(0.5)" y="42">0.5</text>
              <text :x="getPosx(1)" y="42">1</text>
              <text :x="getPosx(2)" y="42">2</text>
            </svg>
          </sui-table-cell>
          <sui-table-cell>
          </sui-table-cell>
        </sui-table-row>

      </sui-table-body>
    </sui-table>
  </div>
</template>

<script>
import { stateTransitions, forestData } from '@/utils/transitions'

export default {
  name: 'ForestPlots',
  data() {
    const stateOptions = Object.values(stateTransitions).map(({ title }, index) => {
      const text = title.replace(" &#8594; ", " to ")
      return {
        text,
        value: index + 1
      }
    })
    console.log(stateOptions)
    return {
      transition: 1,
      forestData,
      stateTransitions,
      stateOptions,
      width: 200
    }
  },
  mounted() {
    document.querySelectorAll(".transition-plot svg .number").forEach(el => {
      el.addEventListener('click', this.switchTransition);
    })
  },
  computed: {
    tableData() {
      return Object.entries(this.forestData[this.transition])
    },
    tableTitle() {
      const { title, percentage, total } = Object.values(this.stateTransitions)[this.transition - 1]
      return `${title}&emsp;(n=${total})&emsp;${percentage}`
    },
    min() {
      return Math.min(
        ...this.tableData
          .map(i=> i[1].lower)
          .filter(i => i !== "ref")
          .map(i => Number(i))
      )
    },
    max() {
      return Math.max(
        ...this.tableData
          .map(i=> i[1].upper)
          .filter(i => i !== "ref")
          .map(i => Number(i))
      )
    },
  },
  filters: {
    parseField(value) {
      return value.split("_").join(" ").toUpperCase()
    },
    parsePValue(pValue) {
      if (pValue === "ref"){
        return 'reference'
      } else {
        const [value, ...ePower] = pValue.split('e')
        return `${+Number(value).toFixed(3)} ${ePower.length ? 'e' + ePower[0] : ''}`
      }
    }
  },
  methods: {
    getPosx(value) {
      return this.width * (Math.log(value) - Math.log(this.min)) / (Math.log(this.max) - Math.log(this.min)) + this.max
    },
    switchTransition(el) {
      if (el.target.classList.contains("state-1")) {
        this.transition = 1
      } else if (el.target.classList.contains("state-2")) {
        this.transition = 2
      }else if (el.target.classList.contains("state-3")) {
        this.transition = 3
      } else if (el.target.classList.contains("state-4")) {
        this.transition = 4
      } else if (el.target.classList.contains("state-5")) {
        this.transition = 5
      }
    }
  }
}
</script>

<style lang="scss">
.forest-plots {
  h4.titles {
    color: #00113d;
    text-align: center;
  }
  .ui.table.celled.padded td {
    padding: 0em;
    line-height: 1em;
  }
  svg.plot-cell {
    overflow: auto;
    align-items: center;
    display: flex;
    margin: auto;

    .square {
      fill: black
    }

    line {
      stroke: #ccc;
      stroke-width: 1;
      stroke-dasharray: 5 5;
      &.bolder {
        stroke: #888;
      }
    }
    text {
      stroke: #555;
      font-size: 10px;
      text-anchor: middle;
    }
  }
}
</style>
