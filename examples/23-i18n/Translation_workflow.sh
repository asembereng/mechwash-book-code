# 1. Extract all marked strings into .po files
python manage.py makemessages -l es

# 2. Edit locale/es/LC_MESSAGES/django.po and fill in translations:
#    msgid "Work Orders"
#    msgstr "Ordenes de Trabajo"

# 3. Compile .po files into binary .mo files (what Django reads)
python manage.py compilemessages

# 4. Restart the dev server to pick up the new translations
make restart
