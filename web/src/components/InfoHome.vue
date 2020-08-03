<template>
  <div class="info-home">
    <!-- <h2 class="ui header info-header">
      <i class="info icon"></i>
      <div class="content">Important Information</div>
    </h2>
    <div class="ui placeholder fluid">
      <div class="paragraph">
        <div class="line"></div>
        <div class="line"></div>
        <div class="line"></div>
        <div class="line"></div>
        <div class="line"></div>
      </div>

      <div class="paragraph">
        <div class="line"></div>
        <div class="line"></div>
        <div class="line"></div>
        <div class="line"></div>
      </div>

      <div class="paragraph">
        <div class="line"></div>
        <div class="line"></div>
        <div class="line"></div>
        <div class="line"></div>
        <div class="line"></div>
        <div class="line"></div>
      </div>
    </div>-->
    <h6 class="ui header info-header">
      <i class="info icon"></i>
      <div class="content">
        Input Patient Clinical Information in the left sidebar and click
        <i>Calculate</i>, to get patient outcome prediction and risk classification.
      </div>
    </h6>
  </div>
</template>

<script>
export default {
  name: 'InfoHome'
}
</script>

<style lang="scss">
.info-home {
  .ui.header.info-header {
    color: #00113d;
    font-family: DM Sans;
    font-size: 22px;
    padding: 16px;
  }
}
</style>
