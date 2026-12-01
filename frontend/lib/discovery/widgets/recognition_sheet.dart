
import 'package:flutter/material.dart';

class RecognitionSheet extends StatelessWidget {
  final Map<String, String>? result;

  const RecognitionSheet({
    super.key,
    this.result,
  });

  @override
  Widget build(BuildContext context) {
    final name = result?['name'] ?? 'Discover a place';
    final location = result?['location'] ?? 'Kathmandu Valley, Nepal';

    final description = result?['description'] ??
        'Discover the stories behind the monuments, architecture, '
        'and street art around you. Explore the history and cultural '
        'significance of places through community-based storytelling.';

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
              top: Radius.circular(28),
            ),
          ),
          child: ListView(
            controller: scrollController,
            padding: const EdgeInsets.symmetric(horizontal: 24),
            children: [
              const SizedBox(height: 12),

              // DRAG HANDLE
              Center(
                child: Container(
                  width: 40,
                  height: 5,
                  decoration: BoxDecoration(
                    color: Colors.grey.shade600,
                    borderRadius: BorderRadius.circular(10),
                  ),
                ),
              ),

              const SizedBox(height: 22),

              // PLACE NAME
              Text(
                name,
                style: const TextStyle(
                  fontSize: 24,
                  fontWeight: FontWeight.bold,
                ),
              ),

              const SizedBox(height: 8),

              // LOCATION
              Row(
                children: [
                  Icon(
                    Icons.location_on,
                    size: 16,
                    color: Colors.grey.shade400,
                  ),
                  const SizedBox(width: 6),
                  Expanded(
                    child: Text(
                      location,
                      style: TextStyle(
                        color: Colors.grey.shade400,
                      ),
                    ),
                  ),
                ],
              ),

              const SizedBox(height: 28),

              // INTRODUCTION
              const Text(
                'Discover this place',
                style: TextStyle(
                  fontSize: 19,
                  fontWeight: FontWeight.bold,
                ),
              ),

              const SizedBox(height: 12),

              Text(
                description,
                style: const TextStyle(
                  fontSize: 16,
                  height: 1.6,
                ),
              ),

              const SizedBox(height: 28),

              // HISTORY
              const Text(
                'History & cultural significance',
                style: TextStyle(
                  fontSize: 19,
                  fontWeight: FontWeight.bold,
                ),
              ),

              const SizedBox(height: 12),

              const Text(
                'Every heritage site has a story. Learn about its '
                'historical background, cultural importance, and '
                'the people who have preserved its legacy.',
                style: TextStyle(
                  fontSize: 16,
                  height: 1.6,
                ),
              ),

              const SizedBox(height: 28),

              // ARCHITECTURE
              const Text(
                'Architecture',
                style: TextStyle(
                  fontSize: 19,
                  fontWeight: FontWeight.bold,
                ),
              ),

              const SizedBox(height: 12),

              const Text(
                'Explore the architectural style, materials, '
                'craftsmanship, and distinctive features of this place.',
                style: TextStyle(
                  fontSize: 16,
                  height: 1.6,
                ),
              ),

              const SizedBox(height: 28),

              // COMMUNITY STORIES
              const Text(
                'Community stories',
                style: TextStyle(
                  fontSize: 19,
                  fontWeight: FontWeight.bold,
                ),
              ),

              const SizedBox(height: 12),

              const Text(
                'Discover the memories, experiences, and perspectives '
                'of the local community.',
                style: TextStyle(
                  fontSize: 16,
                  height: 1.6,
                ),
              ),

              const SizedBox(height: 40),
            ],
          ),
        );
      },
    );
  }
}
