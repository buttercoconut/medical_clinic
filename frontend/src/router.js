import { createRouter, createWebHistory } from 'vue-router';
import PatientList from './components/PatientList.vue';
import AppointmentForm from './components/AppointmentForm.vue';

const routes = [
  { path: '/', name: 'Home', component: PatientList },
  { path: '/appointment', name: 'Appointment', component: AppointmentForm }
];

const router = createRouter({
  history: createWebHistory(),
  routes
});

export default router;
