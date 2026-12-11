-- Active: 1796143611327@@127.0.0.1@5432@cbr_heritage
INSERT INTO heritage_sites (
    recognition_id, name, short_description, historical_background,
    cultural_significance, architectural_overview, visitor_information,
    city, country, latitude, longitude, address
)
VALUES
(
    'HER-004',
    'Krishna Mandir',
    'A three-storey stone temple dedicated to Lord Krishna, facing the old royal palace.',
    'King Siddhi Narasimha Malla built it in 1637. Tradition says he dreamt of Krishna and Radha standing in front of his palace and ordered a temple on that spot.',
    'It is the centre of Krishna Janmashtami celebrations in Patan. Its carved friezes tell scenes from the Mahabharata and Ramayana.',
    'Built entirely of stone in the Shikhara style, using the local Granthakuta form. It has 21 golden pinnacles. A Garuda statue on a pillar stands in front. Each floor has a different shrine: Krishna, Shiva, and Lokeshwar.',
    'Located on the western side of the square. The outside carvings can be seen freely during the day. Janmashtami is the best time to see it at its liveliest.',
    'Lalitpur', 'Nepal', 27.67361, 85.32500,
    'Patan Durbar Square, Mangal Bazaar, Lalitpur'
),
(
    'HER-005',
    'Bhimsen Mandir',
    'A three-storey temple known for its golden windows, dedicated to Bhimsen, the god of trade.',
    'Built by King Srinivasa Malla around 1680. Many sources date it to that year.',
    'The Newar community worships Bhimsen as the god of business and trade. Local traders still make offerings here.',
    'A brick pagoda-style temple with three connected golden windows on the upper floor. It stands at the northern end of the square, near the Vishwanath Temple.',
    'Tourists are not allowed inside the temple, and photography inside is not permitted. It is best viewed from the square.',
    'Lalitpur', 'Nepal', 27.6734, 85.3250,
    'Patan Durbar Square, Mangal Bazaar, Lalitpur'
),
(
    'HER-006',
    'Char Narayan Mandir (Jagannarayan)',
    'One of the oldest temples in the square, dedicated to Lord Vishnu as Narayan.',
    'Built in the 1560s (sources give 1563 to 1566), it is considered the oldest major temple in Patan Durbar Square. It collapsed in the 2015 earthquake and was rebuilt, with reconstruction completed around 2020.',
    'It honours Vishnu as Narayan, the creator of the universe, and is a key religious site in the square.',
    'A two-tiered pagoda-style temple guarded at the front by a pair of stone lions. It sits on a raised platform near the palace.',
    'Located in the middle of the square, west of the palace complex. Visible from outside.',
    'Lalitpur', 'Nepal', 27.6734, 85.3250,
    'Patan Durbar Square, Mangal Bazaar, Lalitpur'
),
(
    'HER-007',
    'Chyasin Dega (Chyasin Deval)',
    'An eight-sided Shikhara-style temple dedicated to Krishna, at the southern entrance of the square.',
    'Built in the early 18th century, around 1723. Sources credit either King Vishnu Malla or Queen Yogamati.',
    'It is one of the two Krishna temples in the square, the other being Krishna Mandir.',
    'Its octagonal plan is unusual. The name Chyasin refers to its eight sides. It is built in the Shikhara style and stands on a stepped base.',
    'It is the first temple visitors meet when entering from the south. It is easy to view from the outside.',
    'Lalitpur', 'Nepal', 27.6734, 85.3250,
    'Patan Durbar Square, Mangal Bazaar, Lalitpur'
),
(
    'HER-008',
    'Vishwanath Mandir',
    'A two-tiered pagoda temple dedicated to Lord Shiva, guarded by stone elephants.',
    'Built by King Siddhi Narasimha Malla, who reportedly built it after hearing that the Vishwanath Temple in Varanasi had been destroyed. Sources give 1627 or 1676 to 1678. It was repaired after the 2015 earthquake.',
    'It is Patan''s counterpart of the famous Vishwanath temple in Varanasi and an important Shiva shrine.',
    'A richly decorated two-tiered pagoda with carved struts. Two stone elephants flank the entrance and guard the temple.',
    'Located south of the Bhimsen Temple. Best viewed from outside, with the elephants visible at the entrance.',
    'Lalitpur', 'Nepal', 27.6734, 85.3250,
    'Patan Durbar Square, Mangal Bazaar, Lalitpur'
),
(
    'HER-009',
    'Hari Shankar Mandir',
    'A temple dedicated to Harihara (Shankar Narayan), the combined form of Lord Shiva and Lord Vishnu.',
    'Built in 1706. The temple collapsed completely in the 2015 earthquake and was rebuilt, with reconstruction completed in 2023.',
    'Its deity combines Shiva and Vishnu in one form, representing harmony between the two traditions.',
    'A multi-tiered pagoda-style temple with carved wooden struts and a tall, layered roof. It is regarded as one of the finest temples in Patan.',
    'Located on the left side of the square as you walk up from the south entrance, between Chyasin Dega and Vishwanath Mandir. Best viewed from outside.',
    'Lalitpur', 'Nepal', 27.6734, 85.3250,
    'Patan Durbar Square, Mangal Bazaar, Lalitpur'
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