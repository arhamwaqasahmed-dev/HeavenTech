# 🚀 HEAVEN E-Commerce - Installation Guide

## Complete Step-by-Step Setup Instructions

### 1️⃣ Install Python

First, you need Python 3.8 or higher installed on your system.

#### Windows:
1. Visit https://www.python.org/downloads/
2. Download "Python 3.11" (or latest)
3. **IMPORTANT**: During installation, CHECK the box "Add Python to PATH"
4. Click "Install Now"
5. Verify installation:
   ```bash
   python --version
   ```

#### Mac:
```bash
# Using Homebrew
brew install python3

# Verify
python3 --version
```

#### Linux (Ubuntu/Debian):
```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip

# Verify
python3 --version
```

### 2️⃣ Navigate to Project Directory

```bash
cd "C:\Users\Waqas\Desktop\Heaven"
```

### 3️⃣ Create Virtual Environment

This creates an isolated Python environment for the project.

#### Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

#### Mac/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

After activation, you should see `(venv)` at the start of your terminal prompt.

### 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- Flask 2.3.3
- Flask-SQLAlchemy 3.0.5
- Flask-Login 0.6.2
- Werkzeug 2.3.7

### 5️⃣ Run the Application

```bash
python run.py
```

The script will:
- ✓ Initialize the database
- ✓ Create an admin user
- ✓ Populate with 40 sample products
- ✓ Start the Flask development server

### 6️⃣ Access the Website

Open your browser and navigate to:

- 🏠 **Homepage**: http://localhost:5000
- 🛍️ **Shop**: http://localhost:5000/products
- 📦 **Cart**: http://localhost:5000/cart
- 👤 **Login**: http://localhost:5000/login
- 📝 **Register**: http://localhost:5000/register
- 👨‍💼 **Admin Panel**: http://localhost:5000/admin-login
- ℹ️ **About**: http://localhost:5000/about
- 📞 **Contact**: http://localhost:5000/contact

## 🔑 Default Credentials

### Admin User
```
Username: admin
Password: admin123
```

### Test User
```
Username: testuser
Password: test123
```

## 📊 What Gets Created

When you run the application for the first time, it automatically creates:

1. **Database File**: `heaven.db` (SQLite database)
2. **Admin Account**: Full access to admin panel
3. **Test User Account**: For testing purchases
4. **40 Products**:
   - 20 Home Décor products (PKR 900 - 6,500)
   - 20 Technology products (PKR 12,000 - 450,000)
5. **Sample Announcement**: Welcome banner

## 🔧 Troubleshooting

### Issue: "python" command not found

**Solution**:
1. Make sure Python is installed
2. On Windows, reinstall and check "Add Python to PATH"
3. Use `python3` instead of `python` on Mac/Linux

### Issue: "ModuleNotFoundError"

**Solution**:
```bash
# Make sure virtual environment is activated
# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate

# Then install dependencies
pip install -r requirements.txt
```

### Issue: Port 5000 is already in use

**Solution**:
```bash
# Change the port in run.py line ~100:
# app.run(debug=True, host='0.0.0.0', port=5001)
```

### Issue: Database errors

**Solution**:
```bash
# Delete the existing database and restart
rm heaven.db
python run.py
```

## 📁 Project Structure

After setup, your directory should look like:

```
Heaven/
├── app/                           # Application package
│   ├── __init__.py
│   ├── models.py                  # Database models
│   ├── routes/                    # Web routes
│   │   ├── main.py                # Main pages
│   │   └── auth.py                # Login/Register
│   ├── admin/                     # Admin panel
│   │   └── routes.py
│   ├── templates/                 # HTML templates
│   │   └── (30+ template files)
│   └── static/                    # CSS, JS, Images
│       ├── css/style.css
│       ├── js/main.js
│       └── images/
├── heaven.db                      # SQLite database (created on first run)
├── config.py                      # Configuration
├── run.py                         # Main entry point
├── requirements.txt               # Dependencies
├── setup.bat                      # Windows setup script
├── setup.sh                       # Linux/Mac setup script
└── README.md                      # Documentation
```

## 🎯 Quick Start Commands

### One-Time Setup:
```bash
# Windows
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python run.py

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python run.py
```

### Subsequent Runs (After setup):
```bash
# Windows
venv\Scripts\activate
python run.py

# Mac/Linux
source venv/bin/activate
python run.py
```

## 🌐 Testing Features

### Test as Customer:
1. Go to http://localhost:5000
2. Browse products
3. Add items to cart
4. Click "Proceed to Checkout"
5. Fill in order details
6. Place order

### Test as Admin:
1. Go to http://localhost:5000/admin-login
2. Login with: admin / admin123
3. Explore dashboard and features:
   - View statistics
   - Manage products
   - Manage users
   - View orders
   - Create announcements

## 💡 Tips

- **Mobile Testing**: Use browser DevTools (F12) → Responsive Design Mode
- **Clear Cache**: Ctrl+Shift+R (Ctrl+Cmd+R on Mac)
- **Database Reset**: Delete `heaven.db` and restart
- **Check Logs**: Watch terminal for error messages
- **CSS Updates**: Refresh page (Ctrl+R)

## 🚀 Next Steps

Once installed and running:

1. ✅ Browse the homepage
2. ✅ Test product browsing and filtering
3. ✅ Test shopping cart functionality
4. ✅ Create a test purchase order
5. ✅ Login to admin panel
6. ✅ Add a new product
7. ✅ Create an announcement
8. ✅ Test mobile responsiveness

## 📞 Need Help?

- Check the README.md for detailed documentation
- Review browser console for JavaScript errors (F12)
- Check terminal for Flask errors
- Verify all dependencies are installed: `pip list`

## 🎉 Success!

You now have a fully functional production-ready e-commerce website!

```
🌟 HEAVEN E-Commerce Website
📧 Email: info@heaven.pk
📞 Phone: 0324-800263
📍 Address: 560 E Block, Sabzazar
```

**Happy Shopping! 🛍️**
