<template>
  <div class="back-button">
    <router-link to="/"
      ><i class="angle left icon" @click="$store.commit('toggleSidebar')"></i>
      Back home</router-link
    >
  </div>
</template>

<style lang="scss">
.back-button {
  float: left;
  a {
    color: #00113d;
    position: absolute;
    &:hover {
      color: #001133;
    }
  }
}
</style>
