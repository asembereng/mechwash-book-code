# MechWash — Book Code Companion

Working code for every listing in  
**"Building MechWash: A Project-Based Guide to Full-Stack Web Development"**

---

## What is this?

The book walks you through building **MechWash**, a multi-tenant car-wash
management SaaS platform, from a blank Django project to a production-ready
application.  Every code listing in the book lives here, syntax-validated and
organised by chapter.

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.12 |
| Framework | Django 5.1 |
| Database | PostgreSQL 16 |
| Task queue | Celery 5 + Redis 7 |
| Real-time | Django Channels 4 (ASGI) |
| Payments | Stripe Connect |
| SMS | Twilio |
| CSS | Tailwind CSS 4.x |
| Frontend UX | HTMX 2.x |
| Deployment | Docker + Gunicorn/Daphne |

## Repository Layout

```
mechwash-book-code/
├── apps/                        # Django app code (chapters 10–18)
│   ├── accounts/                # Chapter 11 — Authentication
│   ├── bookings/                # Chapter 15 — Booking & Scheduling
│   ├── catalog/                 # Chapter 14 — Service Catalogue
│   ├── core/                    # Shared base models
│   ├── customers/               # Chapter 12 — Customers & Vehicles
│   ├── invoices/                # Chapter 17 — Payments (Stripe)
│   ├── notifications/           # Chapter 18 — SMS (Twilio)
│   ├── tenants/                 # Chapter 10 — Multi-tenancy
│   └── workorders/              # Chapter 16 — Work Orders
├── config/                      # Project settings (chapter 09)
│   └── settings/
├── examples/                    # Standalone chapter examples
│   ├── 02-dev-environment/
│   ├── 03-python-essentials/
│   ├── 04-web-fundamentals/
│   ├── 05-django-first-project/
│   ├── 06-models-and-database/
│   ├── 07-views-urls-templates/
│   ├── 08-forms-and-validation/
│   ├── 13-htmx/
│   ├── 19-celery/
│   ├── 20-channels/
│   ├── 21-tailwind/
│   ├── 22-pwa/
│   ├── 23-i18n/
│   ├── 24-testing/
│   ├── 25-deployment/
│   └── 26-monitoring/
├── templates/                   # Base HTML templates
├── requirements.txt
└── .gitignore
```

## Quick Start

```bash
# 1. Clone
git clone https://github.com/asembereng/mechwash-book-code.git
cd mechwash-book-code

# 2. Virtual environment
python3 -m venv .venv && source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Services (Docker)
docker compose up -d db redis

# 5. Configure env
cp .env.example .env   # edit as needed

# 6. Database
python manage.py migrate
python manage.py createsuperuser
```

## Chapter Index

| Chapter | Topic | Code location |
|---|---|---|
| 03 | Python Essentials | `examples/03-python-essentials/` |
| 04 | Web Fundamentals | `examples/04-web-fundamentals/` |
| 05 | First Django Project | `examples/05-django-first-project/` |
| 06 | Models & Database | `examples/06-models-and-database/` |
| 07 | Views, URLs, Templates | `examples/07-views-urls-templates/` |
| 08 | Forms & Validation | `examples/08-forms-and-validation/` |
| 09 | Project Bootstrap | `apps/_project-bootstrap/` |
| 10 | Multi-Tenancy | `apps/_multi-tenancy/` |
| 11 | Authentication | `apps/accounts/` |
| 12 | Customers & Vehicles | `apps/customers/` |
| 13 | HTMX | `examples/13-htmx/` |
| 14 | Service Catalogue | `apps/catalog/` |
| 15 | Booking & Scheduling | `apps/bookings/` |
| 16 | Work Orders | `apps/workorders/` |
| 17 | Payments — Stripe | `apps/invoices/` |
| 18 | SMS — Twilio | `apps/notifications/` |
| 19 | Celery Background Tasks | `examples/19-celery/` |
| 20 | Django Channels | `examples/20-channels/` |
| 21 | Tailwind CSS | `examples/21-tailwind/` |
| 22 | Progressive Web App | `examples/22-pwa/` |
| 23 | Internationalisation | `examples/23-i18n/` |
| 24 | Testing | `examples/24-testing/` |
| 25 | Deployment | `examples/25-deployment/` |
| 26 | Monitoring | `examples/26-monitoring/` |

---

All 201 code listings are syntax-validated. Happy building! 🚗
