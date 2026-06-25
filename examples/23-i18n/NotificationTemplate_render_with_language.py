class NotificationTemplate(BaseModel):
    body_en = models.TextField()
    body_es = models.TextField()

    def render(self, language: str = "en", **context) -> str:
        """Render the SMS body in the given language."""
        body = self.body_es if language == "es" else self.body_en
        return body.format(**context)

# Example template data (create via fixture or management command)
# type: "vehicle_ready"
# body_en: "Hi {customer_name}! Your {vehicle} is ready at {shop_name}."
# body_es: "Hola {customer_name}! Su {vehicle} esta listo en {shop_name}."

# Usage:
body = template.render(
    language=customer.preferred_language,
    customer_name=customer.first_name,
    vehicle=f"{vehicle.year} {vehicle.make}",
    shop_name=shop.name,
)
