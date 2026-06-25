# Database migrations
python manage.py makemigrations     # detect model changes, generate migration files
python manage.py migrate            # apply pending migrations to the database
python manage.py showmigrations     # list all migrations and their status

# Development
python manage.py runserver          # start the development server
python manage.py shell              # Python REPL with Django configured
python manage.py dbshell            # SQL prompt connected to your database

# Static files
python manage.py collectstatic      # copy all static files to STATIC_ROOT (production)

# Testing
python manage.py test               # run tests (we'll use pytest instead)

# Inspection
python manage.py diffsettings       # show settings that differ from Django defaults
python manage.py check              # validate project configuration
