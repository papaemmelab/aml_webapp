<template>
  <div>
    <!-- Navbar -->
    <sui-menu class="navbar">
      <h1>AML Risk Calculator 🎯</h1>
      <msk-logo class="logo" />
    </sui-menu>

    <!-- Content and sidebar -->
    <sui-sidebar-pushable style="height: 100vh">
      <!-- animation="push" -->
      <!-- @click="showSidebar = !showSidebar" -->
      <sui-menu is="sui-sidebar" :visible="showSidebar" width="wide" vertical>
        <patient-input />
        <input-footer />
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
import InputFooter from '@/components/InputFooter'
import MskLogo from '@/assets/MskLogo'

export default {
  name: 'MainApp',
  components: {
    PatientInput,
    PatientOutcome,
    InputFooter,
    MskLogo,
  },
  data() {
    return {
      showSidebar: true,
    }
  },
}
</script>

<style lang="scss">
body {
  margin: 0px;
}
.ui.wide.left.sidebar {
  width: 400px;
  padding: 24px;
}
.ui.menu.navbar {
  height: 130px;
  margin: 0px;
  background: #2e68bd;
  border: 0px;
  border-radius: 0px;
  h1 {
    font-family: DM Sans;
    display: flex;
    color: #ffffff;
    position: absolute;
    margin: 0px;
    top: 44px;
    left: 70px;
  }
  .logo {
    position: absolute;
    height: 44px;
    top: 44px;
    right: 70px;
  }
}
</style>
