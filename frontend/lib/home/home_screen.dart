
import 'package:flutter/material.dart';
import 'package:camera/camera.dart';
import 'package:geolocator/geolocator.dart';
import 'package:file_saver/file_saver.dart';

import '../discovery/widgets/recognition_sheet.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  CameraController? _cameraController;

  bool _isCameraReady = false;
  bool _isProcessing = false;
  bool _cameraError = false;

  String _locationText = 'Getting location...';

  Map<String, String>? _recognitionResult;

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
      bool serviceEnabled =
          await Geolocator.isLocationServiceEnabled();

      if (!serviceEnabled) {
        if (!mounted) return;
        setState(() => _locationText = 'Location disabled');
        return;
      }

      LocationPermission permission =
          await Geolocator.checkPermission();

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

    setState(() {
      _isProcessing = true;
      _recognitionResult = null;
    });

    try {
      final image = await _cameraController!.takePicture();

      debugPrint('Captured image: ${image.path}');

      // Read the captured image as bytes.
      final imageBytes = await image.readAsBytes();

      // Save the image locally / download in browser.
      await FileSaver.instance.saveFile(
        name: 'aasha_${DateTime.now().millisecondsSinceEpoch}',
        bytes: imageBytes,
        fileExtension: 'jpg',
        mimeType: MimeType.jpeg,
      );

      debugPrint('Image saved successfully');

      // TODO: Send imageBytes to the ML backend.
      // For now, simulate recognition.
      await Future.delayed(const Duration(seconds: 2));

      if (!mounted) return;

      setState(() {
        _recognitionResult = {
          'name': 'Krishna Mandir',
          'location': 'Patan Durbar Square, Lalitpur',
          'description':
              'A remarkable stone temple dedicated to Lord Krishna, '
              'known for its distinctive architecture and intricate carvings.',
        };

        _isProcessing = false;
      });
    } catch (e) {
      debugPrint('Capture or save error: $e');

      if (!mounted) return;

      setState(() {
        _isProcessing = false;
      });

      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text('Unable to capture or save the photo.'),
        ),
      );
    }
  }

  @override
  void dispose() {
    _cameraController?.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Stack(
        children: [
          // CAMERA PREVIEW
          if (_isCameraReady && _cameraController != null)
            SizedBox.expand(
              child: CameraPreview(_cameraController!),
            )
          else if (_cameraError)
            const Center(
              child: Text('Unable to access camera'),
            )
          else
            const Center(
              child: CircularProgressIndicator(),
            ),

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
                      const Icon(
                        Icons.location_on,
                        size: 16,
                      ),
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

          // CAPTURE BUTTON
          Positioned(
            bottom: 180,
            left: 0,
            right: 0,
            child: Center(
              child: GestureDetector(
                onTap: _capturePhoto,
                child: Container(
                  width: 76,
                  height: 76,
                  decoration: BoxDecoration(
                    shape: BoxShape.circle,
                    border: Border.all(
                      color: Colors.white,
                      width: 4,
                    ),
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

          // DISCOVERY PANEL
          Positioned.fill(
            child: RecognitionSheet(
              result: _recognitionResult,
            ),
          ),
        ],
      ),
    );
  }
}
