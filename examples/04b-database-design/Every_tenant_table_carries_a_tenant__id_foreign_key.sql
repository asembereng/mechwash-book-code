CREATE TABLE customers (
    id          UUID PRIMARY KEY,
    tenant_id   UUID NOT NULL REFERENCES shops(id) ON DELETE CASCADE,
    first_name  TEXT NOT NULL,
    last_name   TEXT NOT NULL,
    email       TEXT,
    phone       TEXT,
    deleted_at  TIMESTAMPTZ   -- soft delete
);

-- Partial unique index: email must be unique *within* a shop
-- (two different shops can both have a customer named bob@example.com)
CREATE UNIQUE INDEX customers_email_tenant_uq
    ON customers (tenant_id, email)
    WHERE deleted_at IS NULL AND email IS NOT NULL;
