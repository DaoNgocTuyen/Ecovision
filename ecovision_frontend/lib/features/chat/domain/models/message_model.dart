import 'package:flutter/material.dart';

/// Model cho tin nhắn chat
class MessageModel {
  final String id;
  final String text;
  final bool isUser; // true = user, false = bot
  final DateTime timestamp;
  final List<MessageAction>? actions;

  MessageModel({
    required this.id,
    required this.text,
    required this.isUser,
    required this.timestamp,
    this.actions,
  });

  bool get hasActions => actions != null && actions!.isNotEmpty;
}

/// Model cho action buttons trong bot messages
class MessageAction {
  final String label;
  final IconData icon;
  final String actionType;
  final Map<String, dynamic>? data;

  MessageAction({
    required this.label,
    required this.icon,
    required this.actionType,
    this.data,
  });
}
