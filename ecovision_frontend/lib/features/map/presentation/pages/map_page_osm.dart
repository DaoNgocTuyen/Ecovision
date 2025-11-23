import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_map/flutter_map.dart';
import 'package:latlong2/latlong.dart';
import '../../domain/models/route_model.dart';
import '../providers/routes_provider.dart';
import '../providers/selected_route_provider.dart';
import '../widgets/search_bar_floating.dart';
import '../widgets/strategy_chips.dart';
import '../widgets/aqi_legend.dart';
import '../widgets/draggable_bottom_sheet.dart';

/// OpenStreetMap Page (FREE, No API Key needed!)
class MapPageOSM extends ConsumerStatefulWidget {
  const MapPageOSM({super.key});

  @override
  ConsumerState<MapPageOSM> createState() => _MapPageOSMState();
}

class _MapPageOSMState extends ConsumerState<MapPageOSM> {
  final MapController _mapController = MapController();

  @override
  Widget build(BuildContext context) {
    final routes = ref.watch(routesProvider);
    final selectedRoute = ref.watch(selectedRouteProvider);

    return Scaffold(
      body: Stack(
        children: [
          // Layer 1: OpenStreetMap
          FlutterMap(
            mapController: _mapController,
            options: MapOptions(
              initialCenter: const LatLng(16.0544, 108.2022), // Đà Nẵng
              initialZoom: 13.0,
              minZoom: 5.0,
              maxZoom: 18.0,
              interactionOptions: const InteractionOptions(
                flags: InteractiveFlag.all,
              ),
            ),
            children: [
              // Tile layer (OpenStreetMap)
              TileLayer(
                urlTemplate: 'https://tile.openstreetmap.org/{z}/{x}/{y}.png',
                userAgentPackageName: 'com.example.ecovision_mobile',
                maxZoom: 19,
                minZoom: 1,
                tileProvider: NetworkTileProvider(),
                errorTileCallback: (tile, error, stackTrace) {
                  print('❌ Tile error at ${tile.coordinates}: $error');
                },
              ),

              // Polylines (Routes)
              PolylineLayer(
                polylines: _buildPolylines(routes, selectedRoute),
              ),

              // Markers
              MarkerLayer(
                markers: _buildMarkers(routes),
              ),
            ],
          ),

          // Layer 2: Floating Search Bar
          const Positioned(
            top: 60,
            left: 16,
            right: 16,
            child: SearchBarFloating(),
          ),

          // Layer 3: Strategy Chips
          const Positioned(
            top: 120,
            left: 16,
            child: StrategyChips(),
          ),

          // Layer 4: AQI Legend
          const Positioned(
            bottom: 200,
            left: 16,
            child: AQILegend(),
          ),

          // Layer 5: Recenter Button
          Positioned(
            bottom: 200,
            right: 16,
            child: _buildRecenterButton(),
          ),

          // Layer 6: Bottom Sheet
          const DraggableBottomSheet(),
        ],
      ),
    );
  }

  List<Polyline> _buildPolylines(
    List<RouteModel> routes,
    RouteModel? selectedRoute,
  ) {
    return routes.map((route) {
      final isSelected = selectedRoute?.id == route.id;

      return Polyline(
        points: route.coordinates
            .map((c) => LatLng(c.latitude, c.longitude))
            .toList(),
        strokeWidth: isSelected ? 6.0 : 4.0,
        color: _getColorFromAQI(route.avgAqi, isSelected),
        borderStrokeWidth: isSelected ? 0 : 2,
        borderColor: Colors.white.withOpacity(0.5),
      );
    }).toList();
  }

  List<Marker> _buildMarkers(List<RouteModel> routes) {
    if (routes.isEmpty) return [];

    final firstRoute = routes.first;

    return [
      // Start marker (blue)
      Marker(
        point: LatLng(
          firstRoute.coordinates.first.latitude,
          firstRoute.coordinates.first.longitude,
        ),
        width: 40,
        height: 40,
        child: const Icon(
          Icons.location_on,
          color: Colors.blue,
          size: 40,
        ),
      ),

      // End marker (red)
      Marker(
        point: LatLng(
          firstRoute.coordinates.last.latitude,
          firstRoute.coordinates.last.longitude,
        ),
        width: 40,
        height: 40,
        child: const Icon(
          Icons.location_on,
          color: Colors.red,
          size: 40,
        ),
      ),
    ];
  }

  Color _getColorFromAQI(int aqi, bool isSelected) {
    Color baseColor;
    if (aqi <= 50) {
      baseColor = const Color(0xFF06FF64); // Green
    } else if (aqi <= 100) {
      baseColor = const Color(0xFFFFFC00); // Yellow
    } else {
      baseColor = const Color(0xFFFFA500); // Orange
    }

    return isSelected ? baseColor : baseColor.withOpacity(0.4);
  }

  Widget _buildRecenterButton() {
    return Material(
      color: Colors.white,
      shape: const CircleBorder(),
      elevation: 4,
      child: InkWell(
        onTap: () {
          _mapController.move(
            const LatLng(16.0544, 108.2022),
            13.0,
          );
        },
        customBorder: const CircleBorder(),
        child: Container(
          width: 48,
          height: 48,
          alignment: Alignment.center,
          child: const Icon(
            Icons.my_location,
            color: Color(0xFF00D9A3),
            size: 24,
          ),
        ),
      ),
    );
  }
}
