# 1. Clone the repo
git clone https://github.com/yourorg/mechwash.git && cd mechwash

# 2. Create .env from template
cp .env.example .env
# Edit .env with your values (Stripe, Twilio keys)

# 3. Start services and run migrations
make build
make up
make migrate

# 4. Create a superuser
docker compose exec web python manage.py createsuperuser

# 5. Open http://localhost:8000
