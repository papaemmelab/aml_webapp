<template> </template>

<script>
// Authors:
// - Yangyu (Joe) Zhou zhouy1@mskcc.org
// - Juan Esteban Arango Ossa arangooj@mskcc.org
// - Max Levine levinem1@mskcc.org

const renderCurvePlots = (plots) => {
  plots.forEach((plot) => renderCurvePlot(plot, plots))
}

const renderCurvePlot = ({ data, title, selector, xlabel }, plots) => {
  // Validate data is not empty
  if (!data || !Object.keys(data).length) return

  // set the dimensions and margins of the graph
  const margin = { top: 20, right: 40, bottom: 60, left: 120 }
  const width = 500 - margin.left - margin.right
  const height = 450 - margin.top - margin.bottom

  // append the svg object to the body of the page
  const chartDiv = d3.select(selector)

  // remove previous plots if click calculate more than one times
  chartDiv.selectAll('svg').remove()

  const curvesSvg = chartDiv
    .append('svg')
    .attr('width', width + margin.left + margin.right)
    .attr('height', height + margin.top + margin.bottom)
    .append('g')
    .attr('class', 'curves-plot')
    .attr('transform', `translate(${margin.left}, ${margin.top})`)

  const barsSvg = chartDiv
    .append('svg')
    .attr('class', 'bars-svg')
    .attr('width', width + margin.left + margin.right)
    .attr('height', height + margin.top + margin.bottom)
    .append('g')
    .attr('transform', `translate(${margin.left}, ${margin.top})`)

  // Set up dispatch
  const dispatch = d3.dispatch('timechanged')

  // List of groups = header of the csv files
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

  let states = statesMap[xlabel]

  const colorMap = {
    Alive: '#dae5af',
    'Alive in CR': '#FDD49E',
    'Alive in Relapse': '#FDBB84',
    'Death in CR': '#FC8D59',
    'Death in Relapse': '#E34A33',
    'Death without CR': '#B30000',
  }

  // Add X axis
  const curvesX = d3
    .scaleLinear()
    .domain([0, 5])
    .range([0, width])

  curvesSvg
    .append('g')
    .attr('transform', `translate(0, ${height})`)
    .call(d3.axisBottom(curvesX).ticks(5))

  // Add Y axis
  const curvesY = d3
    .scaleLinear()
    .domain([0, 1])
    .range([height, 0])

  curvesSvg.append('g').call(d3.axisLeft(curvesY))

  // text label for the x axis
  curvesSvg
    .append('text')
    .attr('transform', `translate(${width / 2},${height + margin.top + 20})`)
    .style('text-anchor', 'middle')
    .text(`Time from ${xlabel} (Years)`)

  // text label for the y axis
  curvesSvg
    .append('text')
    .attr('transform', 'rotate(-90)')
    .attr('y', -margin.left)
    .attr('x', -height / 2)
    .attr('dy', '1em')
    .style('text-anchor', 'middle')
    .text('Probability')
    .attr('font-family', 'sans-serif')

  // Stack the data
  const stackedData = d3.stack().keys(states)(data)

  // Show the areas
  const area = d3
    .area()
    .x((d) => curvesX(d.data.time))
    .y0((d) => curvesY(d[0]))
    .y1((d) => curvesY(d[1]))
    .curve(d3.curveBasis)

  curvesSvg
    .selectAll('.layer')
    .data(stackedData)
    .enter()
    .append('g')
    .attr('class', 'layer')
    .append('path')
    .attr('class', 'area')
    .style('fill', (d) => colorMap[d.key])
    .attr('d', area)

  // Add line between alive and death
  // define the line
  var valueline = d3
    .line()
    .x((d) => curvesX(d.data.time))
    .y((d) => curvesY(d[0]))
    .curve(d3.curveBasis)

  // add the line
  curvesSvg
    .append('path')
    .data([stackedData[3]])
    .attr('class', 'line')
    .attr('d', valueline)
    .attr('fill', 'none')
    .attr('stroke', 'black')
    .attr('stroke-width', 2.5)

  const barsX = d3.scaleLinear().range([0, width])
  const barsY = d3
    .scaleBand()
    .range([height, 0])
    .padding(10)

  barsY.domain(states)
  barsX.domain([0, 100])

  const createBarPlot = () => {
    barsSvg
      .selectAll('.bar')
      .data(states)
      .enter()
      .append('g')
      .attr('class', 'bar')
      .append('rect')
      .style('fill', (d) => colorMap[d])
      .attr('y', (d) => barsY(d) - 30)
      .attr('height', 60)
      .attr('x', (d) => barsX(0))
      .attr('width', (d) => width - barsX(0))

    barsSvg
      .selectAll('.bar-labels')
      .data(states)
      .enter()
      .append('g')
      .attr('class', 'bar-labels')
      .append('text')
      .attr('y', (d) => barsY(d))
      .attr('x', () => barsX(0))
      .attr('text-anchor', 'start')
      .attr('font-size', '15px')
      .attr('font-family', 'sans-serif')
      .attr('alignment-baseline', 'central')

    // Add title
    barsSvg
      .append('g')
      .attr('class', 'bar-title')
      .append('text')
      .attr('x', width / 2)
      .attr('y', 0)
      .attr('text-anchor', 'middle')

    // Initialize in 1st timepoint
    updateBarPlots(1)
  }

  const updateBarPlots = (d) => {
    plots.forEach((plot) => {
      // depends on where user clicks, number of states can be different
      let states = statesMap[plot.xlabel]
      barsY.domain(states)

      // d is a time point; given the time point,
      let stateValues = plot.data.filter((row) => row.time >= d)[0]
      if (plot.xlabel == 'CR') {
        delete stateValues['Alive']
        delete stateValues['Death without CR']
      }
      const timeStates = states.map((state) => ({
        state,
        value: Math.round(stateValues[state] * 100),
      }))

      const barWidth = 50

      d3.selectAll(`${plot.selector} .bar rect`)
        .data(timeStates)
        .transition()
        .attr('x', (d) => 0)
        .attr('y', (d) => barsY(d.state) - barWidth / 2)
        .attr('width', (d) => barsX(d.value))
        .attr('height', barWidth)

      d3.selectAll(`${plot.selector} .bar-labels text`)
        .data(timeStates)
        .transition()
        .attr('x', (d) => barsX(d.value) + 10)
        .text((d) => `${d.value}% `)

      d3.select(`${plot.selector} .bar-title text`).text(
        `At time ${Math.round((d + Number.EPSILON) * 10) / 10} year(s)`
      )
    })
  }

  // Initialize bar plots in 1 year
  createBarPlot()

  barsSvg
    .append('g')
    .call(
      d3
        .axisLeft(barsY)
        .tickSize(0)
        .tickPadding(5)
    )
    .selectAll('text')
    .style('text-anchor', 'end')

  // Text label for the x axis
  barsSvg
    .append('text')
    .attr('transform', `translate(${width / 2}, ${height + margin.top + 20})`)
    .style('text-anchor', 'middle')
    .attr('font-family', 'sans-serif')

  // text label for the y axis
  barsSvg
    .append('text')
    .attr('y', -margin.left)
    .attr('x', -height / 2)
    .attr('dy', '1em')
    .style('text-anchor', 'start')
    .text('Probability (in %)')
    .attr('font-family', 'sans-serif')

  // Show the labels
  curvesSvg
    .selectAll('labels')
    .data(states)
    .enter()
    .append('text')
    .attr('text-anchor', 'end')
    .attr('font-family', 'sans-serif')
    .attr('y', (d, i) => {
      const lastStateTimePoint = stackedData[i][stackedData[i].length - 100]
      return curvesY((lastStateTimePoint[0] + lastStateTimePoint[1]) / 2) - 5
    })
    .attr('x', (d) => width - 20)
    .text((d) => d)

  // Dispatch
  curvesSvg.on('click', function() {
    const mouse = d3.mouse(this)
    dispatch.call('timechanged', this, curvesX.invert(mouse[0]))
  })

  dispatch.on('timechanged.bar', updateBarPlots)

  // Hover tooltip
  const tooltip = d3
    .select('body')
    .append('div')
    .attr('class', 'remove')
    .style('position', 'absolute')
    .style('z-index', '20')
    .style('visibility', 'hidden')
    .style('left', '55px')

  // Create the black vertical line to follow mouse
  d3.selectAll('.curves-plot')
    .append('path')
    .attr('class', 'vertical-line')
    .style('stroke', 'black')
    .style('stroke-width', '1px')
    .style('opacity', '1')

  // Area Opacity on hover
  curvesSvg
    .selectAll('.layer')
    .on('mouseenter', function(_, i) {
      // Show Areas Opacity
      curvesSvg
        .selectAll('.layer')
        .transition()
        .duration(150)
        .attr('opacity', (_, j) => (j != i ? 0.4 : 1))

      // Show areas borders
      d3.select(this)
        .classed('hover', true)
        .attr('stroke', 'black')
        .attr('stroke-width', '1px')

      // Show vertical lines
      d3.selectAll('.vertical-line').style('opacity', '1')
    })
    .on('mousemove', function(d) {
      const mouseX = d3.mouse(this)[0]
      const invertedX = curvesX.invert(mouseX)

      // Show Vertical Line
      const offset = 2 // Used so the line doesn't interfere with the layer on hover
      d3.selectAll('.vertical-line').attr(
        'd',
        `M${mouseX + offset},${height} ${mouseX + offset},0`
      )
    })
    .on('mouseout', function(_, i) {
      // Show Areas Normal Opacity
      curvesSvg
        .selectAll('.layer')
        .transition()
        .duration(150)
        .attr('opacity', '1')

      d3.select(this)
        .classed('hover', false)
        .attr('stroke-width', '0px')
    })

  // Set title Text
  document.querySelector(`${selector} .title`).innerHTML = title
}

export default {
  name: 'StatePlots',
  props: {
    plots: {
      type: Array,
      default: () => [],
    },
  },
  data() {
    return {
      svg: null,
    }
  },
}
</script>

<style lang="scss"></style>
