import 'dart:typed_data';

import 'package:image/image.dart' as img;

class ImagePreprocessor {
  static const int resizeSize = 256;
  static const int cropSize = 224;

  static const List<double> mean = [
    0.485,
    0.456,
    0.406,
  ];

  static const List<double> std = [
    0.229,
    0.224,
    0.225,
  ];

  /// Converts encoded image bytes into a normalized NCHW Float32 tensor.
  static Float32List preprocess(Uint8List imageBytes) {
    // Decode the image.
    final decoded = img.decodeImage(imageBytes);

    if (decoded == null) {
      throw Exception('Unable to decode the captured image.');
    }

    // Apply EXIF orientation before resizing.
    final oriented = img.bakeOrientation(decoded);

    // Resize the shorter edge to 256 while preserving aspect ratio.
    final int resizedWidth;
    final int resizedHeight;

    if (oriented.width <= oriented.height) {
      resizedWidth = resizeSize;
      resizedHeight =
          (oriented.height * resizeSize / oriented.width).floor();
    } else {
      resizedHeight = resizeSize;
      resizedWidth =
          (oriented.width * resizeSize / oriented.height).floor();
    }

    final resized = img.copyResize(
      oriented,
      width: resizedWidth,
      height: resizedHeight,
      interpolation: img.Interpolation.linear,
    );

    // Center crop to 224 x 224.
    final cropX = (resized.width - cropSize) ~/ 2;
    final cropY = (resized.height - cropSize) ~/ 2;

    final cropped = img.copyCrop(
      resized,
      x: cropX,
      y: cropY,
      width: cropSize,
      height: cropSize,
    );

    // Convert RGB pixels to normalized NCHW float32 format.
    final planeSize = cropSize * cropSize;
    final tensor = Float32List(3 * planeSize);

    for (int y = 0; y < cropSize; y++) {
      for (int x = 0; x < cropSize; x++) {
        final pixel = cropped.getPixel(x, y);

        final index = y * cropSize + x;

        final r = pixel.r / 255.0;
        final g = pixel.g / 255.0;
        final b = pixel.b / 255.0;

        tensor[index] = (r - mean[0]) / std[0];
        tensor[planeSize + index] = (g - mean[1]) / std[1];
        tensor[(2 * planeSize) + index] = (b - mean[2]) / std[2];
      }
    }

    return tensor;
  }
}