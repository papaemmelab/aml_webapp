<template>
  <div class="supplementary">
    <h4 class="title">Event Summaries</h4>
    <sui-dropdown
      class="event-dropdown"
      fluid
      :options="options"
      search
      selection
      text="Select Event"
      v-model="current"
    />
    <img
      :src="`https://aml-app.s3.amazonaws.com/static/event_summary/${current}_overall_summary.png`"
      alt="event-summary"
      width="100%"
    />
  </div>
</template>

<script>
import events from '@/utils/events'

export default {
  name: 'EventSummaries',
  data() {
    const options = events.map(i => {
      return {
        key: i,
        value: i,
        text: i
      }
    })
    return {
      options,
      current: options[0].value
    }
  }
}
</script>

<style lang="scss">
  .supplementary {
    h4.title {
      color: #00113d;
    }

    .event-dropdown {
      padding-left: 16px;
      padding-right: 16px;
      font-family: DM Sans;

      input {
        border: 1px solid #dfe3ee;
        border-radius: 2px;
        color: #00113d;
        &:not(.search) {
          height: 50px;
        }
        &::placeholder {
          color: #c1c8d4;
          font-family: DM Sans;
        }
        &:focus {
          border-color: #2e68bd;
          border-radius: 2px;
        }
      }
    }
  }
</style>>
