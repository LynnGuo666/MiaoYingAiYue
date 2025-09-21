import { User, LoginCredentials, RegisterData } from '@/types';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

class AuthManager {
  private token: string | null = null;
  private user: User | null = null;

  constructor() {
    if (typeof window !== 'undefined') {
      this.token = localStorage.getItem('token');
      const userStr = localStorage.getItem('user');
      if (userStr) {
        this.user = JSON.parse(userStr);
      }
    }
  }

  async login(username: string, password: string): Promise<void> {
    const response = await fetch(`${API_BASE_URL}/api/auth/login`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ username, password }),
    });

    if (!response.ok) {
      throw new Error('登录失败');
    }

    const data = await response.json();
    this.token = data.access_token;
    this.user = data.user;

    if (typeof window !== 'undefined') {
      if (this.token) {
        localStorage.setItem('token', this.token);
      }
      if (this.user) {
        localStorage.setItem('user', JSON.stringify(this.user));
      }
    }
  }

  async register(userData: RegisterData): Promise<void> {
    const response = await fetch(`${API_BASE_URL}/api/auth/register`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(userData),
    });

    if (!response.ok) {
      throw new Error('注册失败');
    }

    const data = await response.json();
    this.token = data.access_token;
    this.user = data.user;

    if (typeof window !== 'undefined') {
      if (this.token) {
        localStorage.setItem('token', this.token);
      }
      if (this.user) {
        localStorage.setItem('user', JSON.stringify(this.user));
      }
    }
  }

  logout(): void {
    this.token = null;
    this.user = null;
    if (typeof window !== 'undefined') {
      localStorage.removeItem('token');
      localStorage.removeItem('user');
    }
  }

  getToken(): string | null {
    return this.token;
  }

  getUser(): User | null {
    return this.user;
  }

  getCurrentUser(): User | null {
    return this.user;
  }

  isAuthenticated(): boolean {
    return !!this.token;
  }
}

export const authManager = new AuthManager();