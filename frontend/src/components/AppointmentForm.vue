<template>
  <div>
    <h2>Schedule Appointment</h2>
    <form @submit.prevent="submitForm">
      <label>Patient ID:</input type="number" v-model="patientId" required /</label>
      <label>Date:</input type="date" v-model="date" required /</label>
      <label>Time:</input type="time" v-model="time" required /</label>
      <button type="submit">Book</button>
    </form>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import { useStore } from 'vuex';

const store = useStore();
const patientId = ref('');
const date = ref('');
const time = ref('');

function submitForm() {
  const appointment = {
    patientId: Number(patientId.value),
    date: date.value,
    time: time.value
  };
  store.dispatch('createAppointment', appointment);
  alert('Appointment booked!');
}
</script>
