import axios from 'axios'
const api = axios.create({ baseURL: '/api' })

export async function predict(disease, payload, mode = 'classical') {
  const url = mode === 'quantum' ? `/${disease}/predict/quantum` : `/${disease}/predict`
  const { data } = await api.post(url, payload)
  return data
}
export async function getHistory() {
  const { data } = await api.get('/history/')
  return data
}
