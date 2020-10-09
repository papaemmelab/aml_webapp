<template>
  <div>

    <div class="flex-item_right">
      <event-summaries />
    </div>

  </div>
</template>

<script>
import EventSummaries from '@/components/EventSummaries'

export default {
  name: 'Supplementary',
  components: {
    EventSummaries
  }
}
</script>
