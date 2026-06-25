class ServiceCategory(models.Model):
    name    = models.CharField(max_length=100)       # English
    name_es = models.CharField(max_length=100, blank=True)  # Spanish

    def get_name(self, language: str = "en") -> str:
        """Return the name in the requested language, fallback to English."""
        if language == "es" and self.name_es:
            return self.name_es
        return self.name

    def __str__(self):
        return self.name
