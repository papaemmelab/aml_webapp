<template>
  <div class="info-home ui container">
    <h2 class="ui header info-header">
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
    </div>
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
