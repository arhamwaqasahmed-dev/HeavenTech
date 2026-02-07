# 🌟 HEAVEN E-Commerce Website

A production-ready, full-featured e-commerce platform for home décor and technology products built with Python Flask.

## 📋 Project Overview

**HEAVEN** is a premium e-commerce website featuring:

- **Home Décor Products**: Wall art, lamps, artificial plants, and more
- **Technology Products**: PC components, gaming gear, and gadgets
- **User Authentication**: Secure login/registration for customers
- **Shopping Cart**: Session-based cart management
- **Admin Dashboard**: Complete product, user, and order management
- **Responsive Design**: Mobile-friendly interface
- **Pakistani Market Pricing**: All prices in PKR

### Key Features

✅ Modern, premium UI with smooth animations  
✅ Fully responsive mobile-friendly design  
✅ Guest user browsing and cart management  
✅ Secure user authentication system  
✅ Admin panel with complete CRUD operations  
✅ Product catalog with 40+ curated products  
✅ Shopping cart with session management  
✅ Order management system  
✅ Announcement system  
✅ Invoice generation  

## 🛠️ Technology Stack

- **Backend**: Python with Flask web framework
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: Jinja2 templates, HTML, CSS, JavaScript
- **Session Management**: Flask sessions for cart
- **Authentication**: Secure password hashing with Werkzeug

## 📂 Project Structure

```
Heaven/
├── app/
│   ├── __init__.py              # Flask app initialization
│   ├── models.py                # SQLAlchemy models
│   ├── routes/
│   │   ├── main.py              # Main website routes
│   │   └── auth.py              # Authentication routes
│   ├── admin/
│   │   ├── routes.py            # Admin panel routes
│   │   └── __init__.py
│   ├── templates/
│   │   ├── base.html            # Base template
│   │   ├── index.html           # Homepage
│   │   ├── cart.html            # Shopping cart
│   │   ├── checkout.html        # Checkout
│   │   ├── products.html        # Products listing
│   │   ├── login.html           # User login
│   │   ├── register.html        # User registration
│   │   ├── about.html           # About us
│   │   ├── contact.html         # Contact page
│   │   ├── admin_login.html     # Admin login
│   │   └── admin/
│   │       ├── base.html        # Admin base template
│   │       ├── dashboard.html
│   │       ├── users.html
│   │       ├── products.html
│   │       ├── orders.html
│   │       └── announcements.html
│   └── static/
│       ├── css/
│       │   └── style.css        # Main stylesheet
│       ├── js/
│       │   ├── main.js          # Frontend JavaScript
│       │   └── admin.js         # Admin JavaScript
│       └── images/              # Product images
├── config.py                    # Configuration settings
├── run.py                       # Application entry point
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## 🚀 Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone/Download Project

```bash
cd Heaven
```

### Step 2: Create Virtual Environment

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run Application

```bash
python run.py
```

The application will:
- Initialize the database
- Create an admin user
- Populate with 40 sample products
- Start the Flask development server

### Step 5: Access the Website

📍 **Homepage**: http://localhost:5000  
👤 **Admin Login**: http://localhost:5000/admin-login  

## 👥 Default Credentials

### Admin User
- **Username**: admin
- **Password**: admin123

### Test User
- **Username**: testuser
- **Password**: test123

## 🎯 Features Overview

### 🏠 Customer Features

#### Homepage
- Split-screen hero section (Home Décor & Technology)
- Featured product showcase
- Follow us section
- Active announcements banner
- Sticky navbar with cart badge

#### Product Browsing
- Full product catalog with filtering
- Product detail pages
- Stock availability display
- Related products section

#### Shopping Cart
- Add/remove items
- Update quantities
- Session-based persistence
- Live cart count update
- Subtotal and order summary

#### Checkout
- Customer information form
- Order placement
- Order confirmation page
- Invoice details

#### User Account
- Registration with validation
- Secure login system
- Guest checkout option
- User profile access

### 👨‍💼 Admin Features

#### Dashboard
- Total users, products, orders statistics
- Total revenue in PKR
- Recent orders list
- Quick action links

#### User Management
- View all users
- Deactivate/activate accounts
- Delete users
- User listing with details

#### Product Management
- Add new products
- Edit existing products
- Delete products
- Manage stock levels
- Control product visibility (active/hidden)
- Categorize products

#### Order Management
- View all orders
- View order details
- Change order status (Pending/Processing/Completed/Cancelled)
- Generate invoices
- Track customer information

#### Announcement Management
- Create announcements
- Edit announcements
- Delete announcements
- Set status (Active/Expired)
- Announcements display on homepage

## 💰 Pricing

All products are priced in **PKR (Pakistani Rupee)** with market-competitive rates:

- **Home Décor**: PKR 900 - PKR 6,500
- **Technology**: PKR 12,000 - PKR 450,000

## 📞 Contact Information

- **Phone**: 0324-800263
- **Address**: 560 E Block, Sabzazar
- **Email**: info@heaven.pk
- **Hours**: Monday-Friday: 9 AM - 6 PM, Saturday: 10 AM - 4 PM

## 🔒 Security Features

- Secure password hashing with Werkzeug
- Session-based authentication
- Admin access control
- CSRF protection
- SQL injection prevention (SQLAlchemy ORM)
- Cross-site scripting prevention

## 📱 Responsive Design

- **Mobile-first approach**
- Hamburger menu for mobile devices
- Responsive grid layouts
- Touch-friendly interface
- Tablet and desktop optimization

## 🎨 Design Features

- **Premium color scheme**: Gold and dark theme
- **Smooth animations**: Hover effects and transitions
- **Modern typography**: Professional fonts
- **Accessibility**: Semantic HTML and ARIA labels
- **Performance**: Optimized CSS and JavaScript

## 📦 Product Categories

### Home Décor (20 Products)
- Wall Décor
- Artificial Plants
- Lamps & Lighting
- Table Décor
- Calligraphy Art
- Wall Art

### Technology (20 Products)
- CPU (Intel, AMD)
- Motherboards
- RAM (DDR5)
- SSDs and HDDs
- Graphics Cards
- Power Supplies
- PC Cases
- Cooling Systems
- Monitors
- Keyboards
- Mice
- Headphones
- Webcams
- Speakers

## 🔧 Configuration

### Environment Variables

Edit `config.py` to customize:
- Database location
- Secret key
- Session timeout
- Debug mode

### Database

SQLite database is automatically created at:
```
Heaven/heaven.db
```

## 📊 Database Schema

### Tables
- **users**: Customer and admin accounts
- **products**: Product catalog with prices and stock
- **orders**: Customer orders with status
- **order_items**: Items in each order
- **announcements**: Site announcements

## 🚀 Production Deployment

For production deployment:

1. Set `DEBUG = False` in config.py
2. Use environment variables for sensitive data
3. Set a strong `SECRET_KEY`
4. Use a production-grade database (PostgreSQL)
5. Deploy with Gunicorn: `gunicorn -w 4 -b 0.0.0.0:5000 run:app`
6. Use reverse proxy (Nginx)
7. Enable HTTPS/SSL

## 📝 API Endpoints

### Frontend Routes
- `GET /` - Homepage
- `GET /products` - Product listing
- `GET /product/<id>` - Product detail
- `GET /cart` - View cart
- `POST /add-to-cart` - Add item to cart
- `GET /checkout` - Checkout page
- `GET /about` - About us
- `GET /contact` - Contact page
- `GET /login` - User login
- `GET /register` - User registration

### Admin Routes
- `GET /admin/` - Dashboard
- `GET /admin/users` - User management
- `GET /admin/products` - Product management
- `GET /admin/orders` - Order management
- `GET /admin/announcements` - Announcement management

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Change port in run.py or specify on command line
python run.py --port 5001
```

### Database Issues
```bash
# Delete existing database and restart
rm heaven.db
python run.py
```

### Missing Modules
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

## 📚 Learning Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [SQLAlchemy ORM](https://docs.sqlalchemy.org/)
- [Jinja2 Templates](https://jinja.palletsprojects.com/)

## 📄 License

This project is created for educational and commercial purposes.

## 👨‍💻 Development

### Running Tests
```bash
# Add your test suite here
python -m pytest
```

### Code Style
- PEP 8 compliant Python code
- Semantic HTML
- CSS Grid and Flexbox layout

## 🎉 Future Enhancements

- [ ] Payment gateway integration (Jazz Cash, Easypaisa)
- [ ] Email notifications
- [ ] Product reviews and ratings
- [ ] Wishlist feature
- [ ] Search functionality
- [ ] Product recommendations
- [ ] Email marketing
- [ ] Analytics dashboard
- [ ] Multi-currency support
- [ ] Shipping integration

## 📞 Support

For issues and support, contact:
- **Email**: info@heaven.pk
- **Phone**: 0324-800263

---

**Built with ❤️ for HEAVEN E-Commerce  
© 2026 HEAVEN. All rights reserved.**
