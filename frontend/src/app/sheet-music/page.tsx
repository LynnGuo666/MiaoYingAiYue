'use client'

import { useState } from 'react'
import { Header } from '@/components/layout/header'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { useQuery, useMutation } from '@tanstack/react-query'
import { sheetMusicApi } from '@/lib/api'
import { authManager } from '@/lib/auth'
import {
  Music,
  Upload,
  Download,
  Play,
  Clock,
  User,
  Search,
  Filter
} from 'lucide-react'
import type { SheetMusic } from '@/types'

export default function SheetMusicPage() {
  const [searchTerm, setSearchTerm] = useState('')
  const [showUploadModal, setShowUploadModal] = useState(false)

  const { data: sheetMusic, isLoading } = useQuery({
    queryKey: ['sheetMusic', { search: searchTerm }],
    queryFn: () => sheetMusicApi.getAll({ is_public: true }),
  })

  const user = authManager.getCurrentUser()

  const filteredSheetMusic = sheetMusic?.filter(item =>
    item.title.toLowerCase().includes(searchTerm.toLowerCase()) ||
    item.composer?.toLowerCase().includes(searchTerm.toLowerCase())
  )

  return (
    <div className="min-h-screen bg-gray-50 dark:bg-gray-900">
      <Header />

      <main className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
        <div className="px-4 py-6 sm:px-0">
          {/* Header */}
          <div className="flex justify-between items-center mb-8">
            <div>
              <h1 className="text-3xl font-bold text-gray-900 dark:text-white">
                🎼 乐谱库
              </h1>
              <p className="text-gray-600 dark:text-gray-400 mt-2">
                浏览和管理您的音乐乐谱
              </p>
            </div>
            {user && (user.role === 'admin' || user.role === 'conductor') && (
              <Button onClick={() => setShowUploadModal(true)}>
                <Upload className="h-4 w-4 mr-2" />
                上传乐谱
              </Button>
            )}
          </div>

          {/* Search and Filter */}
          <div className="flex flex-col sm:flex-row gap-4 mb-6">
            <div className="relative flex-1">
              <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 h-4 w-4" />
              <Input
                type="text"
                placeholder="搜索乐谱名称或作曲家..."
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
                className="pl-10"
              />
            </div>
            <Button variant="outline">
              <Filter className="h-4 w-4 mr-2" />
              筛选
            </Button>
          </div>

          {/* Sheet Music Grid */}
          {isLoading ? (
            <div className="flex justify-center items-center h-64">
              <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-gray-900"></div>
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {filteredSheetMusic?.map((item: SheetMusic) => (
                <Card key={item.id} className="hover:shadow-lg transition-shadow">
                  <CardHeader>
                    <div className="flex items-start justify-between">
                      <div className="flex-1">
                        <CardTitle className="text-lg">{item.title}</CardTitle>
                        <CardDescription className="mt-1">
                          {item.composer && `作曲：${item.composer}`}
                        </CardDescription>
                      </div>
                      <div className="flex items-center space-x-1">
                        <Music className="h-4 w-4 text-gray-400" />
                        <span className="text-xs bg-gray-100 dark:bg-gray-800 px-2 py-1 rounded-full">
                          {item.difficulty}/5
                        </span>
                      </div>
                    </div>
                  </CardHeader>
                  <CardContent>
                    <div className="space-y-3">
                      {item.description && (
                        <p className="text-sm text-gray-600 dark:text-gray-400 line-clamp-2">
                          {item.description}
                        </p>
                      )}

                      <div className="flex items-center justify-between text-sm text-gray-500">
                        <div className="flex items-center space-x-1">
                          <Clock className="h-3 w-3" />
                          <span>{item.duration ? `${Math.round(item.duration)}秒` : '未知'}</span>
                        </div>
                        {item.tempo && (
                          <div className="flex items-center space-x-1">
                            <Play className="h-3 w-3" />
                            <span>{item.tempo} BPM</span>
                          </div>
                        )}
                      </div>

                      <div className="flex items-center justify-between text-sm text-gray-500">
                        <div className="flex items-center space-x-1">
                          <User className="h-3 w-3" />
                          <span>上传者ID: {item.created_by}</span>
                        </div>
                        <div className="flex items-center space-x-1">
                          <span className={`px-2 py-1 rounded-full text-xs ${
                            item.is_public
                              ? 'bg-green-100 text-green-800 dark:bg-green-900 dark:text-green-200'
                              : 'bg-gray-100 text-gray-800 dark:bg-gray-800 dark:text-gray-200'
                          }`}>
                            {item.is_public ? '公开' : '私有'}
                          </span>
                        </div>
                      </div>

                      <div className="flex space-x-2 pt-2">
                        {item.midi_file_url && (
                          <Button size="sm" variant="outline">
                            <Download className="h-3 w-3 mr-1" />
                            MIDI
                          </Button>
                        )}
                        {item.pdf_file_url && (
                          <Button size="sm" variant="outline">
                            <Download className="h-3 w-3 mr-1" />
                            PDF
                          </Button>
                        )}
                        <Button size="sm">
                          <Play className="h-3 w-3 mr-1" />
                          演奏
                        </Button>
                      </div>
                    </div>
                  </CardContent>
                </Card>
              ))}
            </div>
          )}

          {filteredSheetMusic?.length === 0 && !isLoading && (
            <div className="text-center py-12">
              <Music className="h-12 w-12 text-gray-400 mx-auto mb-4" />
              <h3 className="text-lg font-medium text-gray-900 dark:text-white mb-2">
                没有找到乐谱
              </h3>
              <p className="text-gray-500">
                {searchTerm ? '尝试调整搜索条件' : '开始上传您的第一个乐谱吧！'}
              </p>
            </div>
          )}
        </div>
      </main>

      {/* Upload Modal (Placeholder) */}
      {showUploadModal && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
          <Card className="w-full max-w-md">
            <CardHeader>
              <CardTitle>上传乐谱</CardTitle>
              <CardDescription>
                支持MIDI和PDF格式
              </CardDescription>
            </CardHeader>
            <CardContent>
              <div className="space-y-4">
                <div className="border-2 border-dashed border-gray-300 rounded-lg p-6 text-center">
                  <Upload className="h-8 w-8 text-gray-400 mx-auto mb-2" />
                  <p className="text-sm text-gray-600">
                    拖拽文件到此处或点击选择
                  </p>
                </div>
                <div className="flex space-x-2">
                  <Button variant="outline" className="flex-1">
                    取消
                  </Button>
                  <Button className="flex-1">
                    上传
                  </Button>
                </div>
              </div>
            </CardContent>
          </Card>
        </div>
      )}
    </div>
  )
}