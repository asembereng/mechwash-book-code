# Makefile
.PHONY: up down build logs shell migrate makemigrations test

up:
	docker compose up

down:
	docker compose down

build:
	docker compose build

logs:
	docker compose logs -f web celery

shell:
	docker compose exec web python manage.py shell_plus

migrate:
	docker compose exec web python manage.py migrate

makemigrations:
	docker compose exec web python manage.py makemigrations

test:
	docker compose exec web pytest $(ARGS)

lint:
	docker compose exec web ruff check .

format:
	docker compose exec web ruff format .
