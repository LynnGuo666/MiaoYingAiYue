import axios from 'axios';
import { LoginCredentials, RegisterData, User, SheetMusic, PerformanceSession, TimeData } from '@/types';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// 请求拦截器 - 添加token
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// 响应拦截器 - 处理token过期
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      localStorage.removeItem('user');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// 认证相关API
export const authApi = {
  login: async (credentials: LoginCredentials) => {
    const response = await api.post('/users/login', credentials);
    return response.data;
  },

  register: async (data: RegisterData) => {
    const response = await api.post('/users/register', data);
    return response.data;
  },

  getCurrentUser: async (): Promise<User> => {
    const response = await api.get('/users/me');
    return response.data;
  },

  updateUser: async (data: Partial<User>): Promise<User> => {
    const response = await api.put('/users/me', data);
    return response.data;
  },
};

// 乐谱相关API
export const sheetMusicApi = {
  getAll: async (params?: { is_public?: boolean; skip?: number; limit?: number }): Promise<SheetMusic[]> => {
    const response = await api.get('/sheet-music/', { params });
    return response.data;
  },

  getById: async (id: number): Promise<SheetMusic> => {
    const response = await api.get(`/sheet-music/${id}`);
    return response.data;
  },

  create: async (data: FormData): Promise<SheetMusic> => {
    const response = await api.post('/sheet-music/', data, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response.data;
  },

  update: async (id: number, data: Partial<SheetMusic>): Promise<SheetMusic> => {
    const response = await api.put(`/sheet-music/${id}`, data);
    return response.data;
  },

  delete: async (id: number): Promise<void> => {
    await api.delete(`/sheet-music/${id}`);
  },

  getTracks: async (sheetMusicId: number) => {
    const response = await api.get(`/sheet-music/${sheetMusicId}/tracks`);
    return response.data;
  },
};

// 演奏相关API
export const performanceApi = {
  getSessions: async (params?: { status?: string; skip?: number; limit?: number }): Promise<PerformanceSession[]> => {
    const response = await api.get('/performance/sessions', { params });
    return response.data;
  },

  getSessionById: async (id: number): Promise<PerformanceSession> => {
    const response = await api.get(`/performance/sessions/${id}`);
    return response.data;
  },

  createSession: async (data: any): Promise<PerformanceSession> => {
    const response = await api.post('/performance/sessions', data);
    return response.data;
  },

  startSession: async (id: number): Promise<void> => {
    await api.post(`/performance/sessions/${id}/start`);
  },

  stopSession: async (id: number): Promise<void> => {
    await api.post(`/performance/sessions/${id}/stop`);
  },

  joinSession: async (id: number, data: { instrument: string }): Promise<any> => {
    const response = await api.post(`/performance/sessions/${id}/join`, data);
    return response.data;
  },
};

// 时间同步API
export const timeApi = {
  getServerTime: async (): Promise<TimeData> => {
    const response = await api.get('/time/server');
    return response.data;
  },

  syncTime: async (): Promise<any> => {
    const response = await api.get('/time/sync');
    return response.data;
  },
};

export default api;