<template>
  <div id="app">
    <div class="main-container">
      <nav-bar />
      <div class="router-view">
        <router-view />
      </div>
    </div>
  </div>
</template>

<script>
import NavBar from '@/components/NavBar.vue'

export default {
  name: 'App',
  components: {
    NavBar,
  }
}
</script>

<style lang="scss">
.router-view {
  margin-top: 80px;
  padding: 40px;
}
</style>
