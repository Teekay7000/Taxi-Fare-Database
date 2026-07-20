CREATE TABLE locations (
id BIGSERIAL PRIMARY KEY,
name VARCHAR(255) NOT NULL UNIQUE,
latitude DECIMAL(9,6) NOT NULL,
longitude DECIMAL(9,6) NOT NULL,
area_type VARCHAR(50),
created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE routes (
id BIGSERIAL PRIMARY KEY,
origin_id BIGINT NOT NULL REFERENCES locations(id),
destination_id BIGINT NOT NULL REFERENCES locations(id),
distance_km DECIMAL(10,2),
is_active BOOLEAN DEFAULT TRUE,
created_at TIMESTAMP DEFAULT NOW(),
UNIQUE(origin_id, destination_id)
);

CREATE TABLE fare_history (
id BIGSERIAL PRIMARY KEY,
route_id BIGINT NOT NULL REFERENCES routes(id) ON DELETE CASCADE,
old_fare DECIMAL(10,2),
new_fare DECIMAL(10,2) NOT NULL,
increase_amount DECIMAL(10,2),
increase_percentage DECIMAL(5,2),
effective_date DATE NOT NULL,
created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE data_sources (
id BIGSERIAL PRIMARY KEY,
name VARCHAR(255),
source_type VARCHAR(50),
reliability_score INT CHECK (reliability_score BETWEEN 1 AND 5),
created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE fare_history_sources (
id BIGSERIAL PRIMARY KEY,
fare_history_id BIGINT REFERENCES fare_history(id) ON DELETE CASCADE,
source_id BIGINT REFERENCES data_sources(id) ON DELETE CASCADE
);

CREATE INDEX idx_locations_name ON locations(name);

CREATE INDEX idx_routes_origin ON routes(origin_id);

CREATE INDEX idx_routes_destination ON routes(destination_id);

CREATE INDEX idx_fare_route ON fare_history(route_id);

CREATE INDEX idx_fare_effective_date ON fare_history(effective_date);

CREATE INDEX idx_fare_route_date ON fare_history(route_id, effective_date DESC);


INSERT INTO associations (name, region, contact_person, contact_number, email, address)
VALUES (
    'Orange Vaal Taxi Association',
    'Sedibeng',
    'Mr. K.O. Swelindaba',
    '067 818 3202 / 064 502 5249',
    'santacosedibeng@gmail.com',
    'Moshoeshoe Street, Sebokeng 1923'
);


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
('Unitas Park',    'suburb',   -26.6620, 27.9300)
ON CONFLICT (name) DO NOTHING;

INSERT INTO data_sources (name, source_type, reliability_score, contact, notes)
VALUES (
    'SANTACO Sedibeng Region - Orange Vaal Taxi Association Official Notice',
    'official_notice',
    5,
    '067 818 3202 / 064 502 5249',
    'Official fare increase notice effective 1 May 2026'
);

INSERT INTO routes (origin_id, destination_id, association_id, distance_km)
SELECT o.id, d.id, 1, NULL
FROM (VALUES
    -- Forward routes from notice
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
    -- Reverse directions
    ('Vereeniging',    'Evaton'),
    ('Vereeniging',    'Sebokeng'),
    ('Vereeniging',    'Ext 11'),
    ('Bedworth Park',   'Ext 11'),
    ('Bedw',   'Evaton'),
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

INSERT INTO fares (route_id, passenger_type, amount, currency, effective_from, is_current)
SELECT r.id, 'adult', f.amount, 'ZAR', '2026-05-01', TRUE
FROM (VALUES
    ('Evaton',         'Vereeniging',  25.00),
    ('Sebokeng',       'Vereeniging',  25.00),
    ('Ext 11',         'Vereeniging',  25.00),
    ('Ext 11',         'Three Rivers', 25.00),
    ('Evaton',         'Three Rivers', 25.00),
    ('Sebokeng',       'Duncanville',  25.00),
    ('Evaton',         'Sharpeville',  25.00),
    ('Evaton',         'Bedworth Park',   25.00),
    ('Ext 11',         'Bedworth Park',   25.00),
    ('Ext 11',         'Duncanville',  25.00),
    ('Small Farm',     'Vereeniging',  25.00),
    ('Steelpark',      'Vereeniging',  20.00),
    ('Leeuhof Prison', 'Vereeniging',  15.00),
    ('Springbok',      'Vereeniging',  20.00),
    ('Swimming Pool',  'Vereeniging',  15.00),
    ('R59 Brigade',    'Three Rivers', 20.00),
    ('Unitas Park',    'Vereeniging',  23.00),
	('Bedworth Park',  'Vereeniging',  25.00   ),
    -- Reverse fares (same amount)
    ('Vereeniging',    'Evaton',       25.00),
    ('Vereeniging',    'Sebokeng',     25.00),
    ('Vereeniging',    'Ext 11',       25.00),
	('Vereeninging',   'Bedworth Park', 18.00),
    ('Three Rivers',   'Ext 11',       25.00),
    ('Three Rivers',   'Evaton',       25.00),
    ('Duncanville',    'Sebokeng',     25.00),
    ('Sharpeville',    'Evaton',       25.00),
    ('Bedworth Park',     'Evaton',       25.00),
    ('Bedworth Park',     'Ext 11',       25.00),
    ('Duncanville',    'Ext 11',       25.00),
    ('Vereeniging',    'Small Farm',   25.00),
    ('Vereeniging',    'Steelpark',    20.00),
    ('Vereeniging',    'Leeuhof Prison', 15.00),
    ('Vereeniging',    'Springbok',    20.00),
    ('Vereeniging',    'Swimming Pool', 15.00),
    ('Three Rivers',   'R59 Brigade',  20.00),
    ('Vereeniging',    'Unitas Park',  23.00)
) AS f(origin_name, destination_name, amount)
JOIN locations o ON o.name = f.origin_name
JOIN locations d ON d.name = f.destination_name
JOIN routes r ON r.origin_id = o.id AND r.destination_id = d.id
ON CONFLICT (route_id, passenger_type, effective_from) DO NOTHING;

INSERT INTO fare_history (route_id, passenger_type, old_fare, new_fare, increase_amount, increase_percentage, effective_date, notes)
SELECT r.id, 'adult', f.old_fare, f.new_fare,
       (f.new_fare - f.old_fare),
       ROUND(((f.new_fare - f.old_fare) / f.old_fare) * 100, 2),
       '2026-05-01',
       'SANTACO Sedibeng Region official fare increase notice'
FROM (VALUES
    ('Evaton',         'Vereeniging',  20.00, 25.00),
    ('Sebokeng',       'Vereeniging',  20.00, 25.00),
    ('Ext 11',         'Vereeniging',  20.00, 25.00),
    ('Ext 11',         'Three Rivers', 20.00, 25.00),
    ('Evaton',         'Three Rivers', 20.00, 25.00),
    ('Sebokeng',       'Duncanville',  20.00, 25.00),
    ('Evaton',         'Sharpeville',  20.00, 25.00),
    ('Evaton',         'Bedworth Park',   18.00, 18.00),
    ('Ext 11',         'Bedworth Park',   18.00, 18.00),
	('Vereeniging',    'Bedworth Park',    18.00, 18.00),
    ('Ext 11',         'Duncanville',  20.00, 25.00),
    ('Small Farm',     'Vereeniging',  20.00, 25.00),
    ('Steelpark',      'Vereeniging',  15.00, 20.00),
    ('Leeuhof Prison', 'Vereeniging',  10.00, 15.00),
    ('Springbok',      'Vereeniging',  10.00, 20.00),
    ('Swimming Pool',  'Vereeniging',  10.00, 15.00),
    ('R59 Brigade',    'Three Rivers', 15.00, 20.00),
    ('Unitas Park',    'Vereeniging',  18.00, 23.00)
) AS f(origin_name, destination_name, old_fare, new_fare)
JOIN locations o ON o.name = f.origin_name
JOIN locations d ON d.name = f.destination_name
JOIN routes r ON r.origin_id = o.id AND r.destination_id = d.id
ON CONFLICT (route_id, passenger_type, effective_date) DO NOTHING;

INSERT INTO fare_history_sources (fare_history_id, source_id)
SELECT fh.id, 1
FROM fare_history fh
ON CONFLICT DO NOTHING;

SELECT origin, destination, fare, currency, effective_from, association
FROM v_route_fares
ORDER BY origin, destination;








