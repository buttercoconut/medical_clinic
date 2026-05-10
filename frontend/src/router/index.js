import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import PatientList from '../components/PatientList.vue'
import DoctorList from '../components/DoctorList.vue'
import AppointmentList from '../components/AppointmentList.vue'
import MedicalRecordList from '../components/MedicalRecordList.vue'

const routes = [
  { path: '/', name: 'Home', component: HomeView },
  { path: '/patients', name: 'Patients', component: PatientList },
  { path: '/doctors', name: 'Doctors', component: DoctorList },
  { path: '/appointments', name: 'Appointments', component: AppointmentList },
  { path: '/records', name: 'MedicalRecords', component: MedicalRecordList },
]

const router = createRouter({
  history: createWebHistory(process.env.BASE_URL),
  routes,
})

export default router
