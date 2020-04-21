// Authors:
// - Yangyu (Joe) Zhou zhouy1@mskcc.org
// - Juan Esteban Arango Ossa arangooj@mskcc.org
// - Max Levine levinem1@mskcc.org

const renderCurvePlots = (plots) => {
  plots.forEach(plot => renderCurvePlot(plot, plots))
}

const renderCurvePlot = ({ data, title, selector }, plots) => {
  // Validate data is not empty
  if (!data || !Object.keys(data).length) return

  // set the dimensions and margins of the graph
  const margin = { top: 20, right: 30, bottom: 60, left: 60 }
  const width = 600 - margin.left - margin.right
  const height = 450 - margin.top - margin.bottom

  // append the svg object to the body of the page

  const chartDiv = d3.select(selector)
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
    .attr("class", "bars-svg")
    .attr('width', width + margin.left + margin.right)
    .attr('height', height + margin.top + margin.bottom)
    .append('g')
    .attr('transform', `translate(${margin.left}, ${margin.top})`)

  // Set up dispatch
  const dispatch = d3.dispatch('timechanged')

  // Parse the Data
  // d3.tsv("https://raw.githubusercontent.com/zhouyangyu/aml_app/master/api/templates/ptA_test.tsv", data => { console.log(typeof(data)) })

  // const df = '{{ data|safe }}'
  // const data = JSON.parse(df)

  // List of groups = header of the csv files
  const states = [
    "Alive",
    "Alive in CR",
    "Alive in Relapse",
    "Death in CR",
    "Death in Relapse",
    "Death without CR"
  ]

  // Add X axis
  const curvesX = d3.scaleLinear().domain([0, 5]).range([0, width])

  curvesSvg
    .append('g')
    .attr('transform', `translate(0, ${height})`)
    .call(d3.axisBottom(curvesX).ticks(5))

  // Add Y axis
  const curvesY = d3.scaleLinear().domain([0, 1]).range([height, 0])

  curvesSvg.append('g').call(d3.axisLeft(curvesY))

  // text label for the x axis
  curvesSvg
    .append('text')
    .attr('transform', `translate(${width / 2},${height + margin.top + 20})`)
    .style('text-anchor', 'middle')
    .text('Time (in years)')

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

  // color palette
  const color = d3
    .scaleOrdinal()
    .domain(states)
    .range(['#dae5af', '#FDD49E', '#FDBB84', '#FC8D59', '#E34A33', '#B30000'])

  // Stack the data
  const stackedData = d3
    .stack()
    // .offset(d3.stackOffsetWiggle)
    .keys(states)(data)

  // Show the areas
  const area = d3
    .area()
    .x((d) => curvesX(d.data.time))
    .y0((d) => curvesY(d[0]))
    .y1((d) => curvesY(d[1]))

  curvesSvg
    .selectAll('.layer')
    .data(stackedData)
    .enter()
    .append('g')
    .attr('class', 'layer')
    .append('path')
    .attr('class', 'area')
    .style('fill', (d) => color(d.key))
    .attr('d', area)

  const barsX = d3.scaleBand().range([0, width]).padding(100)

  const barsY = d3.scaleLinear().range([height, 0])

  barsX.domain(states)
  barsY.domain([0, 100])

  const colorMap = {
    "Alive": "#dae5af",
    "Alive in CR": "#FDD49E",
    "Alive in Relapse": "#FDBB84",
    "Death in CR": "#FC8D59",
    "Death in Relapse": "#E34A33",
    "Death without CR": "#B30000"
  }

  const createBarPlot = () => {
    barsSvg
      .selectAll('.bar')
      .data(states)
      .enter()
      .append('g')
      .attr('class', 'bar')
      .append('rect')
      .style('fill', (d) => colorMap[d])
      .attr('x', (d) => barsX(d) - 30)
      .attr('width', 60)
      .attr('y', (d) => barsY(0))
      .attr('height', (d) => height - barsY(0))

    barsSvg
      .selectAll('.bar-labels')
      .data(states)
      .enter()
      .append('g')
      .attr('class', 'bar-labels')
      .append('text')
      .attr('x', d => barsX(d))
      .attr('y', () => barsY(0)) // Set to 0 to have animation on first load
      .attr('text-anchor', 'middle')
      .attr('font-size', '15px')
      .attr('font-family', 'sans-serif')
    
    // Initialize in 1st timepoint 
    updateBarPlots(1)
  }

  const updateBarPlots = d => {
    plots.forEach(plot => {
      // d is a time point; given the time point,   
      const stateValues = plot.data.filter(row => row.time >= d)[0]
      const timeStates = states.map(state => ({
        state,
        value: Math.round(stateValues[state] * 100),
      }))
      console.log(timeStates)
      const barWidth = 40
      chartDiv
        .selectAll(`${plot.selector} .bar rect`)
        .data(timeStates)
        .transition()
        .attr('x', (d) => barsX(d.state) - barWidth / 2)
        .attr('y', (d) => barsY(d.value))
        .attr('height', (d) => height - barsY(d.value))
        .attr('width', barWidth)
    
      chartDiv
        .selectAll(`${plot.selector} .bar-labels text`)
        .data(timeStates)
        .transition()
        .attr('y', (d) => barsY(d.value) - 10)
        .text((d) => `${d.value}% `)
    })

  }

  // Initialize bar plots in 1 year
  createBarPlot()

  barsSvg
    .append('g')
    .attr('transform', `translate(0, ${height})`)
    .call(d3.axisBottom(barsX))
    .selectAll("text")
    .attr("dy", ".35em")
    .attr("transform", "rotate(30)")
    .style("text-anchor", "start");


  barsSvg.append('g').call(d3.axisLeft(barsY))

  // Text label for the x axis
  barsSvg
    .append('text')
    .attr('transform', `translate(${width / 2}, ${height + margin.top + 20})`)
    .style('text-anchor', 'middle')
    .attr('font-family', 'sans-serif')

  // text label for the y axis
  barsSvg
    .append('text')
    .attr('transform', 'rotate(-90)')
    .attr('y', -margin.left)
    .attr('x', -height / 2)
    .attr('dy', '1em')
    .style('text-anchor', 'middle')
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
  curvesSvg.on('click', function () {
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
    .style('stroke-width', '0.5px')
    .style('opacity', '1')

  // Area Opacity on hover
  curvesSvg
    .selectAll('.layer')
    .on('mouseenter', function (d, i) {
      // Show Areas Opacity
      curvesSvg
        .selectAll('.layer')
        .transition()
        .duration(150)
        .attr('opacity', (d, j) => (j != i ? 0.4 : 1))

      // Show areas borders
      d3.select(this)
        .classed('hover', true)
        .attr('stroke', 'black')
        .attr('stroke-width', '1px')

      // Show vertical lines
      d3.selectAll('.vertical-line').style('opacity', '1')
    })
    .on('mousemove', function (d) {
      const mouseX = d3.mouse(this)[0]
      const invertedX = curvesX.invert(mouseX)

      // Show Tooltip
      tooltip
        .html(`<p>${d.state}: ${d3.format('.1f')(invertedX)} years <br></p>`)
        .style('visibility', 'visible')

      // Show Vertical Line
      const offset = 2 // Used so the line doesn't interfere with the layer on hover
      d3.selectAll('.vertical-line')
      .attr(
        'd',
        `M${mouseX + offset},${height} ${mouseX + offset},0`
      )
    })
    .on('mouseout', function (d, i) {
      // Show Areas Normal Opacity
      curvesSvg
        .selectAll('.layer')
        .transition()
        .duration(150)
        .attr('opacity', '1')

      d3.select(this).classed('hover', false).attr('stroke-width', '0px')
    })

  // Set title Text
  document.querySelector(`${selector} .title`).innerHTML = title
}
