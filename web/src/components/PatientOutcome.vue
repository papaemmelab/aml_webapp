<template>
  <sui-container fluid>
    <!-- Patient Summary  -->
    <div>
      <h2>
        <span class="grey--text">Patient Risk Assesment: </span>
      </h2>

      <div class="ui grid">
        <div class="five wide column">
          <table class="ui very basic collapsing celled table">
            <tbody>
              <tr>
                <td>
                  <h4 class="ui image header">
                    <div class="content">
                      New Proposal Classification
                      <div class="sub header"></div>
                    </div>
                  </h4>
                </td>
                <td>
                  <div class="ui label orange">INTERMEDIATE</div>
                </td>
              </tr>
              <tr>
                <td>
                  <h4 class="ui image header">
                    <div class="content">
                      ELN Classification
                      <div class="sub header"></div>
                    </div>
                  </h4>
                </td>
                <td>
                  <div class="ui label red">ADVERSE</div>
                </td>
              </tr>
              <tr>
                <td>
                  <h4 class="ui image header">
                    <div class="content">
                      Age
                      <div class="sub header"></div>
                    </div>
                  </h4>
                </td>
                <td>
                  62 years-old
                </td>
              </tr>
              <tr>
                <td>
                  <h4 class="ui image header">
                    <div class="content">
                      Bone Marrow Blasts
                      <div class="sub header"></div>
                    </div>
                  </h4>
                </td>
                <td>
                  25%
                </td>
              </tr>
            </tbody>
          </table>
        </div>
        <div class="ten wide column">
          <div id="cohort_distribution"></div>
        </div>
      </div>
    </div>

    <!-- Classification Info Tabs-->
    <div class="tab">
      <button class="tablinks active" onclick="openTab(event, 'tab1')">
        Patient Summary
      </button>
      <button class="tablinks" onclick="openTab(event, 'tab2')">
        Contributing Factors
      </button>
      <button class="tablinks" onclick="openTab(event, 'tab3')">
        Forest Plots
      </button>
    </div>
    <div id="tab1" class="tabcontent" style="display: block;">
      <div class="ui big text loader">
        Loading Patient Model
        <br />
        Research Only...
      </div>
      <div id="patient-diagnosis-chart">
        <h2 class="title"></h2>
      </div>
      <div id="patient-CR-chart">
        <h2 class="title"></h2>
      </div>
      <hr style="width:100%;text-align:left;margin-left:0" />
      <div id="average-diagnosis-chart">
        <h2 class="title"></h2>
      </div>
      <div id="average-CR-chart">
        <h2 class="title"></h2>
      </div>
    </div>
    <div id="tab2" class="tabcontent">
      <p style="text-align:center;">
        <img
          src="https://aml-app.s3.amazonaws.com/static/transition.png"
          alt="transition"
          width="300"
          height="200"
        />
      </p>
      <div id="betaZ"></div>
    </div>
    <div id="tab3" class="tabcontent">
      <img
        src="https://aml-app.s3.amazonaws.com/static/forest_plot_1.png"
        alt="forest_plots"
        width="1200"
        height="700"
      />
      <img
        src="https://aml-app.s3.amazonaws.com/static/forest_plot_2.png"
        alt="forest_plots"
        width="1200"
        height="700"
      />
      <img
        src="https://aml-app.s3.amazonaws.com/static/forest_plot_3.png"
        alt="forest_plots"
        width="1200"
        height="700"
      />
      <img
        src="https://aml-app.s3.amazonaws.com/static/forest_plot_4.png"
        alt="forest_plots"
        width="1200"
        height="700"
      />
      <img
        src="https://aml-app.s3.amazonaws.com/static/forest_plot_5.png"
        alt="forest_plots"
        width="1200"
        height="700"
      />
    </div>
  </sui-container>
</template>

<script>
export default {
  name: 'PatientOutcome',
}
</script>
