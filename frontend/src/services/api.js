import axios from 'axios';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000';

// Create axios instance
const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Auth APIs
export const register = async (email, password, name) => {
  const response = await api.post('/api/auth/register', { email, password, name });
  if (response.data.token) {
    localStorage.setItem('token', response.data.token);
    localStorage.setItem('user', JSON.stringify(response.data.user));
  }
  return response.data;
};

export const login = async (email, password) => {
  const response = await api.post('/api/auth/login', { email, password });
  if (response.data.token) {
    localStorage.setItem('token', response.data.token);
    localStorage.setItem('user', JSON.stringify(response.data.user));
  }
  return response.data;
};

export const logout = () => {
  localStorage.removeItem('token');
  localStorage.removeItem('user');
};

export const getCurrentUser = () => {
  const user = localStorage.getItem('user');
  return user ? JSON.parse(user) : null;
};

export const isAuthenticated = () => {
  return !!localStorage.getItem('token');
};

// Code transformation APIs
export const obfuscateCode = async (code, language = 'python') => {
  const response = await api.post('/api/obfuscate', { code, language });
  return response.data;
};

export const convertCode = async (code, from = 'python', to = 'java') => {
  const response = await api.post('/api/convert', { code, from, to });
  return response.data;
};

export const fixStyle = async (code, language = 'python') => {
  const response = await api.post('/api/fix-style', { code, language });
  return response.data;
};

// Get supported languages
export const getSupportedLanguages = async () => {
  const response = await api.get('/api/languages');
  return response.data;
};

// History API
export const getHistory = async (limit = 50, skip = 0) => {
  const response = await api.get('/api/history', { params: { limit, skip } });
  return response.data;
};

export default api;
