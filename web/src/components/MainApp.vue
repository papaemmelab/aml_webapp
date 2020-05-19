<template>
  <div class="main-container">
    <!-- Navbar -->
    <sui-menu class="navbar">
      <h1>AML Risk Calculator 🎯</h1>
      <small>by Papaemmanuil Lab</small>
      <msk-logo class="logo" />
    </sui-menu>

    <!-- Content and sidebar -->
    <sui-sidebar-pushable>
      <!-- animation="push" -->
      <!-- @click="showSidebar = !showSidebar" -->
      <sui-menu
        is="sui-sidebar"
        :visible="showSidebar"
        width="wide"
        vertical
      >
        <patient-input />
      </sui-menu>

      <sui-sidebar-pusher>
        <patient-outcome />
      </sui-sidebar-pusher>
    </sui-sidebar-pushable>
  </div>
</template>

<script>
import PatientInput from '@/components/PatientInput'
import PatientOutcome from '@/components/PatientOutcome'
// import InputFooter from '@/components/InputFooter'
import MskLogo from '@/assets/MskLogo'

export default {
  name: 'MainApp',
  components: {
    PatientInput,
    PatientOutcome,
    // InputFooter,
    MskLogo
  },
  data() {
    return {
      showSidebar: true
    }
  }
}
</script>

<style lang="scss">
body {
  margin: 0px;
  font-family: DM Sans;
  // background: #e5e5e5 !important;
}

.main-container {
  height: 100vh;
  .pushable {
    height: calc(100vh - 130px);
  }
  .ui.wide.left.sidebar {
    width: 450px !important;
  }
  .ui.visible.wide.left.sidebar ~ .pusher {
    transform: translate3d(450px, 0, 0);
  }
  .ui.menu.navbar {
    height: 130px;
    margin: 0px;
    background: #2e68bd;
    border: 0px;
    border-radius: 0px;
    color: #ffffff;
    h1 {
      display: flex;
      position: absolute;
      margin: 0px;
      top: 44px;
      left: 70px;
    }
    small {
      display: flex;
      position: absolute;
      margin: 0px;
      top: 76px;
      left: 250px;
    }
    .logo {
      position: absolute;
      height: 44px;
      top: 44px;
      right: 70px;
    }
  }
  ::-webkit-scrollbar {
    width: 4px;
    height: 4px;
  }
}
</style>
