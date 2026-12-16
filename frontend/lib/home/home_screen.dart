import 'package:flutter/material.dart';
import 'package:camera/camera.dart';
import 'package:geolocator/geolocator.dart';
import 'package:file_saver/file_saver.dart';

import '../models/recognition_model.dart';
import '../services/recognition_service.dart';
import '../models/cultural_object_model.dart';
import '../services/heritage_service.dart';

import 'dart:typed_data';

import '../discovery/widgets/recognition_sheet.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  CameraController? _cameraController;
  final RecognitionService _recognitionService = RecognitionService();

  bool _isCameraReady = false;
  bool _isProcessing = false;
  bool _cameraError = false;
  Uint8List? _capturedImage;

  String _locationText = 'Getting location...';

  final HeritageService _heritageService = HeritageService();

  RecognitionModel? _recognitionResult;
  CulturalObject? _heritageResult;
  String? _heritageError;

  @override
  void initState() {
    super.initState();
    _initializeCamera();
    _getUserLocation();
  }

  // CAMERA INITIALIZATION
  Future<void> _initializeCamera() async {
    try {
      final cameras = await availableCameras();

      if (cameras.isEmpty) {
        if (!mounted) return;
        setState(() => _cameraError = true);
        return;
      }

      _cameraController = CameraController(
        cameras.first,
        ResolutionPreset.high,
        enableAudio: false,
      );

      await _cameraController!.initialize();

      if (!mounted) return;

      setState(() {
        _isCameraReady = true;
      });
    } catch (e) {
      debugPrint('Camera initialization error: $e');

      if (!mounted) return;
      setState(() => _cameraError = true);
    }
  }

  // LOCATION
  Future<void> _getUserLocation() async {
    try {
      bool serviceEnabled = await Geolocator.isLocationServiceEnabled();

      if (!serviceEnabled) {
        if (!mounted) return;
        setState(() => _locationText = 'Location disabled');
        return;
      }

      LocationPermission permission = await Geolocator.checkPermission();

      if (permission == LocationPermission.denied) {
        permission = await Geolocator.requestPermission();
      }

      if (permission == LocationPermission.denied ||
          permission == LocationPermission.deniedForever) {
        if (!mounted) return;
        setState(() => _locationText = 'Location unavailable');
        return;
      }

      final position = await Geolocator.getCurrentPosition(
        locationSettings: const LocationSettings(
          accuracy: LocationAccuracy.medium,
        ),
      );

      if (!mounted) return;

      setState(() {
        _locationText =
            '${position.latitude.toStringAsFixed(4)}, '
            '${position.longitude.toStringAsFixed(4)}';
      });
    } catch (e) {
      debugPrint('Location error: $e');

      if (!mounted) return;
      setState(() => _locationText = 'Location unavailable');
    }
  }

  // CAPTURE AND SAVE PHOTO

  Future<void> _capturePhoto() async {
    if (!_isCameraReady || _isProcessing) return;
    _capturedImage = null;

    setState(() {
      _isProcessing = true;
      _recognitionResult = null;
      _heritageResult = null;
      _heritageError = null;
      _capturedImage = null;
    });

    try {
      final image = await _cameraController!.takePicture();

      debugPrint('Captured image: ${image.path}');

      final imageBytes = await image.readAsBytes();
      if (!mounted) return;

      setState(() {
        _capturedImage = imageBytes;
      });

      // Keep your existing image-saving functionality.
      await FileSaver.instance.saveFile(
        name: 'aasha_${DateTime.now().millisecondsSinceEpoch}',
        bytes: imageBytes,
        fileExtension: 'jpg',
        mimeType: MimeType.jpeg,
      );

      debugPrint('Image saved successfully');

      // EXISTING ONNX RECOGNITION: unchanged.
      final RecognitionModel prediction = await _recognitionService.recognize(
        imageBytes,
      );

      debugPrint('Recognized temple: ${prediction.label}');
      debugPrint('Confidence: ${prediction.confidencePercentage}');

      if (!mounted) return;

      // Immediately retain the ML prediction and confidence.
      setState(() {
        _recognitionResult = prediction;
      });

      // NEW: Fetch the matching heritage record from the backend.
      try {
        final heritage = await _heritageService.getHeritageByRecognitionId(
          prediction.label,
        );

        if (!mounted) return;

        setState(() {
          _heritageResult = heritage;
        });

        debugPrint('Heritage data loaded: ${heritage.name}');
      } catch (e) {
        debugPrint('Heritage API error: $e');

        if (!mounted) return;

        setState(() {
          _heritageError = e.toString();
        });
      }
    } catch (e) {
      debugPrint('Capture or recognition error: $e');

      if (!mounted) return;

      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text('Unable to capture or recognize the image.'),
        ),
      );
    } finally {
      if (mounted) {
        setState(() {
          _isProcessing = false;
        });
      }
    }
  }

  @override
  void dispose() {
    _cameraController?.dispose();
    _recognitionService.dispose();
    _heritageService.dispose();
    super.dispose();
  }

  void _resetCamera() {
    if (!mounted) return;

    setState(() {
      _capturedImage = null;
      _recognitionResult = null;
      _heritageResult = null;
      _heritageError = null;
      _isProcessing = false;
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Stack(
        children: [
          // CAMERA PREVIEW
          // CAMERA PREVIEW - PRESERVE ASPECT RATIO
          if (_capturedImage != null)
            SizedBox.expand(
              child: Image.memory(_capturedImage!, fit: BoxFit.cover),
            )
          else if (_isCameraReady && _cameraController != null)
            SizedBox.expand(
              child: FittedBox(
                fit: BoxFit.cover,
                child: SizedBox(
                  width: _cameraController!.value.previewSize!.height,
                  height: _cameraController!.value.previewSize!.width,
                  child: CameraPreview(_cameraController!),
                ),
              ),
            )
          else if (_cameraError)
            const Center(child: Text('Unable to access camera'))
          else
            const Center(child: CircularProgressIndicator()),

          // LOCATION INDICATOR
          SafeArea(
            child: Align(
              alignment: Alignment.topRight,
              child: Padding(
                padding: const EdgeInsets.all(16),
                child: Container(
                  padding: const EdgeInsets.symmetric(
                    horizontal: 12,
                    vertical: 9,
                  ),
                  decoration: BoxDecoration(
                    color: Colors.black.withValues(alpha: 0.55),
                    borderRadius: BorderRadius.circular(20),
                  ),
                  child: Row(
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      const Icon(Icons.location_on, size: 16),
                      const SizedBox(width: 6),
                      Text(_locationText),
                    ],
                  ),
                ),
              ),
            ),
          ),

          // PROCESSING INDICATOR
          if (_isProcessing)
            Container(
              color: Colors.black.withValues(alpha: 0.35),
              child: const Center(
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    CircularProgressIndicator(),
                    SizedBox(height: 16),
                    Text(
                      'Saving and discovering...',
                      style: TextStyle(fontSize: 16),
                    ),
                  ],
                ),
              ),
            ),

          // CAMERA CAPTURE / RESET BUTTON
          if (_capturedImage == null)
            Positioned(
              bottom: 180,
              left: 0,
              right: 0,
              child: Center(
                child: GestureDetector(
                  onTap: _isProcessing ? null : _capturePhoto,
                  child: Opacity(
                    opacity: _isProcessing ? 0.5 : 1.0,
                    child: Container(
                      width: 76,
                      height: 76,
                      decoration: BoxDecoration(
                        shape: BoxShape.circle,
                        border: Border.all(color: Colors.white, width: 4),
                      ),
                      child: Padding(
                        padding: const EdgeInsets.all(6),
                        child: Container(
                          decoration: const BoxDecoration(
                            shape: BoxShape.circle,
                            color: Colors.white,
                          ),
                        ),
                      ),
                    ),
                  ),
                ),
              ),
            )
          else if (!_isProcessing)
            Positioned(
              bottom: 180,
              left: 0,
              right: 0,
              child: Center(
                child: GestureDetector(
                  onTap: _resetCamera,
                  child: Container(
                    width: 76,
                    height: 76,
                    decoration: BoxDecoration(
                      shape: BoxShape.circle,
                      color: const Color(0xFFC58B45),
                      border: Border.all(color: Colors.white, width: 3),
                    ),
                    child: const Icon(
                      Icons.refresh,
                      color: Colors.white,
                      size: 36,
                    ),
                  ),
                ),
              ),
            ),

          // DISCOVERY PANEL
          Positioned.fill(
            child: RecognitionSheet(
              recognition: _recognitionResult,
              heritage: _heritageResult,
              error: _heritageError,
              isLoading: _isProcessing,
            ),
          ),
        ],
      ),
    );
  }
}
