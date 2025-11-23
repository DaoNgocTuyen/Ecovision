import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../providers/report_providers.dart';

/// Nút gửi báo cáo
class SubmitButton extends ConsumerWidget {
  const SubmitButton({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final selectedType = ref.watch(selectedPollutionProvider);
    final description = ref.watch(descriptionProvider);

    // Validate: Phải chọn ít nhất 1 loại ô nhiễm
    final isValid = selectedType != null;

    return Container(
      width: double.infinity,
      margin: const EdgeInsets.all(16),
      child: ElevatedButton.icon(
        icon: const Icon(Icons.send, color: Colors.white),
        label: const Text(
          'Gửi báo cáo',
          style: TextStyle(
            fontSize: 16,
            fontWeight: FontWeight.w600,
            color: Colors.white,
          ),
        ),
        style: ElevatedButton.styleFrom(
          backgroundColor:
              isValid ? const Color(0xFF00D9A3) : Colors.grey.shade400,
          padding: const EdgeInsets.symmetric(vertical: 16),
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(12),
          ),
          elevation: isValid ? 2 : 0,
        ),
        onPressed: isValid ? () => _submitReport(context, ref) : null,
      ),
    );
  }

  void _submitReport(BuildContext context, WidgetRef ref) {
    final selectedType = ref.read(selectedPollutionProvider);
    final description = ref.read(descriptionProvider);
    final location = ref.read(currentLocationProvider);
    final image = ref.read(selectedImageProvider);

    // Mock: Show success dialog
    showDialog(
      context: context,
      builder: (context) => AlertDialog(
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(16),
        ),
        title: const Row(
          children: [
            Icon(Icons.check_circle, color: Color(0xFF00D9A3), size: 28),
            SizedBox(width: 12),
            Text('Thành công'),
          ],
        ),
        content: const Text(
          'Báo cáo của bạn đã được gửi đi!\nChúng tôi sẽ xử lý trong thời gian sớm nhất.',
        ),
        actions: [
          TextButton(
            onPressed: () {
              Navigator.pop(context);
              // Reset form
              _resetForm(ref);
            },
            child: const Text(
              'OK',
              style: TextStyle(
                color: Color(0xFF00D9A3),
                fontWeight: FontWeight.w600,
              ),
            ),
          ),
        ],
      ),
    );
  }

  void _resetForm(WidgetRef ref) {
    ref.read(selectedPollutionProvider.notifier).state = null;
    ref.read(descriptionProvider.notifier).state = '';
    ref.read(selectedImageProvider.notifier).state = null;
  }
}
