import 'package:flutter/material.dart';
import 'message_model.dart';

/// Mock responses cho AI chatbot
class MockChatResponses {
  // Mock responses map
  static final Map<String, dynamic> responses = {
    'hôm nay': {
      'text': '''AQI hiện tại 45 (tốt), phù hợp để chạy bộ buổi sáng! 🏃

Gợi ý:
• Thời gian: 6:00 - 8:00 AM
• Địa điểm: Công viên 29/3 (AQI 38)
• Nên đeo khẩu trang nhẹ nếu chạy gần đường lớn''',
      'actions': [
        {
          'label': 'Xem chi tiết',
          'icon': Icons.info_outline,
          'type': 'navigate_to_map'
        }
      ],
    },
    'thời điểm': {
      'text': '''Dự báo AQI hôm nay:

🌅 6-9 AM: AQI 35-45 (Tốt)
🌞 12-3 PM: AQI 60-75 (Trung bình)
🌆 6-8 PM: AQI 40-50 (Tốt)

Thời điểm tốt nhất: Sáng sớm 6-8 AM hoặc tối 6-7 PM''',
      'actions': null,
    },
    'tập thể dục': {
      'text': '''Với AQI 45 hiện tại, tôi gợi ý:

🏃 Chạy bộ tại Công viên Biển Đông (2.1 km)
• AQI: 38 (tốt nhất)
• Thời gian: 30-40 phút
• Tránh đường Nguyễn Văn Linh (AQI 68)

Bạn muốn tôi chỉ đường không?''',
      'actions': [
        {
          'label': 'Chỉ đường',
          'icon': Icons.directions,
          'type': 'navigate_to_map'
        }
      ],
    },
    'công viên': {
      'text': '''Công viên sạch nhất gần bạn:

🌳 Công viên 29/3 (1.8 km)
   AQI: 38 - Tốt nhất
   
🌳 Công viên Biển Đông (2.3 km)
   AQI: 42 - Tốt

Bạn muốn chỉ đường đến đâu?''',
      'actions': [
        {
          'label': 'Chỉ đường',
          'icon': Icons.directions,
          'type': 'navigate_to_map'
        }
      ],
    },
    'báo cáo': {
      'text': '''Bạn muốn báo cáo ô nhiễm?

Tôi có thể giúp bạn:
• Báo cáo rác thải
• Báo cáo ô nhiễm nước
• Báo cáo khói bụi

Hãy click nút bên dưới để bắt đầu!''',
      'actions': [
        {
          'label': 'Báo cáo ngay',
          'icon': Icons.report,
          'type': 'open_report'
        }
      ],
    },
    'default': {
      'text': '''Tôi có thể giúp gì cho bạn?

Tôi có thể:
✓ Tư vấn chất lượng không khí
✓ Gợi ý địa điểm sạch
✓ Chỉ đường tránh ô nhiễm
✓ Dự báo AQI

Hãy thử hỏi tôi về AQI, thời tiết hoặc địa điểm!''',
      'actions': null,
    },
  };

  /// Lấy response dựa trên câu hỏi
  static Map<String, dynamic> getResponse(String question) {
    final lowerQuestion = question.toLowerCase();

    for (var key in responses.keys) {
      if (lowerQuestion.contains(key)) {
        return responses[key]!;
      }
    }

    return responses['default']!;
  }

  /// Parse actions từ response data
  static List<MessageAction>? parseActions(dynamic actionsData) {
    if (actionsData == null) return null;

    return (actionsData as List).map((action) {
      return MessageAction(
        label: action['label'],
        icon: action['icon'],
        actionType: action['type'],
      );
    }).toList();
  }
}
