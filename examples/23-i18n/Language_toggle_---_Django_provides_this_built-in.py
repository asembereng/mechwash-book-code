# urls.py
from django.conf.urls.i18n import i18n_patterns
from django.views.i18n import set_language

urlpatterns = [
    # The built-in view that sets language preference in session
    path("i18n/", include("django.conf.urls.i18n")),
]
