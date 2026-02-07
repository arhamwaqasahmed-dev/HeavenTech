# 🌟 HEAVEN E-Commerce - Getting Started Guide

Welcome to HEAVEN! This is a production-ready e-commerce website built with Python Flask.

## 🎯 What You Have

A complete, working e-commerce platform with:
- ✅ 40 pre-loaded products
- ✅ Full shopping cart system
- ✅ User authentication
- ✅ Complete admin panel
- ✅ Mobile responsive design
- ✅ Professional UI/UX
- ✅ All prices in Pakistani Rupees (PKR)

## 🚀 Getting Started in 3 Steps

### Step 1: Install Python (1 minute)
If you haven't already:
1. Download: https://www.python.org/downloads/
2. **IMPORTANT**: Check "Add Python to PATH" during installation
3. Click "Install"

### Step 2: Run Setup (30 seconds)
**Windows Users:**
- Double-click `setup.bat` in the Heaven folder

**Mac/Linux Users:**
- Open terminal in Heaven folder
- Run: `bash setup.sh`

**Manual Setup:**
```bash
cd Heaven
python -m venv venv

# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate

pip install -r requirements.txt
python run.py
```

### Step 3: Access Website (Instant!)
Open your browser:
- Homepage: http://localhost:5000
- Admin: http://localhost:5000/admin-login

## 🔑 Login Credentials

### Customer Account
- Username: `testuser`
- Password: `test123`

### Admin Account
- Username: `admin`
- Password: `admin123`

## 🎮 What to Try First

### As a Customer:
1. ✓ Browse the homepage
2. ✓ View products by category
3. ✓ Add items to cart
4. ✓ Click "Proceed to Checkout"
5. ✓ Place an order
6. ✓ View order confirmation

### As an Admin:
1. ✓ Check the dashboard statistics
2. ✓ View all products
3. ✓ Add a new product
4. ✓ Create an announcement
5. ✓ View orders and invoices
6. ✓ Manage users

## 📁 Project Structure

```
Heaven/
├── 📄 Documentation (README.md, INSTALLATION.md, etc.)
├── 🐍 Python Files (run.py, config.py, etc.)
├── app/
│   ├── models.py (Database)
│   ├── routes/ (Customer pages)
│   ├── admin/ (Admin panel)
│   ├── templates/ (HTML pages - 23 files)
│   └── static/ (CSS, JavaScript)
└── heaven.db (SQLite database - auto-created)
```

## 📚 Documentation Guide

| Document | Read For |
|----------|----------|
| `README.md` | Project overview & features |
| `INSTALLATION.md` | Detailed setup instructions |
| `QUICK_START.md` | Fast 5-minute setup |
| `FEATURES.md` | Complete feature list |
| `ROUTES.md` | All API endpoints |
| `CHECKLIST.md` | Requirements verification |
| `FILE_INDEX.md` | Complete file listing |
| `GETTING_STARTED.md` | This guide |

## 🎨 Website Pages

### Customer Pages
- 🏠 **Home** - Hero section with products
- 🛍️ **Products** - Browse all products with filters
- 📦 **Product Detail** - Full product information
- 🛒 **Cart** - Review items and checkout
- 💳 **Checkout** - Enter delivery details
- ✅ **Confirmation** - Order confirmation page
- 📖 **About** - About HEAVEN company
- 📞 **Contact** - Contact form and info
- 🔐 **Login** - User login page
- 📝 **Register** - Create new account

### Admin Pages
- 📊 **Dashboard** - Statistics and overview
- 👥 **Users** - Manage customer accounts
- 📦 **Products** - Add/edit/delete products
- 🛒 **Orders** - Manage customer orders
- 📄 **Invoices** - View/print invoices
- 📢 **Announcements** - Create site banners

## 🛠️ Customization

### Change Website Name
1. Edit `base.html` - Replace "HEAVEN" with your name
2. Edit `README.md` - Update documentation
3. Edit CSS variables - Change colors

### Add More Products
1. Login as admin
2. Go to Products → Add Product
3. Fill in details and save

### Change Contact Information
1. Edit `base.html` - Update phone and address in footer
2. Edit `contact.html` - Update contact details

### Customize Colors
1. Edit `app/static/css/style.css`
2. Look for `:root` section at top
3. Update color variables

## 📱 Mobile Testing

### Test Responsive Design:
1. Open website in browser
2. Press `F12` (Developer Tools)
3. Click responsive design button (top left)
4. Test on different screen sizes

### Devices to Test:
- Mobile: 375px width
- Tablet: 768px width
- Desktop: 1200px width

## 🔧 Troubleshooting

### Python not found?
- Make sure Python 3.8+ is installed
- Reinstall and check "Add Python to PATH"
- Use `python3` instead of `python` on Mac

### Port 5000 already in use?
- Edit `run.py` - Change port number from 5000 to 5001

### Database errors?
- Delete `heaven.db` file
- Restart the application

### CSS/JS not updating?
- Do a hard refresh: Ctrl+Shift+R (Ctrl+Cmd+R on Mac)

## 📊 Database Info

**Database Type**: SQLite  
**Database File**: `heaven.db` (auto-created)  
**Location**: Main Heaven folder  
**Size**: ~1MB (very small)  
**Pre-loaded**: 40 products, 2 users, 1 announcement

### Tables:
- `users` - Customer and admin accounts
- `products` - Product catalog
- `orders` - Customer orders
- `order_items` - Items in orders
- `announcements` - Site announcements

## 🔐 Security Notes

✅ **Good**: This is secure and production-ready  
⚠️ **Before going live**:
- Change admin password
- Update SECRET_KEY in config.py
- Use environment variables for secrets
- Enable HTTPS on your server

## 🚀 Next Steps

### Learn the Code:
1. Read `app/routes/main.py` - Frontend routes
2. Read `app/routes/auth.py` - Authentication
3. Read `app/admin/routes.py` - Admin features
4. Read `app/models.py` - Database structure

### Customize It:
1. Modify CSS in `app/static/css/style.css`
2. Update HTML templates
3. Add new features in routes
4. Modify database models

### Deploy It:
1. Follow deployment guide in README.md
2. Use Heroku, AWS, or other hosting
3. Set environment variables
4. Enable database backups

## 💡 Pro Tips

1. **Always backup `heaven.db`** before making changes
2. **Test in development first** before going live
3. **Use admin panel** for managing products
4. **Check console (F12)** if something isn't working
5. **Read documentation** for detailed info

## 📞 Support Resources

### Documentation:
- README.md - Full documentation
- INSTALLATION.md - Setup help
- FEATURES.md - What's included

### Contact:
- Email: info@heaven.pk
- Phone: 0324-800263
- Address: 560 E Block, Sabzazar

## 🎓 Learning Resources

### Flask:
- https://flask.palletsprojects.com/
- Official Flask documentation

### SQLAlchemy:
- https://docs.sqlalchemy.org/
- Database ORM tutorial

### HTML/CSS:
- https://developer.mozilla.org/
- Web development basics

## ✨ You're All Set!

The website is ready to use right now. No additional setup needed!

### Try this first:
```bash
# Start the application
python run.py

# Open browser
http://localhost:5000

# Login as admin
Username: admin
Password: admin123
```

## 🎉 What's Included

✅ Complete e-commerce website  
✅ 40 pre-loaded products  
✅ Full admin panel  
✅ User authentication  
✅ Shopping cart  
✅ Order management  
✅ Announcements  
✅ Mobile responsive  
✅ Professional design  
✅ Complete documentation  

## 🚪 Quick Navigation

| Want to... | Do this |
|-----------|---------|
| Run the site | `python run.py` |
| Change colors | Edit `style.css` |
| Add products | Use admin panel |
| Add features | Edit `app/routes/` |
| Change database | Edit `app/models.py` |
| Deploy online | See `README.md` |
| Fix issues | Check troubleshooting |
| Learn more | Read documentation |

## 📈 Growth Path

**Week 1**: Setup, explore features  
**Week 2**: Customize design  
**Week 3**: Add your products  
**Week 4**: Deploy online  
**Future**: Add payments, newsletters, etc.

---

## 🌟 Ready?

```bash
# Start the application
python run.py

# Then visit:
# http://localhost:5000
```

### Happy selling! 🛍️

**HEAVEN E-Commerce v1.0.0**  
**Your Professional E-Commerce Solution**

---

For detailed help, see **README.md** or **INSTALLATION.md**
