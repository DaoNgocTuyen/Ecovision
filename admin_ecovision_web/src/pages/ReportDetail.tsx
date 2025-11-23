import { useParams, useNavigate } from 'react-router-dom'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { api } from '../lib/api'
import { MapPin, AlertCircle, Clock, CheckCircle, XCircle, ArrowLeft } from 'lucide-react'
import { MapContainer, TileLayer, Marker, Popup } from 'react-leaflet'
import 'leaflet/dist/leaflet.css'
import L from 'leaflet'

// Fix default marker icon
delete (L.Icon.Default.prototype as any)._getIconUrl
L.Icon.Default.mergeOptions({
  iconRetinaUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-icon-2x.png',
  iconUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-icon.png',
  shadowUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-shadow.png',
})

export default function ReportDetail() {
  const { id } = useParams()
  const navigate = useNavigate()
  const queryClient = useQueryClient()

  const { data, isLoading } = useQuery({
    queryKey: ['report', id],
    queryFn: () => api.getReportDetail(id!),
  })

  const updateStatusMutation = useMutation({
    mutationFn: ({ status, message }: { status: string; message?: string }) =>
      api.updateReportStatus(id!, status, message),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['report', id] })
      queryClient.invalidateQueries({ queryKey: ['reports'] })
    },
  })

  if (isLoading) {
    return <div className="text-center py-12">Loading...</div>
  }

  const report = data?.data

  if (!report) {
    return <div className="text-center py-12">Report not found</div>
  }

  const getSeverityColor = (severity: string) => {
    switch (severity) {
      case 'critical':
        return 'bg-red-100 text-red-800 border-red-300'
      case 'high':
        return 'bg-orange-100 text-orange-800 border-orange-300'
      case 'medium':
        return 'bg-yellow-100 text-yellow-800 border-yellow-300'
      case 'low':
        return 'bg-green-100 text-green-800 border-green-300'
      default:
        return 'bg-gray-100 text-gray-800 border-gray-300'
    }
  }

  return (
    <div className="space-y-6">
      <button
        onClick={() => navigate('/reports')}
        className="flex items-center gap-2 text-gray-600 hover:text-gray-900"
      >
        <ArrowLeft className="w-4 h-4" />
        <span>Back to Reports</span>
      </button>

      <div className="bg-white rounded-lg shadow p-6">
        <div className="flex items-start justify-between mb-6">
          <div>
            <h1 className="text-3xl font-bold text-gray-900 capitalize mb-2">
              {report.type.replace('_', ' ')}
            </h1>
            <p className="text-gray-600">{report.tracking_code}</p>
          </div>
          <span
            className={`px-4 py-2 text-sm font-medium rounded-lg border ${getSeverityColor(
              report.severity
            )}`}
          >
            {report.severity}
          </span>
        </div>

        {/* Description */}
        <div className="mb-6">
          <h2 className="text-lg font-semibold mb-2">Mô Tả</h2>
          <p className="text-gray-700">{report.description || 'Không có mô tả'}</p>
        </div>

        {/* Location */}
        <div className="mb-6">
          <h2 className="text-lg font-semibold mb-2">Vị Trí</h2>
          <div className="flex items-center gap-2 text-gray-700 mb-3">
            <MapPin className="w-5 h-5" />
            <span>{report.address || 'N/A'}</span>
          </div>
          <div className="h-64 rounded-lg overflow-hidden border border-gray-200">
            <MapContainer
              center={[report.latitude, report.longitude]}
              zoom={13}
              style={{ height: '100%', width: '100%' }}
            >
              <TileLayer
                url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
                attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
              />
              <Marker position={[report.latitude, report.longitude]}>
                <Popup>{report.address || 'Report Location'}</Popup>
              </Marker>
            </MapContainer>
          </div>
        </div>

        {/* Images with YOLOv8 Detections */}
        {report.images && report.images.length > 0 && (
          <div className="mb-6">
            <h2 className="text-lg font-semibold mb-4">
              Hình Ảnh ({report.images.length})
            </h2>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {report.images.map((img: any) => (
                <div key={img.id} className="border border-gray-200 rounded-lg overflow-hidden">
                  <img
                    src={img.image_url}
                    alt="Report"
                    className="w-full h-64 object-cover"
                  />
                  {img.yolo_detections && img.yolo_detections.length > 0 && (
                    <div className="p-4 bg-gray-50">
                      <h3 className="font-semibold mb-2">YOLOv8 Detections:</h3>
                      <div className="space-y-2">
                        {img.yolo_detections.map((det: any, idx: number) => (
                          <div
                            key={idx}
                            className="flex items-center justify-between text-sm bg-white p-2 rounded"
                          >
                            <span className="font-medium capitalize">
                              {det.class_name || 'Unknown'}
                            </span>
                            <span className="text-gray-600">
                              {(det.confidence * 100).toFixed(1)}%
                            </span>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
              ))}
            </div>
          </div>
        )}

        {/* YOLOv8 Analysis Summary */}
        {report.yolo_analysis && (
          <div className="mb-6 bg-blue-50 border border-blue-200 rounded-lg p-4">
            <h2 className="text-lg font-semibold mb-3">Phân Tích YOLOv8</h2>
            <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
              <div>
                <p className="text-sm text-gray-600">Tổng Detections</p>
                <p className="text-2xl font-bold">{report.yolo_analysis.total_detections}</p>
              </div>
              {report.yolo_analysis.detected_classes && (
                <div>
                  <p className="text-sm text-gray-600">Loại Phát Hiện</p>
                  <p className="text-2xl font-bold">
                    {report.yolo_analysis.detected_classes.length}
                  </p>
                </div>
              )}
            </div>
            {report.yolo_analysis.detection_summary && (
              <div className="mt-4">
                <h3 className="font-semibold mb-2">Chi Tiết:</h3>
                <div className="space-y-2">
                  {Object.entries(report.yolo_analysis.detection_summary).map(
                    ([class_name, stats]: [string, any]) => (
                      <div
                        key={class_name}
                        className="bg-white p-3 rounded flex items-center justify-between"
                      >
                        <span className="font-medium capitalize">{class_name}</span>
                        <div className="flex gap-4 text-sm text-gray-600">
                          <span>Số lượng: {stats.count}</span>
                          <span>
                            Độ tin cậy: {(stats.avg_confidence * 100).toFixed(1)}%
                          </span>
                        </div>
                      </div>
                    )
                  )}
                </div>
              </div>
            )}
          </div>
        )}

        {/* Status Actions */}
        <div className="border-t border-gray-200 pt-6">
          <h2 className="text-lg font-semibold mb-4">Cập Nhật Status</h2>
          <div className="flex gap-3">
            <button
              onClick={() => updateStatusMutation.mutate({ status: 'reviewing' })}
              disabled={report.status === 'reviewing'}
              className="px-4 py-2 bg-blue-500 text-white rounded-lg disabled:opacity-50"
            >
              Mark as Reviewing
            </button>
            <button
              onClick={() => updateStatusMutation.mutate({ status: 'resolved' })}
              disabled={report.status === 'resolved'}
              className="px-4 py-2 bg-green-500 text-white rounded-lg disabled:opacity-50"
            >
              Mark as Resolved
            </button>
            <button
              onClick={() => updateStatusMutation.mutate({ status: 'rejected' })}
              disabled={report.status === 'rejected'}
              className="px-4 py-2 bg-red-500 text-white rounded-lg disabled:opacity-50"
            >
              Reject
            </button>
          </div>
        </div>
      </div>
    </div>
  )
}

