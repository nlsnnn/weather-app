import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const weatherAPI = {
  getLatest: async () => {
    const response = await api.get('/weather/latest');
    return response.data;
  },

  getRecent: async (limit = 50) => {
    const response = await api.get('/weather/recent', {
      params: { limit },
    });
    return response.data;
  },

  getRange: async (dateFrom, dateTo) => {
    const response = await api.get('/weather/range', {
      params: {
        date_from: dateFrom,
        date_to: dateTo,
      },
    });
    return response.data;
  },
};

export default weatherAPI;
