"""Seed the catalog with starter categories and products.

Idempotent: safe to run on every deploy; existing rows (matched by slug)
are left untouched.
"""

from django.core.management.base import BaseCommand

from catalog.models import Category, Product

CATEGORIES = [
    ("Food & Sweets", "food-sweets", "cake"),
    ("Olive Oil & Soap", "olive-oil-soap", "leaf"),
    ("Textiles & Clothing", "textiles-clothing", "shirt"),
    ("Handicrafts", "handicrafts", "hammer"),
    ("Home & Kitchen", "home-kitchen", "cooking-pot"),
    ("Electronics", "electronics", "cable"),
]

PRODUCTS = [
    ("food-sweets", "Aleppo Pistachio Baklava 1kg", "aleppo-pistachio-baklava-1kg", "Layered pistachio baklava from Aleppo, 1 kg box.", "24.00", 40),
    ("food-sweets", "Damascus Apricot Jam 450g", "damascus-apricot-jam-450g", "Traditional apricot jam (murrabba) in a 450 g glass jar.", "6.50", 120),
    ("food-sweets", "Syrian Coffee Blend 250g", "syrian-coffee-blend-250g", "Medium-roast coffee with cardamom, 250 g.", "5.00", 200),
    ("olive-oil-soap", "Aleppo Olive Oil 1L", "aleppo-olive-oil-1l", "First cold-press olive oil, 1 litre tin.", "14.00", 80),
    ("olive-oil-soap", "Aleppo Laurel Soap (pack of 3)", "aleppo-laurel-soap-3", "Traditional Aleppo soap with 20% laurel oil, 3 bars.", "9.00", 150),
    ("textiles-clothing", "Damascene Brocade Scarf", "damascene-brocade-scarf", "Hand-loomed brocade scarf with classic Damascene patterns.", "18.00", 35),
    ("textiles-clothing", "Aghabani Embroidered Tablecloth", "aghabani-tablecloth", "Aghabani embroidered cotton tablecloth, 150x150 cm.", "32.00", 20),
    ("handicrafts", "Mosaic Wooden Box", "mosaic-wooden-box", "Handcrafted walnut mosaic box with mother-of-pearl inlay.", "27.00", 25),
    ("handicrafts", "Copper Coffee Pot (Dallah)", "copper-coffee-pot", "Hand-hammered copper dallah, 400 ml.", "22.00", 30),
    ("home-kitchen", "Freekeh 1kg", "freekeh-1kg", "Roasted green wheat freekeh, 1 kg bag.", "4.50", 160),
    ("home-kitchen", "Seven-Spice Blend 200g", "seven-spice-blend-200g", "Damascene seven-spice blend, 200 g.", "3.50", 140),
    ("electronics", "LED Work Lamp 20W", "led-work-lamp-20w", "Rechargeable LED work lamp, 20 W, USB-C.", "16.00", 60),
]


class Command(BaseCommand):
    help = "Seed starter categories and products (idempotent)."

    def handle(self, *args, **options):
        created_c = created_p = 0
        cats = {}
        for name, slug, icon in CATEGORIES:
            cat, was_created = Category.objects.get_or_create(
                slug=slug, defaults={"name": name, "icon": icon}
            )
            cats[slug] = cat
            created_c += was_created
        for cat_slug, name, slug, desc, price, stock in PRODUCTS:
            _, was_created = Product.objects.get_or_create(
                slug=slug,
                defaults={
                    "category": cats[cat_slug],
                    "name": name,
                    "description": desc,
                    "price": price,
                    "stock_quantity": stock,
                },
            )
            created_p += was_created
        self.stdout.write(
            self.style.SUCCESS(
                f"Seed complete: {created_c} categories and {created_p} products created "
                f"(existing rows kept)."
            )
        )
