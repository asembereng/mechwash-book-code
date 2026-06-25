CREATE TABLE raw_booking (
    id              SERIAL PRIMARY KEY,
    -- Customer details embedded
    customer_name   TEXT,
    customer_email  TEXT,
    customer_phone  TEXT,
    -- Vehicle details embedded
    vehicle_vin     TEXT,
    vehicle_make    TEXT,
    vehicle_model   TEXT,
    vehicle_year    INTEGER,
    -- Repeating group: services (what happens at service #4?)
    service_1_name  TEXT,
    service_1_price NUMERIC,
    service_2_name  TEXT,
    service_2_price NUMERIC,
    service_3_name  TEXT,
    service_3_price NUMERIC,
    -- Shop context embedded
    shop_name       TEXT,
    tech_name       TEXT,
    booked_at       TIMESTAMPTZ
);
