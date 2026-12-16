
import 'dart:convert';

import 'package:http/http.dart' as http;

import '../models/cultural_object_model.dart';
import '../utils/app_constants.dart';

class HeritageService {
  final http.Client _client;
  final bool _ownsClient;

  HeritageService({http.Client? client})
      : _client = client ?? http.Client(),
        _ownsClient = client == null;

  Uri _buildUri(String endpoint) {
    return Uri.parse('${AppConstants.baseUrl}$endpoint');
  }

  // Check whether the backend is running.
  Future<Map<String, dynamic>> checkBackendHealth() async {
    final response = await _client
        .get(_buildUri(AppConstants.healthEndpoint))
        .timeout(AppConstants.apiTimeout);

    return _handleResponse(response);
  }

  // Check whether the backend can connect to its database.
  Future<Map<String, dynamic>> checkDatabaseHealth() async {
    final response = await _client
        .get(_buildUri(AppConstants.databaseHealthEndpoint))
        .timeout(AppConstants.apiTimeout);

    return _handleResponse(response);
  }

  // Fetch all available heritage sites.
  Future<List<CulturalObject>> getAllHeritageSites() async {
    final response = await _client
        .get(_buildUri(AppConstants.heritageEndpoint))
        .timeout(AppConstants.apiTimeout);

    final data = _handleResponse(response);

    final sites = data['heritage_sites'];

    if (sites is! List) {
      throw Exception(
        'Invalid API response: heritage_sites must be a list.',
      );
    }

    return sites.map((site) {
      if (site is! Map) {
        throw Exception('Invalid heritage site record.');
      }

      return CulturalObject.fromJson(
        Map<String, dynamic>.from(site),
      );
    }).toList();
  }

  // Fetch one heritage site using its recognition ID.
  Future<CulturalObject> getHeritageByRecognitionId(
    String recognitionId,
  ) async {
    final encodedId = Uri.encodeComponent(recognitionId);

    final response = await _client
        .get(
          _buildUri(
            '${AppConstants.heritageEndpoint}/$encodedId',
          ),
        )
        .timeout(AppConstants.apiTimeout);

    final data = _handleResponse(response);

    return CulturalObject.fromJson(data);
  }

  // Handle HTTP status codes and decode JSON responses.
  Map<String, dynamic> _handleResponse(http.Response response) {
    dynamic decoded;

    try {
      decoded = jsonDecode(response.body);
    } catch (_) {
      throw Exception(
        'Invalid JSON response from server '
        '(${response.statusCode}).',
      );
    }

    if (response.statusCode >= 200 &&
        response.statusCode < 300) {
      if (decoded is! Map) {
        throw Exception('Unexpected API response format.');
      }

      return Map<String, dynamic>.from(decoded);
    }

    final message = decoded is Map
        ? decoded['message']?.toString()
        : null;

    throw Exception(
      message ?? 'API request failed (${response.statusCode}).',
    );
  }

  // Close the HTTP client when the service owns it.
  void dispose() {
    if (_ownsClient) {
      _client.close();
    }
  }
}
