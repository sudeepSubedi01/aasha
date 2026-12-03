-- Active: 1796143611327@@127.0.0.1@5432@cbr_heritage
INSERT INTO heritage_sites (
    recognition_id,
    name,
    short_description,
    historical_background,
    cultural_significance,
    architectural_overview,
    visitor_information,
    city,
    country,
    latitude,
    longitude,
    address
)
VALUES
(
    'HER-001',
    'Kathmandu Durbar Square',
    'A historic royal palace complex located in the heart of Kathmandu.',
    'Kathmandu Durbar Square served as the royal palace of the Malla kings and later the Shah dynasty.',
    'It represents Nepalese history, culture, traditional festivals, and Newari civilization.',
    'The complex features traditional pagoda-style temples, courtyards, palaces, and intricate wood carvings.',
    'Visitors can explore temples, museums, and historical monuments. Entry fees may apply.',
    'Kathmandu',
    'Nepal',
    27.7048,
    85.3076,
    'Basantapur, Kathmandu'
),
(
    'HER-002',
    'Patan Durbar Square',
    'A UNESCO World Heritage Site famous for its traditional Newari architecture.',
    'Patan Durbar Square was historically the royal palace of the Malla kings of Lalitpur.',
    'It is an important center of traditional art, metalwork, woodcraft, and religious practices.',
    'It contains stone temples, ancient palaces, courtyards, and beautifully carved structures.',
    'Visitors can explore the Patan Museum and surrounding temples.',
    'Lalitpur',
    'Nepal',
    27.6725,
    85.3250,
    'Mangal Bazaar, Lalitpur'
),
(
    'HER-003',
    'Swayambhunath Stupa',
    'An ancient Buddhist religious complex situated on a hill overlooking Kathmandu Valley.',
    'Swayambhunath is one of the oldest religious sites in Nepal and has a history spanning many centuries.',
    'It symbolizes Buddhist teachings and religious harmony in Nepal.',
    'The complex features a white dome, golden spire, Buddha eyes, prayer wheels, and shrines.',
    'Visitors can reach the stupa by climbing the eastern staircase or using the road.',
    'Kathmandu',
    'Nepal',
    27.7149,
    85.2906,
    'Swayambhu, Kathmandu'
);




INSERT INTO street_artworks (
    recognition_id,
    title,
    short_description,
    artist_name,
    artist_bio,
    story_behind_artwork,
    inspiration,
    intended_message,
    cultural_context,
    artist_contact,
    city,
    country,
    latitude,
    longitude,
    address,
    created_year
)
VALUES
(
    'ART-001',
    'Living Heritage',
    'A mural celebrating Nepalese traditional culture and heritage.',
    'Local Artist',
    'A contemporary artist working to promote Nepalese culture through public art.',
    'The artwork represents the relationship between traditional culture and modern society.',
    'Inspired by traditional Nepalese festivals and cultural practices.',
    'Preserve cultural identity and pass traditions to future generations.',
    'Inspired by Newari culture and Kathmandu Valley heritage.',
    '{"email": "artist@example.com", "website": "https://example.com"}'::jsonb,
    'Kathmandu',
    'Nepal',
    27.7040,
    85.3100,
    'Thamel, Kathmandu',
    2023
),
(
    'ART-002',
    'Unity in Diversity',
    'A colorful mural representing Nepal cultural diversity.',
    'Local Street Artist',
    'An independent street artist interested in social and cultural expression.',
    'The mural illustrates the unity of different communities and traditions.',
    'Inspired by Nepal diverse ethnic groups and traditions.',
    'Promote unity, equality, and cultural understanding.',
    'Reflects the multicultural identity of Nepal.',
    '{"email": "artist2@example.com"}'::jsonb,
    'Lalitpur',
    'Nepal',
    27.6750,
    85.3240,
    'Jawalakhel, Lalitpur',
    2024
);


INSERT INTO media_asset (
    heritage_site_id,
    street_artwork_id,
    media_type,
    media_category,
    s3_key,
    caption,
    credit
)
VALUES
(
    (SELECT id FROM heritage_sites WHERE recognition_id = 'HER-001'),
    NULL,
    'image',
    'cover',
    'heritage/kathmandu-durbar-square/cover.jpg',
    'Main view of Kathmandu Durbar Square.',
    'Project Team'
),
(
    (SELECT id FROM heritage_sites WHERE recognition_id = 'HER-002'),
    NULL,
    'image',
    'gallery',
    'heritage/patan-durbar-square/gallery-01.jpg',
    'Traditional architecture of Patan Durbar Square.',
    'Project Team'
),
(
    (SELECT id FROM heritage_sites WHERE recognition_id = 'HER-003'),
    NULL,
    'image',
    'cover',
    'heritage/swayambhunath/cover.jpg',
    'View of Swayambhunath Stupa.',
    'Project Team'
),
(
    NULL,
    (SELECT id FROM street_artworks WHERE recognition_id = 'ART-001'),
    'image',
    'cover',
    'artworks/living-heritage/cover.jpg',
    'Living Heritage mural.',
    'Project Team'
),
(
    NULL,
    (SELECT id FROM street_artworks WHERE recognition_id = 'ART-002'),
    'image',
    'gallery',
    'artworks/unity-in-diversity/gallery-01.jpg',
    'Unity in Diversity mural.',
    'Project Team'
);

INSERT INTO users (
    cognito_sub,
    email,
    preferred_language
)
VALUES
(
    'test-cognito-user-001',
    'test@example.com',
    'en'
),
(
    'test-cognito-user-002',
    'test2@example.com',
    'ne'
);