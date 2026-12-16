class RecognitionModel {
  final String label;
  final double confidence;

  const RecognitionModel({
    required this.label,
    required this.confidence,
  });

  String get displayName {
    switch (label) {
      case 'bhimsen_mandir':
        return 'Bhimsen Mandir';
      case 'char_narayan_mandir':
        return 'Char Narayan Mandir';
      case 'chyasin_dega':
        return 'Chyasin Dega';
      case 'hari_shankar_temple':
        return 'Hari Shankar Temple';
      case 'krishna_mandir':
        return 'Krishna Mandir';
      case 'vishwanath_mandir':
        return 'Vishwanath Mandir';
      default:
        return label;
    }
  }

  String get confidencePercentage =>
      '${(confidence * 100).toStringAsFixed(2)}%';
}