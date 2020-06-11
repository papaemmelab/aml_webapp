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
      <sui-menu
        is="sui-sidebar"
        :visible="isSidebarVisible"
        width="wide"
        vertical
        animation="push"
      >
        <patient-input />
      </sui-menu>

      <sui-sidebar-pusher ref="content">
        <patient-outcome />
      </sui-sidebar-pusher>
    </sui-sidebar-pushable>
  </div>
</template>

<script>
import PatientInput from '@/components/PatientInput'
import PatientOutcome from '@/components/PatientOutcome'
import MskLogo from '@/assets/MskLogo'
import { mapGetters } from 'vuex'

export default {
  name: 'MainApp',
  components: {
    PatientInput,
    PatientOutcome,
    MskLogo,
  },
  data() {
    return {
      showSidebar: true,
    }
  },
  computed: {
    ...mapGetters(['isSidebarVisible']),
  },
  watch: {
    isSidebarVisible() {
      this.$refs.content.$el.classList.toggle('full-width')
    },
  },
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
  .ui.wide.left.sidebar {
    width: 450px !important;
  }
  .ui.visible.wide.left.sidebar ~ .pusher {
    transform: translate3d(450px, 0, 0);
  }
  .pushable {
    height: calc(100vh - 80px);
    .pusher {
      width: calc(100vw - 450px);
      height: 100%;
      overflow: scroll;
      transition: width 1s;
      &.full-width {
        width: 100%;
      }
    }
  }
  .ui.menu.navbar {
    height: 80px;
    margin: 0px;
    background: #2e68bd;
    border: 0px;
    border-radius: 0px;
    color: #ffffff;
    h1 {
      display: flex;
      position: absolute;
      margin: 0px;
      top: 15px;
      left: 70px;
    }
    small {
      display: flex;
      position: absolute;
      margin: 0px;
      top: 45px;
      left: 240px;
    }
    .logo {
      position: absolute;
      height: 44px;
      top: 15px;
      right: 70px;
    }
  }
  ::-webkit-scrollbar {
    width: 4px;
    height: 4px;
  }
}
</style>
