<template lang="html">
  <div>
    <sui-modal v-model="open">
      <sui-modal-header>Low Confidence Model</sui-modal-header>
      <sui-modal-content image>
        <sui-modal-description>
          <sui-header>Default Profile Image</sui-header>
          <p>
            Some values are outside the 95% confidence interval of the cohort range.
            This would impact in a lower confidence of the calculated model.
          </p>
        </sui-modal-description>
      </sui-modal-content>
      <sui-modal-actions>
        <sui-button negative @click.native="toggle">
          Dismiss
        </sui-button>
        <sui-button positive @click.native="toggle">
          I'm aware. Continue
        </sui-button>
      </sui-modal-actions>
    </sui-modal>
  </div>
</template>

<script>
export default {
  name: 'WarningModal',
  data() {
    return { open: false };
  },
  methods: {
    toggle() {
      this.open = !this.open;
    },
  },
};
</script>

<style lang="scss">
.info-home {
  .ui.header.info-header {
    color: #00113d;
    font-family: DM Sans;
    font-size: 18px;
    font-weight: 300;
    padding: 16px;
    // position: fixed;
    strong {
      font-style: italic;
    }
    span {
      cursor: pointer;
      font-weight: 700;
    }
  }
}
</style>
