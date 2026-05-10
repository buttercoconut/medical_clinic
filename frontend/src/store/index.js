import { createStore } from 'vuex'
import axios from 'axios'

const store = createStore({
  state: {
    patients: [],
    doctors: [],
    appointments: [],
    records: [],
  },
  mutations: {
    setPatients(state, patients) { state.patients = patients }
    , setDoctors(state, doctors) { state.doctors = doctors }
    , setAppointments(state, appointments) { state.appointments = appointments }
    , setRecords(state, records) { state.records = records }
  },
  actions: {
    async fetchPatients({ commit }) {
      const res = await axios.get('/patients')
      commit('setPatients', res.data)
    },
    async fetchDoctors({ commit }) {
      const res = await axios.get('/doctors')
      commit('setDoctors', res.data)
    },
    async fetchAppointments({ commit }) {
      const res = await axios.get('/appointments')
      commit('setAppointments', res.data)
    },
    async fetchRecords({ commit }) {
      const res = await axios.get('/records')
      commit('setRecords', res.data)
    },
  },
})

export default store
