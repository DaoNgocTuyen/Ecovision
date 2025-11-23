import 'dart:io';
import 'package:flutter_riverpod/flutter_riverpod.dart';

/// Provider cho loại ô nhiễm đã chọn
final selectedPollutionProvider = StateProvider<String?>((ref) => null);

/// Provider cho ảnh đã chọn
final selectedImageProvider = StateProvider<File?>((ref) => null);

/// Provider cho vị trí hiện tại
final currentLocationProvider =
    StateProvider<String>((ref) => 'Sơn Trà, Đà Nẵng');

/// Provider cho mô tả
final descriptionProvider = StateProvider<String>((ref) => '');

/// Provider cho trạng thái loading (khi AI đang phân tích)
final isAnalyzingProvider = StateProvider<bool>((ref) => false);
