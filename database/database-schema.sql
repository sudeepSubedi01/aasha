-- Active: 1796143611327@@127.0.0.1@5432@cbr_heritage
-- database schema for CBR Heritage and Mural site

CREATE TABLE users (
    id                  UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    cognito_sub         VARCHAR(255) NOT NULL UNIQUE,   
    email               VARCHAR(255) NOT NULL UNIQUE,
    preferred_language  VARCHAR(5),                     
    created_at          TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at          TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE heritage_sites (
    id                      UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    recognition_id          VARCHAR(255) NOT NULL UNIQUE,  
    name                    VARCHAR NOT NULL,
    short_description       TEXT,
    historical_background   TEXT,
    cultural_significance   TEXT,
    architectural_overview  TEXT,
    visitor_information     TEXT,
    city                    VARCHAR,
    country                 VARCHAR,
    latitude                DECIMAL(9,6),
    longitude               DECIMAL(9,6),
    address                 VARCHAR,
    created_at              TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE street_artworks (
    id                    UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    recognition_id        VARCHAR(255) NOT NULL UNIQUE,    
    title                 VARCHAR NOT NULL,                
    short_description     TEXT,
    artist_name           VARCHAR,
    artist_bio            TEXT,
    story_behind_artwork  TEXT,
    inspiration           TEXT,
    intended_message      TEXT,
    cultural_context      TEXT,
    artist_contact        JSONB,                           
    city                  VARCHAR,
    country               VARCHAR,
    latitude              DECIMAL(9,6),
    longitude             DECIMAL(9,6),
    address               VARCHAR,
    created_year          INTEGER,
    created_at            TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE media_asset (
    id                  UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    heritage_site_id    UUID REFERENCES heritage_sites(id)  ON DELETE CASCADE,
    street_artwork_id   UUID REFERENCES street_artworks(id) ON DELETE CASCADE,
    media_type          VARCHAR NOT NULL,   
    media_category      VARCHAR,            
    s3_key              TEXT NOT NULL,      
    caption             TEXT,
    credit              TEXT,
    created_at          TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT media_one_parent CHECK (
    (heritage_site_id IS NOT NULL AND street_artwork_id IS NULL)
    OR
    (heritage_site_id IS NULL AND street_artwork_id IS NOT NULL)
)
);

CREATE INDEX idx_media_heritage_site  ON media_asset (heritage_site_id);
CREATE INDEX idx_media_street_artwork ON media_asset (street_artwork_id);