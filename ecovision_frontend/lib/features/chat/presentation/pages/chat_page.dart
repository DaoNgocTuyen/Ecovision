import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../../domain/models/message_model.dart';
import '../../domain/models/suggested_questions.dart';
import '../../domain/models/mock_chat_responses.dart';
import '../providers/chat_providers.dart';
import '../widgets/suggested_question_card.dart';
import '../widgets/message_bubble.dart';
import '../widgets/typing_indicator.dart';
import '../widgets/chat_input_field.dart';

/// Trang Trợ lý AI Chat
class ChatPage extends ConsumerStatefulWidget {
  const ChatPage({super.key});

  @override
  ConsumerState<ChatPage> createState() => _ChatPageState();
}

class _ChatPageState extends ConsumerState<ChatPage> {
  final TextEditingController _messageController = TextEditingController();
  final ScrollController _scrollController = ScrollController();

  @override
  void dispose() {
    _messageController.dispose();
    _scrollController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final messages = ref.watch(chatMessagesProvider);
    final isTyping = ref.watch(isTypingProvider);

    return Scaffold(
      backgroundColor: const Color(0xFFF5F5F5),
      body: Column(
        children: [
          // Header
          _buildHeader(),

          // Messages list
          Expanded(
            child: messages.isEmpty
                ? _buildEmptyState()
                : ListView.builder(
                    controller: _scrollController,
                    reverse: true,
                    padding: const EdgeInsets.all(16),
                    itemCount: messages.length + (isTyping ? 1 : 0),
                    itemBuilder: (context, index) {
                      if (isTyping && index == 0) {
                        return const TypingIndicator();
                      }

                      final messageIndex = isTyping ? index - 1 : index;
                      final message = messages[messageIndex];

                      return MessageBubble(
                        message: message,
                        onActionPressed: _handleAction,
                      );
                    },
                  ),
          ),

          // Input field
          ChatInputField(
            controller: _messageController,
            onSend: () => _handleSendMessage(_messageController.text),
            onSubmitted: _handleSendMessage,
          ),
        ],
      ),
    );
  }

  Widget _buildHeader() {
    return Container(
      width: double.infinity,
      padding: const EdgeInsets.only(top: 48, left: 20, right: 20, bottom: 20),
      decoration: const BoxDecoration(
        gradient: LinearGradient(
          colors: [Color(0xFF00D9A3), Color(0xFF00B8D4)],
          begin: Alignment.topLeft,
          end: Alignment.bottomRight,
        ),
        borderRadius: BorderRadius.only(
          bottomLeft: Radius.circular(24),
          bottomRight: Radius.circular(24),
        ),
      ),
      child: Row(
        children: [
          // Robot icon
          Container(
            padding: const EdgeInsets.all(10),
            decoration: BoxDecoration(
              color: Colors.white.withOpacity(0.2),
              borderRadius: BorderRadius.circular(12),
            ),
            child: const Icon(
              Icons.smart_toy,
              color: Colors.white,
              size: 24,
            ),
          ),
          const SizedBox(width: 12),

          const Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                'Trợ lý AI',
                style: TextStyle(
                  fontSize: 20,
                  fontWeight: FontWeight.bold,
                  color: Colors.white,
                ),
              ),
              SizedBox(height: 2),
              Text(
                'Luôn sẵn sàng hỗ trợ bạn',
                style: TextStyle(
                  fontSize: 13,
                  color: Colors.white70,
                ),
              ),
            ],
          ),
        ],
      ),
    );
  }

  Widget _buildEmptyState() {
    return SingleChildScrollView(
      padding: const EdgeInsets.all(16),
      child: Column(
        children: [
          const SizedBox(height: 40),

          // Bot icon
          Container(
            padding: const EdgeInsets.all(24),
            decoration: BoxDecoration(
              color: const Color(0xFF00D9A3).withOpacity(0.1),
              shape: BoxShape.circle,
            ),
            child: const Icon(
              Icons.smart_toy,
              size: 64,
              color: Color(0xFF00D9A3),
            ),
          ),

          const SizedBox(height: 20),

          const Text(
            'Xin chào! 👋',
            style: TextStyle(
              fontSize: 24,
              fontWeight: FontWeight.bold,
            ),
          ),

          const SizedBox(height: 8),

          Text(
            'Tôi là trợ lý AI của bạn.\nHãy hỏi tôi bất cứ điều gì!',
            textAlign: TextAlign.center,
            style: TextStyle(
              fontSize: 14,
              color: Colors.grey[600],
              height: 1.5,
            ),
          ),

          const SizedBox(height: 32),

          // Suggested questions
          Text(
            'Câu hỏi gợi ý:',
            style: TextStyle(
              fontSize: 15,
              fontWeight: FontWeight.w600,
              color: Colors.grey[700],
            ),
          ),

          const SizedBox(height: 12),

          ...SuggestedQuestions.questions.map(
            (question) => SuggestedQuestionCard(
              question: question,
              onTap: () => _handleSendMessage(question.text),
            ),
          ),
        ],
      ),
    );
  }

  Future<void> _handleSendMessage(String text) async {
    if (text.trim().isEmpty) return;

    // 1. Add user message
    final userMessage = MessageModel(
      id: DateTime.now().toString(),
      text: text,
      isUser: true,
      timestamp: DateTime.now(),
    );
    ref.read(chatMessagesProvider.notifier).addMessage(userMessage);

    // 2. Clear input
    _messageController.clear();

    // 3. Show typing indicator
    ref.read(isTypingProvider.notifier).state = true;

    // 4. Mock delay (giả lập API call)
    await Future.delayed(const Duration(milliseconds: 1500));

    // 5. Get mock response
    final responseData = MockChatResponses.getResponse(text);
    final responseText = responseData['text'] as String;
    final actions = MockChatResponses.parseActions(responseData['actions']);

    // 6. Add bot message
    final botMessage = MessageModel(
      id: DateTime.now().toString(),
      text: responseText,
      isUser: false,
      timestamp: DateTime.now(),
      actions: actions,
    );
    ref.read(chatMessagesProvider.notifier).addMessage(botMessage);

    // 7. Hide typing indicator
    ref.read(isTypingProvider.notifier).state = false;

    // 8. Auto scroll to bottom
    _scrollToBottom();
  }

  void _handleAction(MessageAction action) {
    switch (action.actionType) {
      case 'navigate_to_map':
        // Navigate to Map screen
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(
            content: Text('Đang chuyển đến bản đồ...'),
            duration: Duration(seconds: 1),
          ),
        );
        // TODO: Navigate to map page
        break;
      case 'open_report':
        // Navigate to Report screen
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(
            content: Text('Đang mở trang báo cáo...'),
            duration: Duration(seconds: 1),
          ),
        );
        // TODO: Navigate to report page
        break;
    }
  }

  void _scrollToBottom() {
    if (_scrollController.hasClients) {
      _scrollController.animateTo(
        0,
        duration: const Duration(milliseconds: 300),
        curve: Curves.easeOut,
      );
    }
  }
}
