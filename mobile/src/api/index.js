import axios from 'axios';
import * as SecureStore from 'expo-secure-store';

// Replace with your actual IP address or tunnel URL
// Do NOT use 'localhost' (it won't work on physical devices)
// mobile/src/api/index.js
const BASE_URL = 'http://10.149.246.136:5000'; 

const apiClient = axios.create({
  baseURL: BASE_URL,
});

// Automatically add JWT to every request
apiClient.interceptors.request.use(async (config) => {
  const token = await SecureStore.getItemAsync('userToken');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export default apiClient;