import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../providers/report_providers.dart';

/// Widget chọn/edit vị trí
class LocationSelector extends ConsumerWidget {
  const LocationSelector({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final location = ref.watch(currentLocationProvider);

    return Container(
      margin: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(12),
      ),
      child: Row(
        children: [
          const Icon(
            Icons.location_on,
            color: Color(0xFF00D9A3),
            size: 24,
          ),
          const SizedBox(width: 12),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  'Vị trí hiện tại',
                  style: TextStyle(
                    fontSize: 12,
                    color: Colors.grey[600],
                  ),
                ),
                const SizedBox(height: 2),
                Text(
                  location,
                  style: const TextStyle(
                    fontSize: 15,
                    fontWeight: FontWeight.w500,
                  ),
                ),
              ],
            ),
          ),
          TextButton(
            onPressed: () {
              _showLocationPicker(context, ref);
            },
            child: const Text(
              'Đổi',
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

  void _showLocationPicker(BuildContext context, WidgetRef ref) {
    // Mock: Show dialog để chọn location
    showDialog(
      context: context,
      builder: (context) => AlertDialog(
        title: const Text('Chọn vị trí'),
        content: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            _LocationOption(
              location: 'Sơn Trà, Đà Nẵng',
              onTap: () {
                ref.read(currentLocationProvider.notifier).state =
                    'Sơn Trà, Đà Nẵng';
                Navigator.pop(context);
              },
            ),
            _LocationOption(
              location: 'Hải Châu, Đà Nẵng',
              onTap: () {
                ref.read(currentLocationProvider.notifier).state =
                    'Hải Châu, Đà Nẵng';
                Navigator.pop(context);
              },
            ),
            _LocationOption(
              location: 'Thanh Khê, Đà Nẵng',
              onTap: () {
                ref.read(currentLocationProvider.notifier).state =
                    'Thanh Khê, Đà Nẵng';
                Navigator.pop(context);
              },
            ),
          ],
        ),
      ),
    );
  }
}

class _LocationOption extends StatelessWidget {
  final String location;
  final VoidCallback onTap;

  const _LocationOption({
    required this.location,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    return ListTile(
      leading: const Icon(Icons.location_on, color: Color(0xFF00D9A3)),
      title: Text(location),
      onTap: onTap,
    );
  }
}
