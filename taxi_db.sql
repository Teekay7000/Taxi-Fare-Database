-- VAAL TAXI FARE DATABASE
-- Tracks taxi routes in the Sedibeng region, their current fares, and
-- a history of fare increases over time, along with where each fare
-- figure was sourced from.




-- LOCATIONS
-- Every place a taxi route can start or end (towns, suburbs, townships,
-- and a couple of well-known landmarks people use as pickup points).
CREATE TABLE locations (
    id          BIGSERIAL PRIMARY KEY,
    name        VARCHAR(255) NOT NULL UNIQUE,
    latitude    DECIMAL(9,6) NOT NULL,
    longitude   DECIMAL(9,6) NOT NULL,
    area_type   VARCHAR(50),
    created_at  TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_locations_name ON locations(name);



-- ASSOCIATIONS
-- The taxi associations that operate and set fares for routes.
CREATE TABLE associations (
    id              BIGSERIAL PRIMARY KEY,
    name            VARCHAR(255) NOT NULL UNIQUE,
    region          VARCHAR(100),
    contact_person  VARCHAR(255),
    contact_number  VARCHAR(100),
    email           VARCHAR(255),
    address         VARCHAR(255),
    created_at      TIMESTAMP DEFAULT NOW()
);



-- ROUTES
-- A route is a one-directional trip between two locations (origin and
-- destination are separate rows, so "A to B" and "B to A" are two
-- different routes since fares can differ by direction).
CREATE TABLE routes (
    id              BIGSERIAL PRIMARY KEY,
    origin_id       BIGINT NOT NULL REFERENCES locations(id),
    destination_id  BIGINT NOT NULL REFERENCES locations(id),
    association_id  BIGINT REFERENCES associations(id),
    distance_km     DECIMAL(10,2),
    is_active       BOOLEAN DEFAULT TRUE,
    created_at      TIMESTAMP DEFAULT NOW(),
    UNIQUE(origin_id, destination_id)
);

CREATE INDEX idx_routes_origin ON routes(origin_id);
CREATE INDEX idx_routes_destination ON routes(destination_id);



-- FARES
-- The current price list. Each route can have a fare per passenger
-- type (adult, child, etc.), and only one fare should be "current" at
-- a time for a given route + passenger type.
CREATE TABLE fares (
    id              BIGSERIAL PRIMARY KEY,
    route_id        BIGINT NOT NULL REFERENCES routes(id) ON DELETE CASCADE,
    passenger_type  VARCHAR(50) NOT NULL DEFAULT 'adult',
    amount          DECIMAL(10,2) NOT NULL,
    currency        CHAR(3) DEFAULT 'ZAR',
    effective_from  DATE NOT NULL,
    is_current      BOOLEAN DEFAULT TRUE,
    created_at      TIMESTAMP DEFAULT NOW(),
    UNIQUE(route_id, passenger_type, effective_from)
);


-- FARE HISTORY
-- A log of fare increases over time, so you can see what a route used
-- to cost, what it costs now, and by how much (and by what percentage)
-- it went up.
CREATE TABLE fare_history (
    id                    BIGSERIAL PRIMARY KEY,
    route_id              BIGINT NOT NULL REFERENCES routes(id) ON DELETE CASCADE,
    passenger_type        VARCHAR(50) NOT NULL DEFAULT 'adult',
    old_fare              DECIMAL(10,2),
    new_fare              DECIMAL(10,2) NOT NULL,
    increase_amount       DECIMAL(10,2),
    increase_percentage   DECIMAL(5,2),
    effective_date        DATE NOT NULL,
    notes                 TEXT,
    created_at            TIMESTAMP DEFAULT NOW(),
    UNIQUE(route_id, passenger_type, effective_date)
);

CREATE INDEX idx_fare_route ON fare_history(route_id);
CREATE INDEX idx_fare_effective_date ON fare_history(effective_date);
CREATE INDEX idx_fare_route_date ON fare_history(route_id, effective_date DESC);



-- DATA SOURCES
-- Where a fare figure came from (a notice, a driver, a news article,
-- etc.) and how much that source can be trusted.
CREATE TABLE data_sources (
    id                  BIGSERIAL PRIMARY KEY,
    name                VARCHAR(255),
    source_type         VARCHAR(50),
    reliability_score   INT CHECK (reliability_score BETWEEN 1 AND 5),
    contact             VARCHAR(255),
    notes               TEXT,
    created_at          TIMESTAMP DEFAULT NOW()
);



-- FARE HISTORY <-> SOURCES
-- Links each fare-history entry to the source(s) that back it up, so a
-- single fare change can cite more than one source if needed.
CREATE TABLE fare_history_sources (
    id               BIGSERIAL PRIMARY KEY,
    fare_history_id  BIGINT REFERENCES fare_history(id) ON DELETE CASCADE,
    source_id        BIGINT REFERENCES data_sources(id) ON DELETE CASCADE
);


-- CURRENT FARES VIEW
-- A ready-made view for "what does it cost to get from A to B right
-- now", with the association name attached for convenience.
CREATE VIEW v_route_fares AS
SELECT
    o.name           AS origin,
    d.name           AS destination,
    f.amount         AS fare,
    f.currency       AS currency,
    f.effective_from AS effective_from,
    a.name           AS association
FROM fares f
JOIN routes r         ON r.id = f.route_id
JOIN locations o       ON o.id = r.origin_id
JOIN locations d       ON d.id = r.destination_id
LEFT JOIN associations a ON a.id = r.association_id
WHERE f.is_current = TRUE;


-- The association operating in this area.
INSERT INTO associations (name, region, contact_person, contact_number, email, address)
VALUES (
    'Orange Vaal Taxi Association',
    'Sedibeng',
    'Mr. K.O. Swelindaba',
    '067 818 3202 / 064 502 5249',
    'santacosedibeng@gmail.com',
    'Moshoeshoe Street, Sebokeng 1923'
);

-- All the pickup/drop-off points used by these routes.
-- (Bedworth Park's coordinates are an approximate placement near
-- Vereeniging/Duncanville — swap in the exact figure if you have it.)
INSERT INTO locations (name, area_type, latitude, longitude) VALUES
('Vereeniging',    'town',     -26.673611, 27.931944),
('Three Rivers',   'suburb',   -26.6545, 27.9580),
('Duncanville',    'suburb',   -26.6800, 27.9100),
('Sharpeville',    'township', -26.6986, 27.8744),
('Powerville',     'suburb',   -26.6900, 27.9000),
('Evaton',         'township', -26.5300, 27.8500),
('Sebokeng',       'township', -26.5594, 27.8429),
('Ext 11',         'township', -26.5400, 27.8600),
('Small Farm',     'township', -26.5500, 27.8700),
('Steelpark',      'suburb',   -26.6600, 27.9100),
('Leeuhof Prison', 'prison',   -26.6700, 27.9200),
('Springbok',      'suburb',   -26.6650, 27.9150),
('Swimming Pool',  'landmark', -26.6680, 27.9180),
('R59 Brigade',    'suburb',   -26.6550, 27.9500),
('Unitas Park',    'suburb',   -26.6620, 27.9300),
('Bedworth Park',  'suburb',   -26.6450, 27.9350)
ON CONFLICT (name) DO NOTHING;

-- The notice these fare figures are sourced from.
INSERT INTO data_sources (name, source_type, reliability_score, contact, notes)
VALUES (
    'SANTACO Sedibeng Region - Orange Vaal Taxi Association Official Notice',
    'official_notice',
    5,
    '067 818 3202 / 064 502 5249',
    'Official fare increase notice effective 1 May 2026'
);

-- All routes, in both directions where taxis run both ways.
INSERT INTO routes (origin_id, destination_id, association_id, distance_km)
SELECT o.id, d.id, 1, NULL
FROM (VALUES
    -- Routes into Vereeniging / Three Rivers / Duncanville from the townships
    ('Evaton',         'Vereeniging'),
    ('Sebokeng',       'Vereeniging'),
    ('Ext 11',         'Vereeniging'),
    ('Ext 11',         'Three Rivers'),
    ('Evaton',         'Three Rivers'),
    ('Sebokeng',       'Duncanville'),
    ('Evaton',         'Sharpeville'),
    ('Evaton',         'Bedworth Park'),
    ('Ext 11',         'Bedworth Park'),
    ('Ext 11',         'Duncanville'),
    ('Small Farm',     'Vereeniging'),
    ('Steelpark',      'Vereeniging'),
    ('Leeuhof Prison', 'Vereeniging'),
    ('Springbok',      'Vereeniging'),
    ('Swimming Pool',  'Vereeniging'),
    ('R59 Brigade',    'Three Rivers'),
    ('Unitas Park',    'Vereeniging'),
    -- Same routes running the other way
    ('Vereeniging',    'Evaton'),
    ('Vereeniging',    'Sebokeng'),
    ('Vereeniging',    'Ext 11'),
    ('Three Rivers',   'Ext 11'),
    ('Three Rivers',   'Evaton'),
    ('Bedworth Park',  'Ext 11'),
    ('Bedworth Park',  'Evaton'),
    ('Duncanville',    'Sebokeng'),
    ('Sharpeville',    'Evaton'),
    ('Powerville',     'Evaton'),
    ('Powerville',     'Ext 11'),
    ('Duncanville',    'Ext 11'),
    ('Vereeniging',    'Small Farm'),
    ('Vereeniging',    'Steelpark'),
    ('Vereeniging',    'Leeuhof Prison'),
    ('Vereeniging',    'Springbok'),
    ('Vereeniging',    'Swimming Pool'),
    ('Three Rivers',   'R59 Brigade'),
    ('Vereeniging',    'Unitas Park')
) AS pairs(origin_name, destination_name)
JOIN locations o ON o.name = pairs.origin_name
JOIN locations d ON d.name = pairs.destination_name
ON CONFLICT (origin_id, destination_id) DO NOTHING;

-- Current adult fares, effective 1 May 2026.
-- Bedworth Park routes stay at R18 — the notice doesn't show an
-- increase for them, so they're unchanged from before.
INSERT INTO fares (route_id, passenger_type, amount, currency, effective_from, is_current)
SELECT r.id, 'adult', f.amount, 'ZAR', '2026-05-01', TRUE
FROM (VALUES
    ('Evaton',         'Vereeniging',   25.00),
    ('Sebokeng',       'Vereeniging',   25.00),
    ('Ext 11',         'Vereeniging',   25.00),
    ('Ext 11',         'Three Rivers',  25.00),
    ('Evaton',         'Three Rivers',  25.00),
    ('Sebokeng',       'Duncanville',   25.00),
    ('Evaton',         'Sharpeville',   25.00),
    ('Evaton',         'Bedworth Park', 18.00),
    ('Ext 11',         'Bedworth Park', 18.00),
    ('Ext 11',         'Duncanville',   25.00),
    ('Small Farm',     'Vereeniging',   25.00),
    ('Steelpark',      'Vereeniging',   20.00),
    ('Leeuhof Prison', 'Vereeniging',   15.00),
    ('Springbok',      'Vereeniging',   20.00),
    ('Swimming Pool',  'Vereeniging',   15.00),
    ('R59 Brigade',    'Three Rivers',  20.00),
    ('Unitas Park',    'Vereeniging',   23.00),
    -- Return trips cost the same as the outbound trip
    ('Vereeniging',    'Evaton',        25.00),
    ('Vereeniging',    'Sebokeng',      25.00),
    ('Vereeniging',    'Ext 11',        25.00),
    ('Three Rivers',   'Ext 11',        25.00),
    ('Three Rivers',   'Evaton',        25.00),
    ('Bedworth Park',  'Ext 11',        18.00),
    ('Bedworth Park',  'Evaton',        18.00),
    ('Duncanville',    'Sebokeng',      25.00),
    ('Sharpeville',    'Evaton',        25.00),
    ('Vereeniging',    'Small Farm',    25.00),
    ('Vereeniging',    'Steelpark',     20.00),
    ('Vereeniging',    'Leeuhof Prison',15.00),
    ('Vereeniging',    'Springbok',     20.00),
    ('Vereeniging',    'Swimming Pool', 15.00),
    ('Three Rivers',   'R59 Brigade',   20.00),
    ('Vereeniging',    'Unitas Park',   23.00)
) AS f(origin_name, destination_name, amount)
JOIN locations o ON o.name = f.origin_name
JOIN locations d ON d.name = f.destination_name
JOIN routes r ON r.origin_id = o.id AND r.destination_id = d.id
ON CONFLICT (route_id, passenger_type, effective_from) DO NOTHING;

-- What each fare used to be before the 1 May 2026 increase.
-- Bedworth Park isn't listed here since its fare didn't change.
INSERT INTO fare_history (route_id, passenger_type, old_fare, new_fare, increase_amount, increase_percentage, effective_date, notes)
SELECT r.id, 'adult', f.old_fare, f.new_fare,
       (f.new_fare - f.old_fare),
       ROUND(((f.new_fare - f.old_fare) / f.old_fare) * 100, 2),
       '2026-05-01',
       'SANTACO Sedibeng Region official fare increase notice'
FROM (VALUES
    ('Evaton',         'Vereeniging',   20.00, 25.00),
    ('Sebokeng',       'Vereeniging',   20.00, 25.00),
    ('Ext 11',         'Vereeniging',   20.00, 25.00),
    ('Ext 11',         'Three Rivers',  20.00, 25.00),
    ('Evaton',         'Three Rivers',  20.00, 25.00),
    ('Sebokeng',       'Duncanville',   20.00, 25.00),
    ('Evaton',         'Sharpeville',   20.00, 25.00),
    ('Ext 11',         'Duncanville',   20.00, 25.00),
    ('Small Farm',     'Vereeniging',   20.00, 25.00),
    ('Steelpark',      'Vereeniging',   15.00, 20.00),
    ('Leeuhof Prison', 'Vereeniging',   10.00, 15.00),
    ('Springbok',      'Vereeniging',   10.00, 20.00),
    ('Swimming Pool',  'Vereeniging',   10.00, 15.00),
    ('R59 Brigade',    'Three Rivers',  15.00, 20.00),
    ('Unitas Park',    'Vereeniging',   18.00, 23.00)
) AS f(origin_name, destination_name, old_fare, new_fare)
JOIN locations o ON o.name = f.origin_name
JOIN locations d ON d.name = f.destination_name
JOIN routes r ON r.origin_id = o.id AND r.destination_id = d.id
ON CONFLICT (route_id, passenger_type, effective_date) DO NOTHING;

-- Tie every fare change back to the notice that announced it.
INSERT INTO fare_history_sources (fare_history_id, source_id)
SELECT fh.id, 1
FROM fare_history fh
ON CONFLICT DO NOTHING;



SELECT origin, destination, fare, currency, effective_from, association
FROM v_route_fares
ORDER BY origin, destination;
