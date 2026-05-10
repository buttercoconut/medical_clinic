<template>
  <div>
    <h2>Appointments</h2>
    <ul>
      <li v-for="a in appointments" :key="a.id">{{ a.id }}: {{ a.id }}</li>
    </ul>
  </div>
</template>
<script>
import { mapState } from 'vuex'
export default {
  computed: { ...mapState(['appointments']) },
  created() { this.$store.dispatch('fetchAppointments') },
}
</script>
