import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import Link from 'next/link';

export default function HomePage() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-purple-50">
      <div className="container mx-auto px-4 py-8">
        <div className="text-center mb-12">
          <h1 className="text-4xl font-bold text-gray-900 mb-4">
            喵嘤爱乐乐团
          </h1>
          <p className="text-xl text-gray-600">
            专业的音乐同步平台，为音乐爱好者提供实时协作演奏体验
          </p>
        </div>

        <div className="grid md:grid-cols-3 gap-6 mb-12">
          <Card>
            <CardHeader>
              <CardTitle>乐谱管理</CardTitle>
              <CardDescription>
                上传、管理和分享MIDI乐谱，支持多种乐器和难度等级
              </CardDescription>
            </CardHeader>
            <CardContent>
              <Link href="/sheet-music">
                <Button className="w-full">浏览乐谱</Button>
              </Link>
            </CardContent>
          </Card>

          <Card>
            <CardHeader>
              <CardTitle>实时演奏</CardTitle>
              <CardDescription>
                20ms精度的音乐同步，支持多人实时协作演奏
              </CardDescription>
            </CardHeader>
            <CardContent>
              <Link href="/performance">
                <Button className="w-full">开始演奏</Button>
              </Link>
            </CardContent>
          </Card>

          <Card>
            <CardHeader>
              <CardTitle>个人中心</CardTitle>
              <CardDescription>
                管理个人资料，查看演奏历史，与其他音乐爱好者交流
              </CardDescription>
            </CardHeader>
            <CardContent>
              <Link href="/profile">
                <Button className="w-full">个人中心</Button>
              </Link>
            </CardContent>
          </Card>
        </div>

        <div className="text-center">
          <div className="bg-white rounded-lg shadow-lg p-6 max-w-2xl mx-auto">
            <h2 className="text-2xl font-semibold mb-4">为什么选择喵嘤爱乐乐团？</h2>
            <div className="grid md:grid-cols-2 gap-4 text-left">
              <div>
                <h3 className="font-semibold text-blue-600">高精度同步</h3>
                <p className="text-gray-600">20ms级别的音乐同步精度，确保演奏的完美协调</p>
              </div>
              <div>
                <h3 className="font-semibold text-purple-600">多平台支持</h3>
                <p className="text-gray-600">支持Web端和Minecraft模组，随时随地享受音乐</p>
              </div>
              <div>
                <h3 className="font-semibold text-green-600">丰富乐谱库</h3>
                <p className="text-gray-600">海量MIDI乐谱资源，涵盖各种乐器和音乐风格</p>
              </div>
              <div>
                <h3 className="font-semibold text-red-600">社区互动</h3>
                <p className="text-gray-600">活跃的音乐社区，与志同道合的朋友一起演奏</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
