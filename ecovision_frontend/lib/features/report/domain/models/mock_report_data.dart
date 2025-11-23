import 'report_model.dart';

/// Mock data cho báo cáo (giả lập Gemini Vision API)
class MockReportData {
  // Mock AI analysis result
  static Map<String, dynamic> mockAIAnalysis = {
    "category": "rác_sinh_hoạt",
    "severity": "cao",
    "description":
        "Đống rác sinh hoạt tích tụ trên vỉa hè, khoảng 15-20 túi, có mùi hôi thối. Cần dọn dẹp khẩn cấp.",
    "location_type": "đường_phố",
    "urgency": "khẩn",
    "suggested_action": "Liên hệ đội vệ sinh thu gom trong 24h",
    "confidence": 0.89,
  };

  // Recent reports (báo cáo gần đây)
  static List<ReportModel> getRecentReports() {
    return [
      ReportModel(
        id: '1',
        type: 'Rác thải',
        location: 'Đường 2/9',
        status: 'Đang xử lý',
        timestamp: DateTime.now().subtract(const Duration(hours: 5)),
        description: 'Rác thải tích tụ nhiều',
      ),
      ReportModel(
        id: '2',
        type: 'Ô nhiễm nước',
        location: 'Sông Hàn',
        status: 'Đã xử lý',
        timestamp: DateTime.now().subtract(const Duration(days: 2)),
        description: 'Nước có màu đen, mùi hôi',
      ),
      ReportModel(
        id: '3',
        type: 'Khói bụi',
        location: 'Nguyễn Văn Linh',
        status: 'Chờ xử lý',
        timestamp: DateTime.now().subtract(const Duration(hours: 12)),
        description: 'Khói bụi từ công trình xây dựng',
      ),
    ];
  }
}
