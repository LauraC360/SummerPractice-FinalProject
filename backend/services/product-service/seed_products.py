# seed_products.py
from app import db, app
from models import Product

# 20 diverse electronics products
products = [
    # Computers
    {"name": "Gaming Laptop", "description": "High-performance gaming laptop", "price": 1499.99, "stock": 15, "image_url": "https://summerpracticeapp-product-images.s3.eu-north-1.amazonaws.com/gaming-laptop.jpg"},
    {"name": "Ultrabook Laptop", "description": "Lightweight laptop for work", "price": 999.99, "stock": 20, "image_url": "https://summerpracticeapp-product-images.s3.eu-north-1.amazonaws.com/ultrabook-laptop.jpg"},
    {"name": "Desktop PC", "description": "Powerful desktop for gaming and productivity", "price": 1299.99, "stock": 10, "image_url": "https://summerpracticeapp-product-images.s3.eu-north-1.amazonaws.com/desktop-pc.jpg"},
    {"name": "Mechanical Keyboard", "description": "RGB mechanical keyboard", "price": 129.99, "stock": 50, "image_url": "https://summerpracticeapp-product-images.s3.eu-north-1.amazonaws.com/mechanical-keyboard.jpg"},
    {"name": "Gaming Mouse", "description": "High DPI gaming mouse", "price": 79.99, "stock": 60, "image_url": "https://summerpracticeapp-product-images.s3.eu-north-1.amazonaws.com/gaming-mouse.jpg"},

    # Phones
    {"name": "Smartphone X", "description": "Latest flagship smartphone", "price": 899.99, "stock": 25, "image_url": "https://summerpracticeapp-product-images.s3.eu-north-1.amazonaws.com/smartphone-x.jpg"},
    {"name": "Smartphone Y", "description": "Mid-range smartphone", "price": 499.99, "stock": 40, "image_url": "https://summerpracticeapp-product-images.s3.eu-north-1.amazonaws.com/smartphone-y.jpg"},
    {"name": "Phone Case", "description": "Durable protective case", "price": 29.99, "stock": 100, "image_url": "https://summerpracticeapp-product-images.s3.eu-north-1.amazonaws.com/phone-case.jpg"},
    {"name": "Wireless Charger", "description": "Fast wireless charging pad", "price": 39.99, "stock": 60, "image_url": "https://summerpracticeapp-product-images.s3.eu-north-1.amazonaws.com/wireless-charger.jpg"},
    {"name": "Bluetooth Earbuds", "description": "Noise-canceling wireless earbuds", "price": 129.99, "stock": 45, "image_url": "https://summerpracticeapp-product-images.s3.eu-north-1.amazonaws.com/bluetooth-earbuds.jpg"},

    # TVs
    {"name": "Smart TV 55\"", "description": "4K Ultra HD Smart TV", "price": 699.99, "stock": 12, "image_url": "https://summerpracticeapp-product-images.s3.eu-north-1.amazonaws.com/tv-55.jpg"},
    {"name": "OLED TV 65\"", "description": "High-end OLED 4K TV", "price": 1499.99, "stock": 8, "image_url": "https://summerpracticeapp-product-images.s3.eu-north-1.amazonaws.com/tv-65.jpg"},
    {"name": "Streaming Device", "description": "4K streaming media player", "price": 49.99, "stock": 50, "image_url": "https://summerpracticeapp-product-images.s3.eu-north-1.amazonaws.com/streaming-device.jpg"},
    {"name": "Soundbar", "description": "Wireless home theater soundbar", "price": 199.99, "stock": 30, "image_url": "https://summerpracticeapp-product-images.s3.eu-north-1.amazonaws.com/soundbar.jpg"},
    {"name": "Projector", "description": "1080p home theater projector", "price": 399.99, "stock": 10, "image_url": "https://summerpracticeapp-product-images.s3.eu-north-1.amazonaws.com/projector.jpg"},

    # Wearables
    {"name": "Smartwatch", "description": "Fitness tracking smartwatch", "price": 249.99, "stock": 25, "image_url": "https://summerpracticeapp-product-images.s3.eu-north-1.amazonaws.com/smartwatch.jpg"},
    {"name": "VR Headset", "description": "Immersive virtual reality headset", "price": 399.99, "stock": 15, "image_url": "https://summerpracticeapp-product-images.s3.eu-north-1.amazonaws.com/vr-headset.jpg"},
    {"name": "Wireless Fitness Tracker", "description": "Track your steps and heart rate", "price": 79.99, "stock": 50, "image_url": "https://summerpracticeapp-product-images.s3.eu-north-1.amazonaws.com/wireless-fitness-tracker.jpg"},
    {"name": "Smart Glasses", "description": "Wearable smart glasses with display", "price": 499.99, "stock": 5, "image_url": "https://summerpracticeapp-product-images.s3.eu-north-1.amazonaws.com/smart-glasses.jpg"},
    {"name": "Noise-Canceling Headphones", "description": "Over-ear headphones with ANC", "price": 199.99, "stock": 35, "image_url": "https://summerpracticeapp-product-images.s3.eu-north-1.amazonaws.com/noise-cancelling-headphones.jpg"},
]

with app.app_context():
    # Optional: clear existing products
    Product.query.delete()
    db.session.commit()

    for p in products:
        prod = Product(
            name=p["name"],
            description=p.get("description"),
            price=p["price"],
            stock=p.get("stock", 0),
            image_url=p.get("image_url")
        )
        db.session.add(prod)
    db.session.commit()

    print("Added 20 diverse electronic products with images")
