'use client'

import { useState, useEffect } from 'react'
import { Header } from '@/components/layout/header'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { useQuery, useMutation } from '@tanstack/react-query'
import { performanceApi, timeApi } from '@/lib/api'
import { authManager } from '@/lib/auth'
import {
  Users,
  Play,
  Pause,
  Square,
  Clock,
  Calendar,
  Music,
  UserPlus,
  Settings
} from 'lucide-react'
import type { PerformanceSession, TimeData } from '@/types'

export default function PerformancePage() {
  const [currentTime, setCurrentTime] = useState<TimeData | null>(null)
  const [selectedSession, setSelectedSession] = useState<PerformanceSession | null>(null)

  const { data: sessions, isLoading } = useQuery({
    queryKey: ['performanceSessions'],
    queryFn: () => performanceApi.getSessions(),
  })

  const { data: serverTime } = useQuery({
    queryKey: ['serverTime'],
    queryFn: () => timeApi.getServerTime(),
    refetchInterval: 1000, // 每秒更新一次
  })

  const startSessionMutation = useMutation({
    mutationFn: (sessionId: number) => performanceApi.startSession(sessionId),
  })

  const stopSessionMutation = useMutation({
    mutationFn: (sessionId: number) => performanceApi.stopSession(sessionId),
  })

  useEffect(() => {
    if (serverTime) {
      setCurrentTime(serverTime)
    }
  }, [serverTime])

  const handleStartSession = async (sessionId: number) => {
    try {
      await startSessionMutation.mutateAsync(sessionId)
    } catch (error) {
      console.error('Failed to start session:', error)
    }
  }

  const handleStopSession = async (sessionId: number) => {
    try {
      await stopSessionMutation.mutateAsync(sessionId)
    } catch (error) {
      console.error('Failed to stop session:', error)
    }
  }

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'live':
        return 'bg-green-100 text-green-800 dark:bg-green-900 dark:text-green-200'
      case 'scheduled':
        return 'bg-blue-100 text-blue-800 dark:bg-blue-900 dark:text-blue-200'
      case 'preparing':
        return 'bg-yellow-100 text-yellow-800 dark:bg-yellow-900 dark:text-yellow-200'
      case 'ended':
        return 'bg-gray-100 text-gray-800 dark:bg-gray-800 dark:text-gray-200'
      default:
        return 'bg-gray-100 text-gray-800 dark:bg-gray-800 dark:text-gray-200'
    }
  }

  const getStatusText = (status: string) => {
    switch (status) {
      case 'live':
        return '进行中'
      case 'scheduled':
        return '已安排'
      case 'preparing':
        return '准备中'
      case 'ended':
        return '已结束'
      case 'paused':
        return '已暂停'
      case 'cancelled':
        return '已取消'
      default:
        return status
    }
  }

  const user = authManager.getCurrentUser()

  return (
    <div className="min-h-screen bg-gray-50 dark:bg-gray-900">
      <Header />

      <main className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
        <div className="px-4 py-6 sm:px-0">
          {/* Header */}
          <div className="flex justify-between items-center mb-8">
            <div>
              <h1 className="text-3xl font-bold text-gray-900 dark:text-white">
                🎭 演奏厅
              </h1>
              <p className="text-gray-600 dark:text-gray-400 mt-2">
                实时同步音乐演奏，体验完美的协作
              </p>
            </div>
            {user && (user.role === 'admin' || user.role === 'conductor') && (
              <Button>
                <Settings className="h-4 w-4 mr-2" />
                创建会话
              </Button>
            )}
          </div>

          {/* Time Sync Status */}
          <Card className="mb-8">
            <CardHeader>
              <CardTitle className="flex items-center space-x-2">
                <Clock className="h-5 w-5" />
                <span>时间同步状态</span>
              </CardTitle>
              <CardDescription>
                服务器时间同步信息
              </CardDescription>
            </CardHeader>
            <CardContent>
              {currentTime ? (
                <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                  <div className="text-center">
                    <div className="text-2xl font-mono font-bold text-green-600">
                      {currentTime.chinese_time}
                    </div>
                    <div className="text-sm text-gray-500">中国标准时间</div>
                  </div>
                  <div className="text-center">
                    <div className="text-2xl font-mono font-bold text-blue-600">
                      {currentTime.timestamp_ms}
                    </div>
                    <div className="text-sm text-gray-500">时间戳 (毫秒)</div>
                  </div>
                  <div className="text-center">
                    <div className={`text-2xl font-mono font-bold ${
                      Math.abs(currentTime.offset_ms) < 20 ? 'text-green-600' : 'text-red-600'
                    }`}>
                      {currentTime.offset_ms}ms
                    </div>
                    <div className="text-sm text-gray-500">时间偏移</div>
                  </div>
                </div>
              ) : (
                <div className="text-center py-4">
                  <div className="animate-spin rounded-full h-6 w-6 border-b-2 border-gray-900 mx-auto"></div>
                  <p className="text-sm text-gray-500 mt-2">正在同步时间...</p>
                </div>
              )}
            </CardContent>
          </Card>

          {/* Active Sessions */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
            {/* Sessions List */}
            <div>
              <h2 className="text-xl font-semibold text-gray-900 dark:text-white mb-4">
                演奏会话
              </h2>

              {isLoading ? (
                <div className="flex justify-center items-center h-64">
                  <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-gray-900"></div>
                </div>
              ) : (
                <div className="space-y-4">
                  {sessions?.map((session: PerformanceSession) => (
                    <Card
                      key={session.id}
                      className={`cursor-pointer transition-all ${
                        selectedSession?.id === session.id ? 'ring-2 ring-blue-500' : 'hover:shadow-lg'
                      }`}
                      onClick={() => setSelectedSession(session)}
                    >
                      <CardHeader>
                        <div className="flex items-start justify-between">
                          <div className="flex-1">
                            <CardTitle className="text-lg">
                              会话 #{session.id}
                            </CardTitle>
                            <CardDescription className="mt-1">
                              乐谱ID: {session.sheet_music_id}
                            </CardDescription>
                          </div>
                          <span className={`px-2 py-1 rounded-full text-xs ${getStatusColor(session.status)}`}>
                            {getStatusText(session.status)}
                          </span>
                        </div>
                      </CardHeader>
                      <CardContent>
                        <div className="space-y-2">
                          <div className="flex items-center justify-between text-sm">
                            <div className="flex items-center space-x-1">
                              <Calendar className="h-3 w-3" />
                              <span>{new Date(session.scheduled_time).toLocaleString('zh-CN')}</span>
                            </div>
                            <div className="flex items-center space-x-1">
                              <Users className="h-3 w-3" />
                              <span>{session.max_participants} 人</span>
                            </div>
                          </div>

                          <div className="flex items-center justify-between text-sm">
                            <span>速度: {session.tempo_multiplier}x</span>
                            <span>指挥ID: {session.conductor_id}</span>
                          </div>

                          {user && (user.role === 'admin' || user.id === session.conductor_id) && (
                            <div className="flex space-x-2 pt-2">
                              {session.status === 'scheduled' || session.status === 'preparing' ? (
                                <Button
                                  size="sm"
                                  onClick={(e) => {
                                    e.stopPropagation()
                                    handleStartSession(session.id)
                                  }}
                                  disabled={startSessionMutation.isPending}
                                >
                                  <Play className="h-3 w-3 mr-1" />
                                  开始
                                </Button>
                              ) : session.status === 'live' ? (
                                <Button
                                  size="sm"
                                  variant="destructive"
                                  onClick={(e) => {
                                    e.stopPropagation()
                                    handleStopSession(session.id)
                                  }}
                                  disabled={stopSessionMutation.isPending}
                                >
                                  <Square className="h-3 w-3 mr-1" />
                                  停止
                                </Button>
                              ) : null}
                            </div>
                          )}
                        </div>
                      </CardContent>
                    </Card>
                  ))}
                </div>
              )}

              {sessions?.length === 0 && (
                <Card>
                  <CardContent className="text-center py-12">
                    <Music className="h-12 w-12 text-gray-400 mx-auto mb-4" />
                    <h3 className="text-lg font-medium text-gray-900 dark:text-white mb-2">
                      暂无演奏会话
                    </h3>
                    <p className="text-gray-500">
                      创建一个新的会话开始演奏吧！
                    </p>
                  </CardContent>
                </Card>
              )}
            </div>

            {/* Session Details */}
            <div>
              <h2 className="text-xl font-semibold text-gray-900 dark:text-white mb-4">
                会话详情
              </h2>

              {selectedSession ? (
                <Card>
                  <CardHeader>
                    <CardTitle>会话 #{selectedSession.id}</CardTitle>
                    <CardDescription>
                      详细信息和控制面板
                    </CardDescription>
                  </CardHeader>
                  <CardContent>
                    <div className="space-y-4">
                      <div className="grid grid-cols-2 gap-4">
                        <div>
                          <label className="text-sm font-medium text-gray-700 dark:text-gray-300">
                            状态
                          </label>
                          <div className={`mt-1 px-2 py-1 rounded-full text-xs inline-block ${getStatusColor(selectedSession.status)}`}>
                            {getStatusText(selectedSession.status)}
                          </div>
                        </div>
                        <div>
                          <label className="text-sm font-medium text-gray-700 dark:text-gray-300">
                            速度倍率
                          </label>
                          <div className="mt-1 text-sm text-gray-900 dark:text-white">
                            {selectedSession.tempo_multiplier}x
                          </div>
                        </div>
                        <div>
                          <label className="text-sm font-medium text-gray-700 dark:text-gray-300">
                            最大人数
                          </label>
                          <div className="mt-1 text-sm text-gray-900 dark:text-white">
                            {selectedSession.max_participants} 人
                          </div>
                        </div>
                        <div>
                          <label className="text-sm font-medium text-gray-700 dark:text-gray-300">
                            录制状态
                          </label>
                          <div className="mt-1 text-sm text-gray-900 dark:text-white">
                            {selectedSession.is_recording ? '录制中' : '未录制'}
                          </div>
                        </div>
                      </div>

                      <div>
                        <label className="text-sm font-medium text-gray-700 dark:text-gray-300">
                          安排时间
                        </label>
                        <div className="mt-1 text-sm text-gray-900 dark:text-white">
                          {new Date(selectedSession.scheduled_time).toLocaleString('zh-CN')}
                        </div>
                      </div>

                      {selectedSession.actual_start_time && (
                        <div>
                          <label className="text-sm font-medium text-gray-700 dark:text-gray-300">
                            实际开始时间
                          </label>
                          <div className="mt-1 text-sm text-gray-900 dark:text-white">
                            {new Date(selectedSession.actual_start_time).toLocaleString('zh-CN')}
                          </div>
                        </div>
                      )}

                      <div className="pt-4 border-t">
                        <Button className="w-full">
                          <UserPlus className="h-4 w-4 mr-2" />
                          加入会话
                        </Button>
                      </div>
                    </div>
                  </CardContent>
                </Card>
              ) : (
                <Card>
                  <CardContent className="text-center py-12">
                    <Users className="h-12 w-12 text-gray-400 mx-auto mb-4" />
                    <h3 className="text-lg font-medium text-gray-900 dark:text-white mb-2">
                      选择一个会话
                    </h3>
                    <p className="text-gray-500">
                      点击左侧的会话查看详细信息
                    </p>
                  </CardContent>
                </Card>
              )}
            </div>
          </div>
        </div>
      </main>
    </div>
  )
}