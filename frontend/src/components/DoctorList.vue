<template>
  <div>
    <h2>Doctors</h2>
    <ul>
      <li v-for="d in doctors" :key="d.id">{{ d.name }} ({{ d.id }})</li>
    </ul>
  </div>
</template>
<script>
import { mapState } from 'vuex'
export default {
  computed: { ...mapState(['doctors']) },
  created() { this.$store.dispatch('fetchDoctors') },
}
</script>
