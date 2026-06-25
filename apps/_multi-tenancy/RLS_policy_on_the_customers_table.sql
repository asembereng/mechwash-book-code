-- Run this once after creating the table.
-- This is added via a custom migration (operations=[migrations.RunSQL(...)]).

-- Enable RLS on the customers table
ALTER TABLE customers ENABLE ROW LEVEL SECURITY;

-- Create a policy: rows are only visible if tenant_id matches the session variable
CREATE POLICY tenant_isolation ON customers
  USING (tenant_id = current_setting('app.current_tenant')::uuid);

-- Create a restricted application role (not superuser)
CREATE ROLE mechwash_app LOGIN PASSWORD 'changeme';
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO mechwash_app;
