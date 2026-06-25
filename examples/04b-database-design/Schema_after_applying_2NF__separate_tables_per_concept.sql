-- Customers get their own table
CREATE TABLE customers (
    id    UUID PRIMARY KEY,
    name  TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    phone TEXT
);

-- Services get their own table
CREATE TABLE services (
    id    UUID PRIMARY KEY,
    name  TEXT NOT NULL,
    price NUMERIC(10,2) NOT NULL
);

-- Bookings reference customers (no embedded customer data)
CREATE TABLE bookings (
    id          UUID PRIMARY KEY,
    customer_id UUID NOT NULL REFERENCES customers(id),
    booked_at   TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- Junction records only the relationship + line-item data
CREATE TABLE booking_services (
    booking_id UUID NOT NULL REFERENCES bookings(id),
    service_id UUID NOT NULL REFERENCES services(id),
    qty        INTEGER NOT NULL DEFAULT 1,
    PRIMARY KEY (booking_id, service_id)
);
