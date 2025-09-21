import {
  User,
  SheetMusic,
  PerformanceSession,
  SessionParticipant,
  TimeData,
  LoginCredentials,
  RegisterData
} from '@/types';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

class ApiClient {
  public getAuthHeaders(): Record<string, string> {
    const token = localStorage.getItem('token');
    return token ? { Authorization: `Bearer ${token}` } : {};
  }

  // Auth APIs
  async login(credentials: LoginCredentials) {
    const response = await fetch(`${API_BASE_URL}/api/auth/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(credentials),
    });
    return response.json();
  }

  async register(data: RegisterData) {
    const response = await fetch(`${API_BASE_URL}/api/auth/register`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data),
    });
    return response.json();
  }

  async getCurrentUser(): Promise<User> {
    const response = await fetch(`${API_BASE_URL}/api/auth/me`, {
      headers: this.getAuthHeaders(),
    });
    return response.json();
  }

  // Sheet Music APIs
  async getSheetMusicList(): Promise<SheetMusic[]> {
    const response = await fetch(`${API_BASE_URL}/api/sheet-music/`);
    return response.json();
  }

  async getSheetMusic(id: number): Promise<SheetMusic> {
    const response = await fetch(`${API_BASE_URL}/api/sheet-music/${id}`);
    return response.json();
  }

  async uploadSheetMusic(formData: FormData): Promise<SheetMusic> {
    const response = await fetch(`${API_BASE_URL}/api/sheet-music/upload`, {
      method: 'POST',
      headers: this.getAuthHeaders(),
      body: formData,
    });
    return response.json();
  }

  // Performance APIs
  async getPerformanceSessions(): Promise<PerformanceSession[]> {
    const response = await fetch(`${API_BASE_URL}/api/performance/`);
    return response.json();
  }

  async getPerformanceSession(id: number): Promise<PerformanceSession> {
    const response = await fetch(`${API_BASE_URL}/api/performance/${id}`);
    return response.json();
  }

  async createPerformanceSession(data: Partial<PerformanceSession>): Promise<PerformanceSession> {
    const response = await fetch(`${API_BASE_URL}/api/performance/`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        ...this.getAuthHeaders(),
      },
      body: JSON.stringify(data),
    });
    return response.json();
  }

  async joinSession(sessionId: number, instrument: string): Promise<SessionParticipant> {
    const response = await fetch(`${API_BASE_URL}/api/performance/${sessionId}/join`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        ...this.getAuthHeaders(),
      },
      body: JSON.stringify({ instrument }),
    });
    return response.json();
  }

  async leaveSession(sessionId: number): Promise<void> {
    await fetch(`${API_BASE_URL}/api/performance/${sessionId}/leave`, {
      method: 'POST',
      headers: this.getAuthHeaders(),
    });
  }

  // Time API
  async getTime(): Promise<TimeData> {
    const response = await fetch(`${API_BASE_URL}/api/time/`);
    return response.json();
  }

  // User APIs
  async getUsers(): Promise<User[]> {
    const response = await fetch(`${API_BASE_URL}/api/users/`, {
      headers: this.getAuthHeaders(),
    });
    return response.json();
  }

  async getUser(id: number): Promise<User> {
    const response = await fetch(`${API_BASE_URL}/api/users/${id}`, {
      headers: this.getAuthHeaders(),
    });
    return response.json();
  }

  async updateUserProfile(id: number, data: Partial<User>): Promise<User> {
    const response = await fetch(`${API_BASE_URL}/api/users/${id}`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
        ...this.getAuthHeaders(),
      },
      body: JSON.stringify(data),
    });
    return response.json();
  }
}

export const apiClient = new ApiClient();

// Export individual APIs for easier imports
export const authApi = {
  login: apiClient.login.bind(apiClient),
  register: apiClient.register.bind(apiClient),
  getCurrentUser: apiClient.getCurrentUser.bind(apiClient),
};

export const sheetMusicApi = {
  getList: apiClient.getSheetMusicList.bind(apiClient),
  getById: apiClient.getSheetMusic.bind(apiClient),
  upload: apiClient.uploadSheetMusic.bind(apiClient),
};

export const performanceApi = {
  getSessions: apiClient.getPerformanceSessions.bind(apiClient),
  getSession: apiClient.getPerformanceSession.bind(apiClient),
  createSession: apiClient.createPerformanceSession.bind(apiClient),
  joinSession: apiClient.joinSession.bind(apiClient),
  leaveSession: apiClient.leaveSession.bind(apiClient),
  startSession: async (sessionId: number) => {
    const response = await fetch(`${API_BASE_URL}/api/performance/${sessionId}/start`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        ...apiClient.getAuthHeaders(),
      },
    });
    return response.json();
  },
  stopSession: async (sessionId: number) => {
    const response = await fetch(`${API_BASE_URL}/api/performance/${sessionId}/stop`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        ...apiClient.getAuthHeaders(),
      },
    });
    return response.json();
  },
};

export const timeApi = {
  getTime: apiClient.getTime.bind(apiClient),
};

export const userApi = {
  getUsers: apiClient.getUsers.bind(apiClient),
  getUser: apiClient.getUser.bind(apiClient),
  updateProfile: apiClient.updateUserProfile.bind(apiClient),
};