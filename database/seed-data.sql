-- Stop execution if any command fails
\set ON_ERROR_STOP on

BEGIN;

-- Temporary staging table for CSV import
CREATE TEMP TABLE heritage_sites_import (
    recognition_id VARCHAR(255),
    name VARCHAR(255),
    short_description TEXT,
    historical_background TEXT,
    cultural_significance TEXT,
    architectural_overview TEXT,
    visitor_information TEXT,
    city VARCHAR(100),
    country VARCHAR(100),
    latitude DECIMAL(10, 7),
    longitude DECIMAL(10, 7),
    address TEXT
);

-- Import CSV
-- Run this script from the project root directory.
\copy heritage_sites_import (recognition_id, name, short_description, historical_background, cultural_significance, architectural_overview, visitor_information, city, country, latitude, longitude, address) FROM 'database/heritage_sites.csv' WITH (FORMAT CSV, HEADER TRUE, ENCODING 'UTF8');

-- Insert records into the main table.
-- Update existing records when recognition_id already exists.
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
SELECT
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
FROM heritage_sites_import

ON CONFLICT (recognition_id)
DO UPDATE SET
    name = EXCLUDED.name,
    short_description = EXCLUDED.short_description,
    historical_background = EXCLUDED.historical_background,
    cultural_significance = EXCLUDED.cultural_significance,
    architectural_overview = EXCLUDED.architectural_overview,
    visitor_information = EXCLUDED.visitor_information,
    city = EXCLUDED.city,
    country = EXCLUDED.country,
    latitude = EXCLUDED.latitude,
    longitude = EXCLUDED.longitude,
    address = EXCLUDED.address;

COMMIT;
