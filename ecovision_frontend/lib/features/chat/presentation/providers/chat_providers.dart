import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../../domain/models/message_model.dart';

/// Provider cho danh sách tin nhắn
class ChatMessagesNotifier extends StateNotifier<List<MessageModel>> {
  ChatMessagesNotifier() : super([]);

  void addMessage(MessageModel message) {
    state = [message, ...state]; // Prepend (reverse list)
  }

  void clearMessages() {
    state = [];
  }
}

final chatMessagesProvider =
    StateNotifierProvider<ChatMessagesNotifier, List<MessageModel>>((ref) {
  return ChatMessagesNotifier();
});

/// Provider cho trạng thái typing
final isTypingProvider = StateProvider<bool>((ref) => false);
