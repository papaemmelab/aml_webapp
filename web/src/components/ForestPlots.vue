<template>
  <div class="forest-plots">
    <h4 class="titles">Hazard Ratio for Alive &#8594; Alive in CR, 76.6% </h4>

    <sui-table celled padded>
      <sui-table-header>
        <sui-table-row text-align="center">
          <sui-table-header-cell single-line
            >Component</sui-table-header-cell
          >
          <sui-table-header-cell>Category</sui-table-header-cell>
          <sui-table-header-cell>Reference</sui-table-header-cell>
          <sui-table-header-cell>Forest Plot</sui-table-header-cell>
          <sui-table-header-cell>p-value</sui-table-header-cell>
        </sui-table-row>
      </sui-table-header>

      <sui-table-body>
        <sui-table-row>
          <sui-table-cell>
            <h5 is="sui-header" text-align="center">gender</h5>
          </sui-table-cell>
          <sui-table-cell>
            <div>Female (n=1493)</div><br />
            <div>Male (n=1806)</div>
          </sui-table-cell>
          <sui-table-cell text-align="center">
            <div>reference</div><br />
            <div>1.01, (0.93 - 1.10)</div>
          </sui-table-cell>
          <sui-table-cell text-align="right">
            <svg width="400" height="30">
              <rect width="400" height="10" style="fill: white; stroke-width: 3;stroke: rgb(0, 0, 0);"></rect>
              <rect width="400" height="3" style="fill: black; stroke-width: 3; stroke: rgb(0, 0, 0);"></rect>
            </svg>
          </sui-table-cell>
          <sui-table-cell>
            <div> - </div><br />
            <div>0.773</div>
          </sui-table-cell>
        </sui-table-row>

      </sui-table-body>
    </sui-table>


    <img
      v-for="i in [1, 2, 3, 4, 5]"
      :key="i"
      :src="`https://aml-app.s3.amazonaws.com/static/forest_plot_${i}.png`"
      alt="forest_plots"
      width="1200"
      height="700"
    />
  </div>
</template>

<style lang="scss">
.forest-plots {
  h4.titles {
    color: #00113d;
    text-align: center;
  }
  .ui.table.celled.padded td {
    padding: 0.5em !important;
    line-height: 1em;
  }
}
</style>
