'use client'

import { useEffect } from 'react'
import { authManager } from '@/lib/auth'
import { useQuery } from '@tanstack/react-query'

interface AuthProviderProps {
  children: React.ReactNode
}

export function AuthProvider({ children }: AuthProviderProps) {
  const { data: user, isLoading } = useQuery({
    queryKey: ['auth', 'user'],
    queryFn: async () => {
      if (authManager.isAuthenticated()) {
        return authManager.getCurrentUser()
      }
      return null
    },
    enabled: authManager.isAuthenticated(),
  })

  useEffect(() => {
    // 如果token存在但用户信息不存在，尝试获取用户信息
    if (authManager.isAuthenticated() && !user && !isLoading) {
      authManager.getCurrentUser().then(currentUser => {
        if (currentUser) {
          authManager.setCurrentUser(currentUser)
        } else {
          authManager.clearAuth()
        }
      })
    }
  }, [user, isLoading])

  return <>{children}</>
}