# Step 1: Modify your models.py (add a field, change a field, etc.)

# Step 2: Generate the migration file
python manage.py makemigrations
# Migrations for 'customers':
#   customers/migrations/0001_initial.py
#     - Create model Customer

# Step 3: Review the generated migration file (always!)
cat customers/migrations/0001_initial.py

# Step 4: Apply the migration
python manage.py migrate
# Running migrations:
#   Applying customers.0001_initial... OK

# Step 5: Check status
python manage.py showmigrations customers
# customers
#  [X] 0001_initial
