import { useQuery } from '@tanstack/react-query'
import { api } from '../lib/api'
import { BarChart3, FileText, CheckCircle, Clock } from 'lucide-react'

export default function Dashboard() {
  const { data, isLoading } = useQuery({
    queryKey: ['dashboard-stats'],
    queryFn: () => api.getDashboardStats(),
  })

  if (isLoading) {
    return <div className="text-center py-12">Loading...</div>
  }

  const stats = data?.data

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>
        <p className="text-gray-600 mt-1">Tổng quan hệ thống EcoVision</p>
      </div>

      {/* Stats Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {/* AQI Average */}
        <div className="bg-white rounded-lg shadow p-6">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-sm text-gray-600">AQI Trung Bình</p>
              <p className="text-3xl font-bold text-gray-900 mt-2">
                {stats?.aqi?.average?.toFixed(1) || '0'}
              </p>
            </div>
            <BarChart3 className="w-12 h-12 text-primary-500" />
          </div>
        </div>

        {/* Total Reports */}
        <div className="bg-white rounded-lg shadow p-6">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-sm text-gray-600">Tổng Reports</p>
              <p className="text-3xl font-bold text-gray-900 mt-2">
                {stats?.reports?.total || 0}
              </p>
            </div>
            <FileText className="w-12 h-12 text-blue-500" />
          </div>
        </div>

        {/* Pending Reports */}
        <div className="bg-white rounded-lg shadow p-6">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-sm text-gray-600">Đang Chờ</p>
              <p className="text-3xl font-bold text-gray-900 mt-2">
                {stats?.reports?.pending || 0}
              </p>
            </div>
            <Clock className="w-12 h-12 text-yellow-500" />
          </div>
        </div>

        {/* Resolved Reports */}
        <div className="bg-white rounded-lg shadow p-6">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-sm text-gray-600">Đã Xử Lý</p>
              <p className="text-3xl font-bold text-gray-900 mt-2">
                {stats?.reports?.resolved || 0}
              </p>
            </div>
            <CheckCircle className="w-12 h-12 text-green-500" />
          </div>
        </div>
      </div>

      {/* Reports by Type */}
      <div className="bg-white rounded-lg shadow p-6">
        <h2 className="text-xl font-semibold mb-4">Reports theo Loại Ô Nhiễm</h2>
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
          {stats?.reports?.by_type &&
            Object.entries(stats.reports.by_type).map(([type, count]) => (
              <div key={type} className="text-center p-4 bg-gray-50 rounded-lg">
                <p className="text-2xl font-bold text-gray-900">{count as number}</p>
                <p className="text-sm text-gray-600 mt-1 capitalize">
                  {type.replace('_', ' ')}
                </p>
              </div>
            ))}
        </div>
      </div>

      {/* Reports by Severity */}
      <div className="bg-white rounded-lg shadow p-6">
        <h2 className="text-xl font-semibold mb-4">Reports theo Độ Nghiêm Trọng</h2>
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
          {stats?.reports?.by_severity &&
            Object.entries(stats.reports.by_severity).map(([severity, count]) => (
              <div key={severity} className="text-center p-4 bg-gray-50 rounded-lg">
                <p className="text-2xl font-bold text-gray-900">{count as number}</p>
                <p className="text-sm text-gray-600 mt-1 capitalize">{severity}</p>
              </div>
            ))}
        </div>
      </div>
    </div>
  )
}

