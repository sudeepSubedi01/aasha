-- Enable UUID generation
CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- =========================================================
-- Table: heritage_sites
-- Stores information about recognized cultural heritage sites
-- =========================================================

CREATE TABLE IF NOT EXISTS heritage_sites (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    recognition_id VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(255) NOT NULL,

    short_description TEXT,
    historical_background TEXT,
    cultural_significance TEXT,
    architectural_overview TEXT,
    visitor_information TEXT,

    city VARCHAR(100),
    country VARCHAR(100),

    latitude DECIMAL(10, 7),
    longitude DECIMAL(10, 7),

    address TEXT,

    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- =========================================================
-- Indexes
-- =========================================================

CREATE INDEX IF NOT EXISTS idx_heritage_sites_name
    ON heritage_sites(name);

CREATE INDEX IF NOT EXISTS idx_heritage_sites_city
    ON heritage_sites(city);

CREATE INDEX IF NOT EXISTS idx_heritage_sites_country
    ON heritage_sites(country);
