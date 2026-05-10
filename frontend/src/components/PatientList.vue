<template>
  <div>
    <h2>Patients</h2>
    <ul>
      <li v-for="p in patients" :key="p.id">{{ p.name }} ({{ p.id }})</li>
    </ul>
  </div>
</template>
<script>
import { mapState } from 'vuex'
export default {
  computed: { ...mapState(['patients']) },
  created() { this.$store.dispatch('fetchPatients') },
}
</script>
