<template>
  <div id="betaZ-plots"></div>
</template>

<script>
export default {
  name: "BetaZPlots",

  props: {
    data: {
      type: Object,
      default: () => ({}),
    },
  },

  mounted() {
  },

  watch: {
    data(newValue) {
      this.renderBarPlots(newValue)
    }
  },

  computed: {
  },

  data() {
    return {
      svg: null,
    };
  },

  methods: {
    renderBarPlots(data) {
      // remove previous plots if click calculate more than one times
      this.$d3
        .selectAll('#betaZ svg').remove()
      
      const betaZData = data['betaZ']
      this.renderBarPlot(betaZData['.1'], '1. Alive --> Alive in CR')
      this.renderBarPlot(betaZData['.3'], '2. Alive in CR --> Alive with Relapse')
      this.renderBarPlot(betaZData['.2'], '3. Alive --> Death without CR')
      this.renderBarPlot(betaZData['.4'], '4. Alive in CR --> Death in CR')
      this.renderBarPlot(betaZData['.5'], '5. Alive with Relapse --> Death with Relapse')
    },
    
    renderBarPlot(data, transition) {
      const POSITIVE_COLOR = "#9ee8ff",
        NEGATIVE_COLOR = "#ffe29e";

      // set the dimensions and margins of the graph
      const margin = { top: 30, right: 30, bottom: 50, left: 90 },
        width = 460 - margin.left - margin.right,
        height = 350 - margin.top - margin.bottom;

      // append the svg object to the body of the page
      this.svg = this.$d3
        .select("#betaZ")
        .append("svg")
        .attr("width", width + margin.left + margin.right)
        .attr("height", height + margin.top + margin.bottom)
        .append("g")
        .attr("transform", "translate(" + margin.left + "," + margin.top + ")");

      // Add X axis
      const x = this.$d3
        .scaleLinear()
        .domain(
          this.$d3.extent(data, function(d) {
            return parseFloat(d.BetaZ);
          })
        )
        .nice()
        .range([0, width]);
      this.svg
        .append("g")
        .attr("transform", "translate(0," + height + ")")
        .call(this.$d3.axisBottom(x))
        .selectAll("text")
        .attr("transform", "translate(-10,0)rotate(-45)")
        .style("text-anchor", "end");

      // Y axis
      const y = this.$d3
        .scaleBand()
        .range([0, height])
        .domain(
          data.map(function(d) {
            return d.comp;
          })
        )
        .padding(0.1);

      this.svg.append("g").call(this.$d3.axisLeft(y));

      //Bars
      this.svg
        .selectAll("myRect")
        .data(data)
        .enter()
        .append("rect")
        .attr(
          "class",
          d => "bar bar--" + (d.BetaZ < 0 ? "negative" : "positive")
        )
        .attr("x", d => x(Math.min(0, d.BetaZ)))
        .attr("y", d => y(d.comp))
        .attr("width", d => Math.abs(x(d.BetaZ) - x(0)))
        .attr("height", y.bandwidth())
        // .attr('fill', '#69b3a2')
        .attr("fill", d => (d.BetaZ < 0 ? NEGATIVE_COLOR : POSITIVE_COLOR));

      // title
      this.svg
        .append("text")
        .attr("x", width / 2)
        .attr("y", -10)
        .attr("text-anchor", "middle")
        .attr("font-size", "20px")
        .text(transition);

      // vertical line at 0
      this.svg
        .append("line")
        .attr("x1", x(0))
        .attr("y1", 0)
        .attr("x2", x(0))
        .attr("y2", height)
        .style("stroke-width", 2)
        .style("stroke", "black")
        .style("fill", "none");

      // x label
      this.svg
        .append("text")
        .attr(
          "transform",
          `translate(${width / 2},${height + margin.top + 10})`
        )
        .style("text-anchor", "middle")
        .attr("font-size", "10px")
        .text("against transition ⇔ toward transition");
    }
  }
};
</script>

