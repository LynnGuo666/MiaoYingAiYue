'use client'

import Link from 'next/link'
import { Button } from '@/components/ui/button'
import { authManager } from '@/lib/auth'
import { useQuery } from '@tanstack/react-query'
import {
  Home,
  Music,
  Users,
  Settings,
  LogOut,
  User,
  Plus
} from 'lucide-react'

export function Header() {
  const { data: user } = useQuery({
    queryKey: ['auth', 'user'],
    queryFn: () => authManager.getCurrentUser(),
    enabled: authManager.isAuthenticated(),
  })

  const handleLogout = () => {
    authManager.logout()
  }

  return (
    <header className="bg-white dark:bg-gray-800 shadow-sm border-b">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-16">
          {/* Logo */}
          <div className="flex items-center">
            <Link href="/" className="flex items-center space-x-2">
              <div className="text-2xl">🎵</div>
              <span className="text-xl font-bold text-gray-900 dark:text-white">
                喵嘤爱乐乐团
              </span>
            </Link>
          </div>

          {/* Navigation */}
          {user && (
            <nav className="hidden md:flex space-x-8">
              <Link
                href="/"
                className="text-gray-700 dark:text-gray-300 hover:text-gray-900 dark:hover:text-white px-3 py-2 rounded-md text-sm font-medium flex items-center space-x-1"
              >
                <Home className="w-4 h-4" />
                <span>首页</span>
              </Link>
              <Link
                href="/sheet-music"
                className="text-gray-700 dark:text-gray-300 hover:text-gray-900 dark:hover:text-white px-3 py-2 rounded-md text-sm font-medium flex items-center space-x-1"
              >
                <Music className="w-4 h-4" />
                <span>乐谱库</span>
              </Link>
              <Link
                href="/performance"
                className="text-gray-700 dark:text-gray-300 hover:text-gray-900 dark:hover:text-white px-3 py-2 rounded-md text-sm font-medium flex items-center space-x-1"
              >
                <Users className="w-4 h-4" />
                <span>演奏厅</span>
              </Link>
              {(user.role === 'admin' || user.role === 'conductor') && (
                <Link
                  href="/admin"
                  className="text-gray-700 dark:text-gray-300 hover:text-gray-900 dark:hover:text-white px-3 py-2 rounded-md text-sm font-medium flex items-center space-x-1"
                >
                  <Settings className="w-4 h-4" />
                  <span>管理</span>
                </Link>
              )}
            </nav>
          )}

          {/* User Menu */}
          <div className="flex items-center space-x-4">
            {user ? (
              <>
                <div className="hidden md:flex items-center space-x-2">
                  <User className="w-4 h-4 text-gray-500" />
                  <span className="text-sm text-gray-700 dark:text-gray-300">
                    {user.username}
                  </span>
                  {user.role === 'admin' && (
                    <span className="text-xs bg-red-100 text-red-800 px-2 py-1 rounded-full">
                      管理员
                    </span>
                  )}
                  {user.role === 'conductor' && (
                    <span className="text-xs bg-blue-100 text-blue-800 px-2 py-1 rounded-full">
                      指挥
                    </span>
                  )}
                </div>
                <Button
                  variant="outline"
                  size="sm"
                  onClick={handleLogout}
                  className="flex items-center space-x-1"
                >
                  <LogOut className="w-4 h-4" />
                  <span>退出</span>
                </Button>
              </>
            ) : (
              <div className="flex items-center space-x-2">
                <Link href="/login">
                  <Button variant="outline" size="sm">
                    登录
                  </Button>
                </Link>
                <Link href="/register">
                  <Button size="sm">注册</Button>
                </Link>
              </div>
            )}
          </div>
        </div>
      </div>
    </header>
  )
}