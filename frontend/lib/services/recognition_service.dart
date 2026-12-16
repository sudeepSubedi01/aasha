import 'dart:convert';
import 'dart:math' as math;
import 'dart:typed_data';

import 'package:flutter/services.dart';
import 'package:flutter_onnxruntime/flutter_onnxruntime.dart';

import '../models/recognition_model.dart';
import 'image_preprocessor.dart';

class RecognitionService {
  final OnnxRuntime _runtime = OnnxRuntime();

  OrtSession? _session;
  List<String> _classNames = [];

  bool get isInitialized => _session != null;

  /// Load the ONNX model and class names.
  Future<void> initialize() async {
    if (_session != null) return;

    final classNamesJson = await rootBundle.loadString(
      'assets/models/class_names.json',
    );

    final Map<String, dynamic> classMap =
        jsonDecode(classNamesJson);

    final sortedClasses = classMap.entries.toList()
      ..sort((a, b) => (a.value as int).compareTo(b.value as int));

    _classNames = sortedClasses.map((entry) => entry.key).toList();

    final session = await _runtime.createSessionFromAsset(
      'assets/models/temple_classifier.onnx',
    );

    if (!session.inputNames.contains('image') ||
        !session.outputNames.contains('logits')) {
      await session.close();
      throw Exception('Unexpected ONNX model input or output names.');
    }

    _session = session;

    print('ONNX model initialized successfully.');
    print('Input names: ${session.inputNames}');
    print('Output names: ${session.outputNames}');
  }

  /// Recognize a temple from encoded image bytes.
  Future<RecognitionModel> recognize(Uint8List imageBytes) async {
    await initialize();

    final session = _session!;

    // Preprocess image into normalized NCHW float32 format.
    final Float32List inputData =
        ImagePreprocessor.preprocess(imageBytes);

    OrtValue? inputTensor;
    Map<String, OrtValue>? outputs;

    try {
      inputTensor = await OrtValue.fromList(
        inputData,
        [1, 3, 224, 224],
      );

      outputs = await session.run({
        'image': inputTensor,
      });

      final outputTensor = outputs['logits'];

      if (outputTensor == null) {
        throw Exception('ONNX model did not return logits.');
      }

      final logits = await outputTensor.asFlattenedList();

      if (logits.length != _classNames.length) {
        throw Exception(
          'Unexpected number of model outputs: ${logits.length}',
        );
      }

      // Numerically stable softmax.
      final maxLogit = logits
          .map((value) => (value as num).toDouble())
          .reduce((a, b) => a > b ? a : b);

      final exponentials = logits.map((value) {
        return math.exp((value as num).toDouble() - maxLogit);
      }).toList();

      final sum = exponentials.reduce((a, b) => a + b);

      final probabilities = exponentials
          .map((value) => value / sum)
          .toList();

      // Find the class with the highest score.
      int bestIndex = 0;

      for (int i = 1; i < probabilities.length; i++) {
        if (probabilities[i] > probabilities[bestIndex]) {
          bestIndex = i;
        }
      }

      return RecognitionModel(
        label: _classNames[bestIndex],
        confidence: probabilities[bestIndex],
      );
    } finally {
      if (inputTensor != null) {
        await inputTensor.dispose();
      }

      if (outputs != null) {
        for (final tensor in outputs.values) {
          await tensor.dispose();
        }
      }
    }
  }

  /// Release the ONNX session.
  Future<void> dispose() async {
    final session = _session;
    _session = null;

    if (session != null) {
      await session.close();
    }
  }
}

