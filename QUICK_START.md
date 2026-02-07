# ⚡ HEAVEN E-Commerce - Quick Start Guide

## 🎯 5-Minute Setup

### Step 1: Install Python (if not already installed)
```bash
# Download from https://www.python.org/downloads/
# Choose Python 3.8+ and REMEMBER to check "Add Python to PATH"
```

### Step 2: Open Terminal/Command Prompt
Navigate to the project folder:
```bash
cd "C:\Users\Waqas\Desktop\Heaven"
# or on Mac: cd ~/Desktop/Heaven
```

### Step 3: Run Setup
```bash
# Windows - Double-click setup.bat
# Or manually run:
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python run.py

# Mac/Linux
# Or manually run:
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python run.py
```

### Step 4: Access Website
- Homepage: http://localhost:5000
- Admin: http://localhost:5000/admin-login

## 🔑 Login Credentials

```
Admin Panel:
  Username: admin
  Password: admin123

Test User:
  Username: testuser
  Password: test123
```

## 📱 Test Features

### As Customer:
1. Browse products at http://localhost:5000
2. Search/filter products
3. Add items to cart
4. Go to checkout
5. Place order
6. Register new account

### As Admin:
1. Login at http://localhost:5000/admin-login
2. View dashboard stats
3. Manage products (add/edit/delete)
4. Manage users
5. View orders
6. Update order status
7. Create announcements

## 📁 Key Files

| File | Purpose |
|------|---------|
| `run.py` | Main application entry point |
| `config.py` | App configuration settings |
| `app/__init__.py` | Flask app initialization |
| `app/models.py` | Database models |
| `app/routes/main.py` | Frontend routes |
| `app/routes/auth.py` | Authentication |
| `app/admin/routes.py` | Admin panel |
| `app/templates/` | HTML templates |
| `app/static/css/style.css` | Styling |
| `app/static/js/` | JavaScript |

## 🔧 Troubleshooting

### Port 5000 In Use
```bash
# Edit run.py last line:
# app.run(debug=True, host='0.0.0.0', port=5001)  # Change 5000 to 5001
```

### Module Not Found
```bash
pip install -r requirements.txt
```

### Database Error
```bash
# Delete database and restart
rm heaven.db
python run.py
```

### Python Not Found
```bash
# Use full path or ensure Python is in PATH
# Or use: python3 run.py
```

## 📊 Database

- **Location**: `heaven.db` (auto-created)
- **Type**: SQLite
- **Size**: < 1MB initially
- **Backup**: Copy `heaven.db` file

## 🎨 Customization

### Change Site Name
1. Edit `base.html` - Change "HEAVEN" to your brand
2. Edit `CSS` - Update color variables
3. Edit `README.md` - Update documentation

### Add More Products
1. Login to admin panel
2. Go to Products → Add Product
3. Fill in details and save

### Change Prices Currency
Edit `config.py` and templates to change from PKR

## 💻 System Requirements

- **OS**: Windows, Mac, or Linux
- **Python**: 3.8+
- **RAM**: 512MB minimum
- **Disk Space**: 500MB
- **Browser**: Any modern browser (Chrome, Firefox, Safari, Edge)

## 📈 Traffic Capacity

The development server handles:
- Single server: ~50 concurrent users
- For production: Use Gunicorn + Nginx

## 🔐 Security Checklist

- ✅ Change admin password before going live
- ✅ Use environment variables for secrets
- ✅ Enable HTTPS in production
- ✅ Set strong SECRET_KEY in config.py
- ✅ Regular database backups
- ✅ Monitor for suspicious activity

## 📦 What's Included

```
✅ 40 Pre-loaded Products
✅ Admin Dashboard
✅ User Management
✅ Order Management
✅ Product Management
✅ Announcements System
✅ Shopping Cart
✅ User Authentication
✅ Responsive Design
✅ Mobile App Ready
✅ Complete Documentation
✅ Sample Data
✅ Setup Scripts
```

## 🚀 Deployment Ready

This application is ready to deploy to:
- Heroku
- AWS
- Google Cloud
- Azure
- DigitalOcean
- Any Python-hosting

## 📚 Next Steps

1. ✅ Read INSTALLATION.md for detailed setup
2. ✅ Check FEATURES.md for all capabilities
3. ✅ Review ROUTES.md for API endpoints
4. ✅ Explore code in app directory
5. ✅ Customize for your business

## 🤝 Support

- GitHub Issues: Create detailed issues
- Email: info@heaven.pk
- Phone: 0324-800263
- Documentation: See README.md

## 📞 Contact Info Display

The website shows:
- **Phone**: 0324-800263
- **Address**: 560 E Block, Sabzazar
- **Email**: (from admin)
- **Hours**: Mon-Fri 9AM-6PM, Sat 10AM-4PM

## 💡 Pro Tips

1. **Admin Tips**:
   - Regularly backup database
   - Monitor order status
   - Keep product prices updated
   - Use announcements for promotions

2. **Customer Tips**:
   - Register for better experience
   - Check announcements for deals
   - Save favorite items in wishlist (future)
   - Use search for quick finding

3. **Developer Tips**:
   - Check console (F12) for JavaScript errors
   - Read code comments
   - Modify CSS easily in style.css
   - Use admin panel to test features

## ✨ Features Highlight

### Free Features
- Unlimited products
- Unlimited users
- Unlimited orders
- Complete admin panel
- Mobile responsive
- SEO optimized

### Coming Soon
- Payment gateway integration
- SMS notifications
- Email marketing
- Product reviews
- Wishlist system
- Advanced analytics

---

## 🎓 Learning Path

**Beginner**: Just run and explore  
**Intermediate**: Review code and modify  
**Advanced**: Add new features or integrate third-party services  

## ⚙️ Performance Tips

- Use modern browser
- Clear browser cache regularly
- Close unnecessary tabs
- Use wired internet when possible
- Keep Python updated

## 📖 Documentation Map

- **README.md**: Project overview
- **INSTALLATION.md**: Setup instructions
- **FEATURES.md**: Complete feature list
- **ROUTES.md**: API endpoints
- **QUICK_START.md**: This file
- **Code comments**: Inline documentation

---

**🌟 HEAVEN E-Commerce v1.0.0**

Ready to launch your e-commerce business!

**Questions?** Check documentation or contact info@heaven.pk

**Happy Selling! 🛍️**
