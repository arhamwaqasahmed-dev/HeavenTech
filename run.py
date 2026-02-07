#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
HEAVEN E-Commerce Application
Production-ready Flask application with full e-commerce features
"""

from app import create_app, db
from app.models import User, Product, Order, Announcement

app = create_app('development')

@app.shell_context_processor
def make_shell_context():
    """Provide application context for shell"""
    return {
        'db': db,
        'User': User,
        'Product': Product,
        'Order': Order,
        'Announcement': Announcement
    }

def init_database():
    """Initialize database with sample data"""
    with app.app_context():
        # Create tables
        db.create_all()
        
        # Check if data already exists
        if User.query.first():
            print("Database already populated!")
            return
        
        # Create admin user
        admin = User(
            username='admin',
            email='admin@heaven.pk',
            is_admin=True,
            is_active=True
        )
        admin.set_password('admin123')
        db.session.add(admin)
        
        # Create test user
        user = User(
            username='testuser',
            email='test@heaven.pk',
            is_admin=False,
            is_active=True
        )
        user.set_password('test123')
        db.session.add(user)
        
        # Home Décor Products
        home_products = [
            Product(name='Elegant Wall Clock', category='home', sub_category='Wall Décor', 
                   description='Modern wall clock with elegant design, perfect for living room', 
                   price=2500, stock=50, status='active'),
            Product(name='Wooden Wall Shelf', category='home', sub_category='Wall Décor', 
                   description='Premium wooden floating shelf for decoration and storage', 
                   price=3500, stock=40, status='active'),
            Product(name='Canvas Painting Set', category='home', sub_category='Wall Art', 
                   description='3-piece abstract canvas painting set for modern homes', 
                   price=5500, stock=30, status='active'),
            Product(name='Islamic Calligraphy Art', category='home', sub_category='Calligraphy Art', 
                   description='Beautiful Ali baba calligraphy art from Turkey', 
                   price=4500, stock=25, status='active'),
            Product(name='Green Plant Pot', category='home', sub_category='Artificial Plants', 
                   description='Large decorative pot with artificial green plant', 
                   price=1800, stock=60, status='active'),
            Product(name='Artificial Lavender Bundle', category='home', sub_category='Artificial Plants', 
                   description='Purple lavender flowers for home decoration', 
                   price=1200, stock=80, status='active'),
            Product(name='LED String Lights', category='home', sub_category='Lamps & Lighting', 
                   description='Warm white LED string lights for ambient lighting', 
                   price=1500, stock=100, status='active'),
            Product(name='Crystal Table Lamp', category='home', sub_category='Lamps & Lighting', 
                   description='Elegant crystal lamp with warm light for bedside table', 
                   price=4200, stock=35, status='active'),
            Product(name='Wooden Table Décor Set', category='home', sub_category='Table Décor', 
                   description='Set of wooden decorative items for office table', 
                   price=2800, stock=45, status='active'),
            Product(name='Gold Vase Set', category='home', sub_category='Table Décor', 
                   description='Three decorative gold vases for home styling', 
                   price=3200, stock=40, status='active'),
            Product(name='Mirror Wall Panel', category='home', sub_category='Wall Décor', 
                   description='Large decorative mirror panel for room enhancement', 
                   price=6500, stock=20, status='active'),
            Product(name='Ceramic Tile Art', category='home', sub_category='Wall Art', 
                   description='Hand-painted ceramic tiles for wall decoration', 
                   price=3800, stock=30, status='active'),
            Product(name='Fabric Wall Hanging', category='home', sub_category='Wall Décor', 
                   description='Traditional fabric wall hanging with ethnic patterns', 
                   price=2200, stock=50, status='active'),
            Product(name='Decorative Cushion', category='home', sub_category='Table Décor', 
                   description='Premium cushion with embroidered design for sofa', 
                   price=1800, stock=70, status='active'),
            Product(name='Photo Frame set', category='home', sub_category='Wall Décor', 
                   description='Set of 5 wooden photo frames for gallery wall', 
                   price=2500, stock=55, status='active'),
            Product(name='Wall Sticker Set', category='home', sub_category='Wall Art', 
                   description='Vinyl wall stickers with flower patterns', 
                   price=900, stock=120, status='active'),
            Product(name='Decorative Box Set', category='home', sub_category='Table Décor', 
                   description='Wooden decorative boxes for storage and styling', 
                   price=2000, stock=60, status='active'),
            Product(name='Table Runner', category='home', sub_category='Table Décor', 
                   description='Elegant table runner with gold embroidery', 
                   price=1600, stock=80, status='active'),
            Product(name='Wall Tapestry', category='home', sub_category='Wall Art', 
                   description='Large fabric tapestry with bohemian design', 
                   price=3500, stock=35, status='active'),
            Product(name='Lantern Candle Holder', category='home', sub_category='Lamps & Lighting', 
                   description='Moroccan style lantern perfect for room ambiance', 
                   price=2800, stock=45, status='active'),
        ]
        
        # Technology Products
        tech_products = [
            Product(name='Intel Core i9-13900K', category='tech', sub_category='CPU', 
                   description='High-performance intel processor for gaming and workstations', 
                   price=85000, stock=20, status='active'),
            Product(name='AMD Ryzen 9 7950X', category='tech', sub_category='CPU', 
                   description='Top-tier AMD processor with excellent multi-core performance', 
                   price=82000, stock=18, status='active'),
            Product(name='ASUS ROG Maximus Z790', category='tech', sub_category='Motherboard', 
                   description='Premium DDR5 motherboard for high-end builds', 
                   price=45000, stock=15, status='active'),
            Product(name='G.Skill Ripjaws DDR5 64GB', category='tech', sub_category='RAM', 
                   description='Ultra-fast DDR5 memory for extreme performance', 
                   price=35000, stock=30, status='active'),
            Product(name='Samsung 990 Pro NVMe 2TB', category='tech', sub_category='SSD', 
                   description='PCIe 4.0 NVMe SSD with incredible speed', 
                   price=28000, stock=40, status='active'),
            Product(name='Seagate Barracuda 4TB HDD', category='tech', sub_category='HDD', 
                   description='Large storage capacity hard drive for backups', 
                   price=12000, stock=50, status='active'),
            Product(name='RTX 4090 Graphics Card', category='tech', sub_category='GPU', 
                   description='Ultimate graphics card for 4K gaming and AI workloads', 
                   price=450000, stock=8, status='active'),
            Product(name='RTX 4080 Graphics Card', category='tech', sub_category='GPU', 
                   description='High-performance GPU for 4K gaming', 
                   price=280000, stock=12, status='active'),
            Product(name='Corsair RMx 1000W PSU', category='tech', sub_category='PSU', 
                   description='Modular 1000W power supply with 80+ Gold certification', 
                   price=32000, stock=25, status='active'),
            Product(name='Thermaltake Level 20HT Case', category='tech', sub_category='PC Case', 
                   description='Premium full-tower case for enthusiast builds', 
                   price=28000, stock=15, status='active'),
            Product(name='Noctua NH-D15 CPU Cooler', category='tech', sub_category='Cooling Fan', 
                   description='Award-winning dual-tower air cooler for high-end CPUs', 
                   price=12000, stock=35, status='active'),
            Product(name='LG 27" 4K Monitor', category='tech', sub_category='Monitor', 
                   description='Professional 4K IPS monitor with excellent color accuracy', 
                   price=65000, stock=20, status='active'),
            Product(name='ASUS ROG Swift 360Hz Monitor', category='tech', sub_category='Monitor', 
                   description='High refresh rate gaming monitor with 360Hz panel', 
                   price=95000, stock=10, status='active'),
            Product(name='Corsair K95 Platinum XT Keyboard', category='tech', sub_category='Keyboard', 
                   description='Mechanical gaming keyboard with customizable switches', 
                   price=35000, stock=25, status='active'),
            Product(name='Logitech MX Master 3S Mouse', category='tech', sub_category='Mouse', 
                   description='Premium wireless mouse for professionals', 
                   price=12000, stock=40, status='active'),
            Product(name='SteelSeries Arctis Pro Headphones', category='tech', sub_category='Headphones', 
                   description='Premium gaming headphone with pristine sound', 
                   price=28000, stock=30, status='active'),
            Product(name='Razer DeathAdder V3 Gaming Mouse', category='tech', sub_category='Mouse', 
                   description='Ultra lightweight gaming mouse for competitive FPS', 
                   price=18000, stock=35, status='active'),
            Product(name='Logitech Webcam Pro 4K', category='tech', sub_category='Webcam', 
                   description='Professional 4K webcam for streaming and video calls', 
                   price=22000, stock=20, status='active'),
            Product(name='Harman Kardon SoundSticks 4', category='tech', sub_category='Speakers', 
                   description='Premium desktop speakers with iconic design', 
                   price=18000, stock=25, status='active'),
            Product(name='Corsair ML Pro Fan Kit', category='tech', sub_category='Cooling Fan', 
                   description='High-performance RGB cooling fans for radiators', 
                   price=15000, stock=40, status='active'),
        ]
        
        # Add all products to database
        for product in home_products + tech_products:
            db.session.add(product)
        
        # Create sample announcement
        announcement = Announcement(
            title='Welcome to HEAVEN!',
            description='Discover the finest home décor and technology products curated just for you. Shop now and enjoy premium quality at competitive Pakistani market prices.',
            status='active'
        )
        db.session.add(announcement)
        
        # Commit all changes
        db.session.commit()
        
        print("✓ Database initialized successfully!")
        print("✓ Admin user created: admin / admin123")
        print("✓ Test user created: testuser / test123")
        print("✓ 40 products added (20 Home Décor + 20 Technology)")
        print("✓ Sample announcement created")

if __name__ == '__main__':
    # Initialize database
    init_database()
    
    # Run application
    print("\n🌟 Starting HEAVEN E-Commerce Application...")
    print("📍 Visit: http://localhost:5000")
    print("👤 Admin Panel: http://localhost:5000/admin-login")
    print("\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
