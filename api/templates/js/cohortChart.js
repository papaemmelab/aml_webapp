const BOX_WIDTH = 70
const BOX_COLOR = '#0969c3'
const MEDIAN_COLOR = '#0e2797'
const WHISKER_COLOR = '#c694ff'
const VIOLIN_COLOR = '#A0A0A066'
const PT_COLOR = '#f18900'

// renderCohortPlot({ bm_blasts: 30, wbc: 45, hb: 10, plt: 100, age: 70 })

// 2 functions needed for kernel density estimate
const kernelDensityEstimator = (kernel, X) => {
  return (V) => X.map((x) => [x, d3.mean(V, (v) => kernel(x - v))])
}
const kernelEpanechnikov = (k) => {
  return (v) => (Math.abs((v /= k)) <= 1 ? (0.75 * (1 - v * v)) / k : 0)
}

function closest_density(num, arr) {
  var curr = arr[0][1]
  var diff = Math.abs(num - arr[0][0])
  for (var val = 0; val < arr.length; val++) {
    var newdiff = Math.abs(num - arr[val][0])
    if (newdiff < diff) {
      diff = newdiff
      curr = arr[val][1]
    }
  }
  return curr
}

const renderCohortPlot = (pt, data) => {
  // remove previous plots if calculate >1 times
  d3.selectAll('#cohort_distribution svg').remove()

  // set the dimensions and margins of the graph
  const margin = { top: 30, right: 10, bottom: 10, left: 20 }
  const width = 800 - margin.left - margin.right
  const height = 200 - margin.top - margin.bottom

  // append the svg object to the body of the page
  const svg = d3
    .select('#cohort_distribution')
    .append('svg')
    .attr('width', width + margin.left + margin.right)
    .attr('height', height + margin.top + margin.bottom)
    .append('g')
    .attr('transform', `translate(${margin.left},${margin.top})`)

  const attrs = ['bm_blasts', 'wbc', 'hb', 'plt', 'age']
  const attrsmap = {
    bm_blasts: 'Bone Marrow Blasts',
    wbc: 'White Cell Count',
    hb: 'Hemoglobin',
    plt: 'Platelet Count',
    age: 'Age',
  }

  const ptdata = Object.entries(pt)
    .filter(([key, _]) => attrs.includes(key))
    .map(([key, value]) => ({ key: key, val: value }))

  data.forEach((d) => {
    d.bm_blasts = +d.bm_blasts
    d.wbc = +d.wbc
    d.hb = +d.hb
    d.plt = +d.plt
    d.age = +d.age
  })

  // Extract the list of dimensions we want to keep in the plot
  dimensions = d3.keys(data[0]).filter((d) => attrs.includes(d))

  // For each dimension, I build a linear scale. I store all in a y object
  // var y = {}
  // var ys = []
  // var vx = {}
  // for (i in dimensions) {
  //   name = dimensions[i]
  //   // y[name] = d3.scaleLinear()
  //   //   .domain(d3.extent(data, function (d) { return d[name]; }))
  //   //   .range([height, 0])
  //   vals = data.map((d) => d[name]).sort(d3.ascending)
  //   q1 = d3.quantile(vals, 0.25)
  //   median = d3.quantile(vals, 0.5)
  //   q3 = d3.quantile(vals, 0.75)
  //   iq = q3 - q1
  //   min = q1 - 1.5 * iq > 0 ? q1 - 1.5 * iq : 0
  //   // min = q1 - 1.5 * iq
  //   max = q3 + 1.5 * iq
  //   y[name] = d3.scaleLinear().domain([min, max]).range([height, 0])

  //   // Features of density estimate
  //   kde = kernelDensityEstimator(
  //     kernelEpanechnikov((max - min) / 20),
  //     y[name].ticks(50)
  //   )
  //   density = kde(vals)
  //   maxNum = d3.max(density.map((a) => a[1]))
  //   vx[name] = d3.scaleLinear().range([0, BOX_WIDTH]).domain([-maxNum, maxNum])
  //   ys.push({
  //     attr: name,
  //     q1: q1,
  //     median: median,
  //     q3: q3,
  //     min: min,
  //     max: max,
  //     density: density,
  //   })
  // }

  // For each dimension build a linear scale and store all in y object
  const y = {}
  const vx = {}
  const ys = dimensions.map((dimension) => {
    const vals = data.map((d) => d[dimension]).sort(d3.ascending)

    const q1 = d3.quantile(vals, 0.25)
    const median = d3.quantile(vals, 0.5)
    const q3 = d3.quantile(vals, 0.75)
    const iq = q3 - q1
    const min = q1 - 1.5 * iq > 0 ? q1 - 1.5 * iq : 0
    const max = q3 + 1.5 * iq

    y[dimension] = d3.scaleLinear().domain([min, max]).range([height, 0])

    // Features of density estimate
    const kde = kernelDensityEstimator(
      kernelEpanechnikov((max - min) / 20),
      y[dimension].ticks(50)
    )
    const density = kde(vals)
    const q1den = closest_density(q1, density)
    const medianden = closest_density(median, density)
    const q3den = closest_density(q3, density)
    const maxNum = d3.max(density.map((a) => a[1]))

    vx[dimension] = d3
      .scaleLinear()
      .range([0, BOX_WIDTH])
      .domain([-maxNum, maxNum])

    return {
      attr: dimension,
      q1,
      q1den,
      median,
      medianden,
      q3,
      q3den,
      min,
      max,
      density,
    }
  })

  // Build the X scale -> it find the best position for each Y axis
  const x = d3.scalePoint().range([0, width]).padding(0.5).domain(dimensions)

  // Show the main vertical line
  // svg
  //   .selectAll("vertLines")
  //   .data(ys)
  //   .enter()
  //   .append("line")
  //   .attr("x1", function (d) { return (x(d.attr)) })
  //   .attr("x2", function (d) { return (x(d.attr)) })
  //   .attr("y1", function (d) { return (y[d.attr](d.min)) })
  //   .attr("y2", function (d) { return (y[d.attr](d.max)) })
  //   .attr("stroke", WHISKER_COLOR)
  //   .attr("stroke-width",2.5)

  // // rectangle for the main box
  // svg
  //   .selectAll("boxes")
  //   .data(ys)
  //   .enter()
  //   .append("rect")
  //   .attr("x", function (d) { return (x(d.attr) - BOX_WIDTH / 2) })
  //   .attr("y", function (d) { return (y[d.attr](d.q3)) })
  //   .attr("height", function (d) { return (y[d.attr](d.q1) - y[d.attr](d.q3)) })
  //   .attr("width", BOX_WIDTH)
  //   .attr("stroke", "black")
  //   .style("fill", BOX_COLOR)

  // // Show the median
  // svg
  //   .selectAll("medianLines")
  //   .data(ys)
  //   .enter()
  //   .append("line")
  //   .attr("x1", function (d) { return (x(d.attr) - BOX_WIDTH / 2) })
  //   .attr("x2", function (d) { return (x(d.attr) + BOX_WIDTH / 2) })
  //   .attr("y1", function (d) { return (y[d.attr](d.median)) })
  //   .attr("y2", function (d) { return (y[d.attr](d.median)) })
  //   .attr("stroke", MEDIAN_COLOR)
  //   .attr("stroke-width",2.5)

  // Show the q1
  svg
    .selectAll('q1Lines')
    .data(ys)
    .enter()
    .append('line')
    .attr('transform', (d) => `translate(${x(d.attr) - BOX_WIDTH / 2} ,0)`) // Translation on the right to be at the group position
    .attr('x1', (d) => vx[d.attr](-d.q1den))
    .attr('x2', (d) => vx[d.attr](d.q1den))
    .attr('y1', (d) => y[d.attr](d.q1))
    .attr('y2', (d) => y[d.attr](d.q1))
    .attr('stroke', 'black')
    .attr('stroke-dasharray', 4)

  // Show median
  svg
    .selectAll('medianLines')
    .data(ys)
    .enter()
    .append('line')
    .attr('transform', (d) => `translate(${x(d.attr) - BOX_WIDTH / 2} ,0)`) // Translation on the right to be at the group position
    .attr('x1', (d) => vx[d.attr](-d.medianden))
    .attr('x2', (d) => vx[d.attr](d.medianden))
    .attr('y1', (d) => y[d.attr](d.median))
    .attr('y2', (d) => y[d.attr](d.median))
    .attr('stroke', 'black')
  // .attr('stroke-dasharray', 4)

  // Show the q3
  svg
    .selectAll('q3Lines')
    .data(ys)
    .enter()
    .append('line')
    .attr('transform', (d) => `translate(${x(d.attr) - BOX_WIDTH / 2} ,0)`) // Translation on the right to be at the group position
    .attr('x1', (d) => vx[d.attr](-d.q3den))
    .attr('x2', (d) => vx[d.attr](d.q3den))
    .attr('y1', (d) => y[d.attr](d.q3))
    .attr('y2', (d) => y[d.attr](d.q3))
    .attr('stroke', 'black')
    .attr('stroke-dasharray', 4)

  // // Rectangle for the quartiles
  // svg
  //   .selectAll('boxes')
  //   .data(ys)
  //   .enter()
  //   .append('rect')
  //   .attr('x', (d) => x(d.attr) - BOX_WIDTH / 2)
  //   .attr('y', (d) => y[d.attr](d.q3))
  //   .attr('height', (d) => y[d.attr](d.median) - y[d.attr](d.q3))
  //   .attr('width', BOX_WIDTH + 5)
  //   .attr('stroke', 'black')
  //   .attr('stroke-dasharray', 4)
  //   .style('fill', 'white')

  // svg
  //   .selectAll('boxes')
  //   .data(ys)
  //   .enter()
  //   .append('rect')
  //   .attr('x', (d) => x(d.attr) - BOX_WIDTH / 2)
  //   .attr('y', (d) => y[d.attr](d.median))
  //   .attr('height', (d) => y[d.attr](d.q1) - y[d.attr](d.median))
  //   .attr('width', BOX_WIDTH + 5)
  //   .attr('stroke', 'black')
  //   .style('fill', 'white')
  //   .attr('stroke-dasharray', 4)

  // Violin
  const violinPath = d3
    .area()
    .x0((d) => vx[d[2]](-d[1]))
    .x1((d) => vx[d[2]](d[1]))
    .y((d) => y[d[2]](d[0]))
    // .curve(d3.curveCatmullRom) // This makes the line smoother to give the violin appearance. Try d3.curveStep to see the difference
    .curve(d3.curveBasis)

  svg
    .selectAll('myViolin')
    .data(ys)
    .enter() // So now we are working group per group
    .append('g')
    .attr('transform', (d) => `translate(${x(d.attr) - BOX_WIDTH / 2} ,0)`) // Translation on the right to be at the group position
    .append('path')
    .datum((d) => d.density.map((x) => x.concat([d.attr]))) // So now we are working density per density
    .style('stroke', 'none')
    .style('fill', VIOLIN_COLOR)
    // .attr("test", function (d) { console.log(d); return "val" })
    .attr('d', violinPath)

  // // Rectangle for the quartile
  // svg
  //   .selectAll('boxes')
  //   .data(ys)
  //   .enter()
  //   .append('rect')
  //   .attr('x', (d) => x(d.attr) - BOX_WIDTH / 16)
  //   .attr('y', (d) => y[d.attr](d.q3))
  //   .attr('height', (d) => y[d.attr](d.q1) - y[d.attr](d.q3))
  //   .attr('width', BOX_WIDTH / 8)
  //   .attr('stroke', 'none')
  //   .style('fill', BOX_COLOR)

  // Dot for the median
  // svg
  //   .selectAll('medians')
  //   .data(ys)
  //   .enter()
  //   .append('circle')
  //   .attr('class', 'median')
  //   .attr('cx', (d) => x(d.attr))
  //   .attr('cy', (d) => y[d.attr](d.median))
  //   .attr('r', BOX_WIDTH / 16)
  //   .attr('fill', MEDIAN_COLOR)
  //   .attr('stroke', MEDIAN_COLOR)

  // Draw the axis:
  svg
    .selectAll('myAxis')
    .data(dimensions)
    .enter()
    .append('g')
    .attr('transform', (d) => `translate(${x(d) - BOX_WIDTH / 2}, 0)`)
    // Build the axis with the call function
    .each(function (d) {
      d3.select(this).call(d3.axisLeft().scale(y[d]))
    })
    // Add axis title
    .append('text')
    .style('text-anchor', 'middle')
    .attr('y', -9)
    .attr('x', BOX_WIDTH / 2)
    .text((d) => attrsmap[d])
    .style('fill', 'black')
    .style('font-size', 18)

  // // Add Line
  // svg.append("path")
  //   .datum(ptdata)
  //   .attr("d", d3.line()
  //     .x(function (d) { return x(d.key) })
  //     .y(function (d) { return y[d.key](d.val) })
  //   )
  //   .attr("fill", "none")
  //   .attr("stroke", PT_COLOR)
  //   .attr("stroke-width", 2.5)

  // Appends a Circle for the patient datapoint
  svg
    .selectAll('.dot')
    .data(ptdata)
    .enter()
    .append('circle')
    .attr('class', 'dot')
    .attr('cx', (d) => x(d.key))
    .attr('cy', (d) => y[d.key](d.val))
    .attr('r', 6)
    .attr('fill', PT_COLOR)
    .attr('stroke', 'white')
    .attr('stroke-width', 2)

  // svg.selectAll(".dot")
  //   .data(ptdata)
  //   .enter().append("path")
  //   .attr("class", "dot")
  //   .attr("d", "M 0.000 5.000 L 8.817 12.135 L 4.755 1.545 L 14.266 -4.635 L 2.939 -4.045 L 0.000 -15.000 L -2.939 -4.045 L -14.266 -4.635 L -4.755 1.545 L -8.817 12.135 L 0.000 5.000")
  //   .attr("transform", function (d) { return "translate(" + x(d.key) + " " + y[d.key](d.val) + ")"; })
  //   // .attr("cx", function (d) { return x(d.key) })
  //   // .attr("cy", function (d) { return y[d.key](d.val) })
  //   // .attr("r", 10)
  //   .attr("fill", PT_COLOR)
  //   .attr("stroke","black")

  // The path function take a row of the csv as input, and return x and y coordinates of the line to draw for this raw.
  // const linePath = (d) => d3.line()(dimensions.map((p) => [x(p), y[p](d[p])]))

  // // Draw the lines
  // svg
  //   .selectAll("myPath")
  //   .data(data)
  //   .enter().append("path")
  //   .attr("d", linePath)
  //   .style("fill", "none")
  //   .style("stroke", "#69b3a2")
  //   .style("opacity", 0.5)
}
