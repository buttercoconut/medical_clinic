import { createStore } from 'vuex';

export default createStore({
  state: {
    patients: [],
    appointments: []
  },
  mutations: {
    setPatients(state, patients) {
      state.patients = patients;
    },
    addAppointment(state, appointment) {
      state.appointments.push(appointment);
    }
  },
  actions: {
    fetchPatients({ commit }) {
      // placeholder for API call
      const dummy = [
        { id: 1, name: 'John Doe', age: 30 },
        { id: 2, name: 'Jane Smith', age: 25 }
      ];
      commit('setPatients', dummy);
    },
    createAppointment({ commit }, appointment) {
      commit('addAppointment', appointment);
    }
  },
  getters: {
    allPatients(state) {
      return state.patients;
    }
  }
});