<template>
  <div>
    <h2>Medical Records</h2>
    <ul>
      <li v-for="r in records" :key="r.id">{{ r.id }}: {{ r.id }}</li>
    </ul>
  </div>
</template>
<script>
import { mapState } from 'vuex'
export default {
  computed: { ...mapState(['records']) },
  created() { this.$store.dispatch('fetchRecords') },
}
</script>
