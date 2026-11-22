users (id, cognito_sub, email, preferred language, created_at, updated_at)

heritage_sites (id, recognition_id, name, short_description, historical_background, cultural_significance, architectural_overview, visitor_information, city, country, latuitude, longitude, address, status, created_at)

street_artworks ( id, recognition_id, title, short_description, artist_name, artist_biography, artist_contact, story_behind_artwork, inspiration, intended_message, cultural_context, city, country, latuitude, longitude, address, created_year, status, created_at)

media_assets (id, heritage_site_id, artwork_id, media_type, media_category, s3_key, caption, credit, display_order, created_at)

