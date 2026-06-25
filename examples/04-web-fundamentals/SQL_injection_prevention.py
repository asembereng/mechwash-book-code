# DANGEROUS: concatenating user input into SQL
cursor.execute(f"SELECT * FROM customers WHERE phone = '{phone}'")

# SAFE: Django ORM always uses parameterised queries
Customer.objects.filter(phone=phone)   # never vulnerable to SQL injection

# SAFE: Raw SQL with parameters (if you must use raw SQL)
Customer.objects.raw("SELECT * FROM customers WHERE phone = %s", [phone])
