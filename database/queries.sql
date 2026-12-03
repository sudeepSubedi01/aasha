
-- 1. Display all heritage sites
SELECT *
FROM heritage_sites;


-- 2. Display all street artworks
SELECT *
FROM street_artworks;


-- 3. Display all users
SELECT *
FROM users;


-- 4. Display all media assets
SELECT *
FROM media_asset;


-- 5. Get heritage sites with their associated media
SELECT
    hs.id,
    hs.recognition_id,
    hs.name,
    hs.city,
    ma.media_type,
    ma.media_category,
    ma.s3_key
FROM heritage_sites hs
LEFT JOIN media_asset ma
    ON hs.id = ma.heritage_site_id;


-- 6. Get street artworks with their associated media
SELECT
    sa.id,
    sa.recognition_id,
    sa.title,
    sa.artist_name,
    sa.city,
    ma.media_type,
    ma.media_category,
    ma.s3_key
FROM street_artworks sa
LEFT JOIN media_asset ma
    ON sa.id = ma.street_artwork_id;


-- 7. Search heritage sites by city
SELECT *
FROM heritage_sites
WHERE city = 'Kathmandu';


-- 8. Search street artworks by city
SELECT *
FROM street_artworks
WHERE city = 'Lalitpur';


-- 9. Count heritage sites by city
SELECT
    city,
    COUNT(*) AS total_sites
FROM heritage_sites
GROUP BY city;


-- 10. Count street artworks by city
SELECT
    city,
    COUNT(*) AS total_artworks
FROM street_artworks
GROUP BY city;


-- 11. Count media assets for each heritage site
SELECT
    hs.name,
    COUNT(ma.id) AS total_media
FROM heritage_sites hs
LEFT JOIN media_asset ma
    ON hs.id = ma.heritage_site_id
GROUP BY hs.id, hs.name;


-- 12. Count media assets for each street artwork
SELECT
    sa.title,
    COUNT(ma.id) AS total_media
FROM street_artworks sa
LEFT JOIN media_asset ma
    ON sa.id = ma.street_artwork_id
GROUP BY sa.id, sa.title;


-- 13. Check all recognition IDs
SELECT recognition_id, name AS title, 'heritage_site' AS type
FROM heritage_sites

UNION ALL

SELECT recognition_id, title, 'street_artwork' AS type
FROM street_artworks;


-- 14. Check total records in all tables
SELECT 'heritage_sites' AS table_name, COUNT(*) AS total
FROM heritage_sites

UNION ALL

SELECT 'street_artworks', COUNT(*)
FROM street_artworks

UNION ALL

SELECT 'media_asset', COUNT(*)
FROM media_asset

UNION ALL

SELECT 'users', COUNT(*)
FROM users;


-- ==========================================
-- PHASE 2: DATABASE VALIDATION
-- ==========================================

-- 1. Check primary keys
SELECT
    tc.table_name,
    kcu.column_name,
    tc.constraint_name
FROM information_schema.table_constraints tc
JOIN information_schema.key_column_usage kcu
    ON tc.constraint_name = kcu.constraint_name
    AND tc.table_schema = kcu.table_schema
WHERE tc.constraint_type = 'PRIMARY KEY'
AND tc.table_schema = 'public'
ORDER BY tc.table_name;


-- 2. Check foreign keys
SELECT
    tc.table_name,
    kcu.column_name,
    ccu.table_name AS referenced_table,
    ccu.column_name AS referenced_column
FROM information_schema.table_constraints tc
JOIN information_schema.key_column_usage kcu
    ON tc.constraint_name = kcu.constraint_name
    AND tc.table_schema = kcu.table_schema
JOIN information_schema.constraint_column_usage ccu
    ON ccu.constraint_name = tc.constraint_name
    AND ccu.constraint_schema = tc.constraint_schema
WHERE tc.constraint_type = 'FOREIGN KEY'
AND tc.table_schema = 'public'
ORDER BY tc.table_name;



-- 3. Check duplicate heritage recognition IDs
SELECT recognition_id, COUNT(*)
FROM heritage_sites
GROUP BY recognition_id
HAVING COUNT(*) > 1;


-- 4. Check duplicate artwork recognition IDs
SELECT recognition_id, COUNT(*)
FROM street_artworks
GROUP BY recognition_id
HAVING COUNT(*) > 1;


-- 5. Check media referencing missing heritage sites
SELECT ma.*
FROM media_asset ma
LEFT JOIN heritage_sites hs
    ON ma.heritage_site_id = hs.id
WHERE ma.heritage_site_id IS NOT NULL
AND hs.id IS NULL;


-- 6. Check media referencing missing street artworks
SELECT ma.*
FROM media_asset ma
LEFT JOIN street_artworks sa
    ON ma.street_artwork_id = sa.id
WHERE ma.street_artwork_id IS NOT NULL
AND sa.id IS NULL;


-- 7. Inspect existing indexes
SELECT
    tablename,
    indexname,
    indexdef
FROM pg_indexes
WHERE schemaname = 'public'
ORDER BY tablename, indexname;

