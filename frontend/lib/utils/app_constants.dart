import 'package:flutter_dotenv/flutter_dotenv.dart';

class AppConstants {
  static String get baseUrl =>
      dotenv.env['API_BASE_URL'] ?? 'http://192.168.1.36:5000/api';

  static const String healthEndpoint = '/health';
  static const String databaseHealthEndpoint = '/health/db';
  static const String heritageEndpoint = '/heritage';

  static Duration get apiTimeout => Duration(
        seconds: int.tryParse(
              dotenv.env['API_TIMEOUT'] ?? '15',
            ) ??
            15,
      );
}