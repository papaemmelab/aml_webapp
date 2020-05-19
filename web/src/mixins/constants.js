const statesMap = {
  Diagnosis: [
    'Alive',
    'Alive in CR',
    'Alive in Relapse',
    'Death in CR',
    'Death in Relapse',
    'Death without CR',
  ],
  CR: ['Alive in CR', 'Alive in Relapse', 'Death in CR', 'Death in Relapse'],
}

const updatedStatesMap = {
  Diagnosis: [
    'Alive',
    'Alive in CR',
    'Alive in Relapse',
    'Death in CR',
    'Death in Relapse',
    'Death without CR',
  ],
  CR: [
    ' ',
    'Alive in CR',
    'Alive in Relapse',
    'Death in CR',
    'Death in Relapse',
    '  ',
  ],
}

const colorMap = {
  'Alive': '#dae5af',
  'Alive in CR': '#FDD49E',
  'Alive in Relapse': '#FDBB84',
  'Death in CR': '#FC8D59',
  'Death in Relapse': '#E34A33',
  'Death without CR': '#B30000',
}


// set the dimensions and margins of the graph
const margin = { top: 20, right: 40, bottom: 60, left: 120 }
const width = 500 - margin.left - margin.right
const height = 450 - margin.top - margin.bottom

export { statesMap, updatedStatesMap, colorMap, margin, width, height };