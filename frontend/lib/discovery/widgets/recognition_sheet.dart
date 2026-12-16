
import 'package:flutter/material.dart';

import '../../models/recognition_model.dart';
import '../../models/cultural_object_model.dart';

class RecognitionSheet extends StatelessWidget {
  final RecognitionModel? recognition;
  final CulturalObject? heritage;
  final String? error;
  final bool isLoading;

  const RecognitionSheet({
    super.key,
    required this.recognition,
    required this.heritage,
    required this.error,
    this.isLoading = false,
  });

  @override
  Widget build(BuildContext context) {
    return DraggableScrollableSheet(
      initialChildSize: 0.13,
      minChildSize: 0.13,
      maxChildSize: 0.85,
      snap: true,
      snapSizes: const [0.13, 0.45, 0.85],
      builder: (context, scrollController) {
        return Container(
          decoration: const BoxDecoration(
            color: Color(0xFF171717),
            borderRadius: BorderRadius.vertical(
              top: Radius.circular(26),
            ),
          ),
          child: ListView(
            controller: scrollController,
            padding: const EdgeInsets.fromLTRB(22, 12, 22, 32),
            children: [
              // Drag handle
              Center(
                child: Container(
                  width: 42,
                  height: 5,
                  decoration: BoxDecoration(
                    color: Colors.white38,
                    borderRadius: BorderRadius.circular(10),
                  ),
                ),
              ),

              const SizedBox(height: 20),

              // Header
              Row(
                children: [
                  const Expanded(
                    child: Text(
                      'Discover',
                      style: TextStyle(
                        color: Colors.white70,
                        fontSize: 14,
                        fontWeight: FontWeight.w500,
                      ),
                    ),
                  ),
                  if (recognition != null)
                    _ConfidenceBadge(
                      confidence: recognition!.confidencePercentage,
                    ),
                ],
              ),

              const SizedBox(height: 10),

              // Heritage title
              Text(
                heritage?.name ??
                    recognition?.displayName ??
                    'Discover a place',
                style: const TextStyle(
                  color: Colors.white,
                  fontSize: 25,
                  fontWeight: FontWeight.bold,
                ),
              ),

              const SizedBox(height: 10),

              // Location
              if (heritage != null)
                _LocationInfo(
                  address: heritage!.address,
                  location: heritage!.location,
                ),

              if (recognition == null) ...[
                const SizedBox(height: 14),
                const Text(
                  'Point your camera at a heritage structure and '
                  'capture a photo to discover its story.',
                  style: TextStyle(
                    color: Colors.white70,
                    fontSize: 14,
                    height: 1.5,
                  ),
                ),
              ],

              // Loading state
              if (isLoading && recognition != null) ...[
                const SizedBox(height: 20),
                const LinearProgressIndicator(
                  color: Color(0xFFC58B45),
                  backgroundColor: Colors.white12,
                ),
                const SizedBox(height: 10),
                const Text(
                  'Loading heritage information...',
                  style: TextStyle(
                    color: Colors.white70,
                    fontSize: 13,
                  ),
                ),
              ],

              // Backend error
              if (error != null) ...[
                const SizedBox(height: 18),
                Container(
                  padding: const EdgeInsets.all(14),
                  decoration: BoxDecoration(
                    color: Colors.red.withValues(alpha: 0.12),
                    borderRadius: BorderRadius.circular(14),
                    border: Border.all(
                      color: Colors.red.withValues(alpha: 0.3),
                    ),
                  ),
                  child: Row(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      const Icon(
                        Icons.info_outline,
                        color: Colors.orangeAccent,
                      ),
                      const SizedBox(width: 10),
                      Expanded(
                        child: Text(
                          'Recognition succeeded, but heritage '
                          'information could not be loaded.\n$error',
                          style: const TextStyle(
                            color: Colors.white70,
                            height: 1.4,
                          ),
                        ),
                      ),
                    ],
                  ),
                ),
              ],

              // Backend content
              if (heritage != null) ...[
                if (_hasText(heritage!.shortDescription))
                  _InfoSection(
                    title: 'About this place',
                    content: heritage!.shortDescription!,
                    icon: Icons.info_outline,
                  ),

                if (_hasText(heritage!.historicalBackground))
                  _InfoSection(
                    title: 'Historical background',
                    content: heritage!.historicalBackground!,
                    icon: Icons.history,
                  ),

                if (_hasText(heritage!.culturalSignificance))
                  _InfoSection(
                    title: 'Cultural significance',
                    content: heritage!.culturalSignificance!,
                    icon: Icons.account_balance,
                  ),

                if (_hasText(heritage!.architecturalOverview))
                  _InfoSection(
                    title: 'Architecture',
                    content: heritage!.architecturalOverview!,
                    icon: Icons.architecture,
                  ),

                if (_hasText(heritage!.visitorInformation))
                  _InfoSection(
                    title: 'Visitor information',
                    content: heritage!.visitorInformation!,
                    icon: Icons.explore_outlined,
                  ),

                if (_hasText(heritage!.address) ||
                    _hasText(heritage!.location))
                  _InfoSection(
                    title: 'Location',
                    content: [
                      if (_hasText(heritage!.address))
                        heritage!.address!,
                      if (_hasText(heritage!.location))
                        heritage!.location,
                    ].join('\n'),
                    icon: Icons.location_on_outlined,
                  ),
              ],
            ],
          ),
        );
      },
    );
  }

  static bool _hasText(String? value) =>
      value != null && value.trim().isNotEmpty;
}

class _ConfidenceBadge extends StatelessWidget {
  final String confidence;

  const _ConfidenceBadge({
    required this.confidence,
  });

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.symmetric(
        horizontal: 11,
        vertical: 7,
      ),
      decoration: BoxDecoration(
        color: const Color(0xFFC58B45).withValues(alpha: 0.15),
        borderRadius: BorderRadius.circular(20),
      ),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          const Icon(
            Icons.verified_outlined,
            color: Color(0xFFC58B45),
            size: 16,
          ),
          const SizedBox(width: 6),
          Text(
            confidence,
            style: const TextStyle(
              color: Color(0xFFE2B778),
              fontWeight: FontWeight.w600,
              fontSize: 12,
            ),
          ),
        ],
      ),
    );
  }
}

class _LocationInfo extends StatelessWidget {
  final String? address;
  final String location;

  const _LocationInfo({
    required this.address,
    required this.location,
  });

  @override
  Widget build(BuildContext context) {
    final parts = [
      if (address != null && address!.trim().isNotEmpty) address!,
      if (location.isNotEmpty) location,
    ];

    if (parts.isEmpty) return const SizedBox.shrink();

    return Row(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        const Icon(
          Icons.location_on_outlined,
          color: Color(0xFFC58B45),
          size: 17,
        ),
        const SizedBox(width: 6),
        Expanded(
          child: Text(
            parts.join(' • '),
            style: const TextStyle(
              color: Colors.white60,
              fontSize: 13,
            ),
          ),
        ),
      ],
    );
  }
}

class _InfoSection extends StatelessWidget {
  final String title;
  final String content;
  final IconData icon;

  const _InfoSection({
    required this.title,
    required this.content,
    required this.icon,
  });

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.only(top: 24),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Icon(
                icon,
                color: const Color(0xFFC58B45),
                size: 19,
              ),
              const SizedBox(width: 9),
              Text(
                title,
                style: const TextStyle(
                  color: Colors.white,
                  fontSize: 16,
                  fontWeight: FontWeight.w600,
                ),
              ),
            ],
          ),
          const SizedBox(height: 10),
          Text(
            content,
            style: const TextStyle(
              color: Colors.white70,
              fontSize: 14,
              height: 1.6,
            ),
          ),
        ],
      ),
    );
  }
}
