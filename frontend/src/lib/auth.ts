import { User } from '@/types';
import { authApi } from './api';

class AuthManager {
  private static instance: AuthManager;

  private constructor() {}

  public static getInstance(): AuthManager {
    if (!AuthManager.instance) {
      AuthManager.instance = new AuthManager();
    }
    return AuthManager.instance;
  }

  // 获取当前用户
  getCurrentUser(): User | null {
    const userStr = localStorage.getItem('user');
    if (!userStr) return null;

    try {
      return JSON.parse(userStr);
    } catch {
      return null;
    }
  }

  // 设置当前用户
  setCurrentUser(user: User): void {
    localStorage.setItem('user', JSON.stringify(user));
  }

  // 获取token
  getToken(): string | null {
    return localStorage.getItem('token');
  }

  // 设置token
  setToken(token: string): void {
    localStorage.setItem('token', token);
  }

  // 清除认证信息
  clearAuth(): void {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
  }

  // 检查是否已认证
  isAuthenticated(): boolean {
    return !!this.getToken();
  }

  // 检查权限
  hasRole(role: string): boolean {
    const user = this.getCurrentUser();
    return user?.role === role;
  }

  // 检查是否是管理员
  isAdmin(): boolean {
    return this.hasRole('admin');
  }

  // 检查是否是指挥
  isConductor(): boolean {
    return this.hasRole('conductor') || this.isAdmin();
  }

  // 登录
  async login(username: string, password: string): Promise<User> {
    const response = await authApi.login({ username, password });
    this.setToken(response.access_token);

    const user = await authApi.getCurrentUser();
    this.setCurrentUser(user);
    return user;
  }

  // 注册
  async register(data: any): Promise<User> {
    const user = await authApi.register(data);
    return user;
  }

  // 登出
  logout(): void {
    this.clearAuth();
    window.location.href = '/login';
  }

  // 更新用户信息
  async updateUser(data: Partial<User>): Promise<User> {
    const user = await authApi.updateUser(data);
    this.setCurrentUser(user);
    return user;
  }
}

export const authManager = AuthManager.getInstance();
export default authManager;