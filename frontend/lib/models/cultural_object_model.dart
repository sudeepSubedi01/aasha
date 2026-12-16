
class CulturalObject {
  final String id;
  final String recognitionId;
  final String name;

  final String? shortDescription;
  final String? historicalBackground;
  final String? culturalSignificance;
  final String? architecturalOverview;
  final String? visitorInformation;

  final String? city;
  final String? country;
  final double? latitude;
  final double? longitude;
  final String? address;

  final DateTime? createdAt;

  const CulturalObject({
    required this.id,
    required this.recognitionId,
    required this.name,
    this.shortDescription,
    this.historicalBackground,
    this.culturalSignificance,
    this.architecturalOverview,
    this.visitorInformation,
    this.city,
    this.country,
    this.latitude,
    this.longitude,
    this.address,
    this.createdAt,
  });

  factory CulturalObject.fromJson(Map<String, dynamic> json) {
    return CulturalObject(
      id: json['id']?.toString() ?? '',
      recognitionId: json['recognition_id']?.toString() ?? '',
      name: json['name']?.toString() ?? 'Unknown heritage site',

      shortDescription: json['short_description']?.toString(),
      historicalBackground: json['historical_background']?.toString(),
      culturalSignificance: json['cultural_significance']?.toString(),
      architecturalOverview: json['architectural_overview']?.toString(),
      visitorInformation: json['visitor_information']?.toString(),

      city: json['city']?.toString(),
      country: json['country']?.toString(),

      latitude: _toDouble(json['latitude']),
      longitude: _toDouble(json['longitude']),

      address: json['address']?.toString(),

      createdAt: json['created_at'] != null
          ? DateTime.tryParse(json['created_at'].toString())
          : null,
    );
  }

  static double? _toDouble(dynamic value) {
    if (value == null) return null;
    if (value is num) return value.toDouble();
    return double.tryParse(value.toString());
  }

  String get location {
    final parts = [city, country]
        .where((part) => part != null && part.isNotEmpty)
        .toList();

    return parts.join(', ');
  }

  bool get hasCoordinates =>
      latitude != null && longitude != null;
}
