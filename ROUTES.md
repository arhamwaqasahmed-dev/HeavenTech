# 🗺️ HEAVEN E-Commerce - Complete Routes Map

## Frontend Routes (Customer)

### Home & Landing Pages
| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Homepage with hero section, products, and announcements |
| `/products` | GET | All products listing with filtering and search |
| `/products?category=home` | GET | Filter products by home décor category |
| `/products?category=tech` | GET | Filter products by technology category |
| `/product/<id>` | GET | Individual product details page |

### Shopping Cart
| Route | Method | Description |
|-------|--------|-------------|
| `/cart` | GET | View shopping cart |
| `/add-to-cart/<id>` | POST | Add product to cart (AJAX) |
| `/update-cart/<id>` | POST | Update product quantity (AJAX) |
| `/remove-from-cart/<id>` | POST | Remove item from cart (AJAX) |
| `/checkout` | GET | Checkout form page |
| `/checkout` | POST | Place order (AJAX) |
| `/order-confirmation/<id>` | GET | Order confirmation page |

### Authentication
| Route | Method | Description |
|-------|--------|-------------|
| `/login` | GET | User login page |
| `/login` | POST | Process user login |
| `/register` | GET | User registration page |
| `/register` | POST | Create new user account |
| `/logout` | GET | Logout current user |
| `/admin-login` | GET | Admin login page |
| `/admin-login` | POST | Process admin login |

### Information Pages
| Route | Method | Description |
|-------|--------|-------------|
| `/about` | GET | About HEAVEN page |
| `/contact` | GET | Contact form page |
| `/contact` | POST | Submit contact message |

---

## Admin Routes (Requires Login & Admin Role)

### Dashboard
| Route | Method | Description |
|-------|--------|-------------|
| `/admin/` | GET | Admin dashboard with statistics |

### User Management
| Route | Method | Description |
|-------|--------|-------------|
| `/admin/users` | GET | View all users list |
| `/admin/user/<id>/toggle` | POST | Enable/disable user account |
| `/admin/user/<id>/delete` | POST | Delete user account |

### Product Management
| Route | Method | Description |
|-------|--------|-------------|
| `/admin/products` | GET | View all products |
| `/admin/product/add` | GET | Add product form |
| `/admin/product/add` | POST | Create new product |
| `/admin/product/<id>/edit` | GET | Edit product form |
| `/admin/product/<id>/edit` | POST | Update product |
| `/admin/product/<id>/delete` | POST | Delete product |

### Order Management
| Route | Method | Description |
|-------|--------|-------------|
| `/admin/orders` | GET | View all orders |
| `/admin/order/<id>` | GET | View order details |
| `/admin/order/<id>/status` | POST | Update order status |
| `/admin/order/<id>/invoice` | GET | View/print order invoice |

### Announcement Management
| Route | Method | Description |
|-------|--------|-------------|
| `/admin/announcements` | GET | View all announcements |
| `/admin/announcement/add` | GET | Add announcement form |
| `/admin/announcement/add` | POST | Create announcement |
| `/admin/announcement/<id>/edit` | GET | Edit announcement form |
| `/admin/announcement/<id>/edit` | POST | Update announcement |
| `/admin/announcement/<id>/delete` | POST | Delete announcement |

---

## HTTP Methods

- **GET**: Retrieve/display data (safe, idempotent)
- **POST**: Modify data (create, update, delete)

## Route Parameters

- `<id>`: Numeric product, order, user, or announcement ID
- `category`: Filter category (home or tech)
- `search`: Search query string

## Middleware & Protection

### Session Management
- Cart persists in session
- Session timeout: 7 days
- Session storage: Flask filesystem

### Authentication
- User login with session
- Admin login with elevated permissions
- `@login_required` decorator protects routes
- `@admin_required` decorator for admin-only routes

### CSRF Protection
- Implemented through Werkzeug
- Secure password hashing with salt

---

## API Response Examples

### Add to Cart (AJAX)
```javascript
POST /add-to-cart/1
{"quantity": 1}

Response:
{"success": true, "cart_count": 5}
```

### Update Order Status (AJAX)
```javascript
POST /admin/order/1/status
{"status": "processing"}

Response:
{"success": true}
```

---

## Route Testing Checklist

### Frontend Routes
- [ ] Homepage loads with announcements
- [ ] Products filter by category
- [ ] Product detail page shows all info
- [ ] Can add items to cart
- [ ] Cart updates live
- [ ] Can update quantities
- [ ] Checkout form submits
- [ ] Order confirmation displays
- [ ] User registration works
- [ ] User login works
- [ ] About page loads
- [ ] Contact form submits

### Admin Routes
- [ ] Admin dashboard shows stats
- [ ] Can view all users
- [ ] Can activate/deactivate users
- [ ] Can view all products
- [ ] Can add new products
- [ ] Can edit products
- [ ] Can delete products
- [ ] Can view all orders
- [ ] Can update order status
- [ ] Can view invoices
- [ ] Can manage announcements

---

## Debugging Routes

### Check Active Routes
```python
# In Flask app context
for rule in app.url_map.iter_rules():
    print(f"{rule.rule} -> {rule.endpoint}")
```

### View Request Details
```python
# In route handlers
from flask import request
print(request.method, request.path, request.args)
```

---

## Security Notes

1. **Authentication**: All admin routes require login
2. **Authorization**: Admin routes check `is_admin` flag
3. **Session Security**: Production should use secure cookies
4. **Input Validation**: All forms validate input
5. **SQL Injection**: Protected by SQLAlchemy ORM
6. **XSS Protection**: Jinja2 auto-escapes output

---

## Performance Considerations

- Product queries filtered in database
- Session-based cart (no database queries per item)
- Static assets cached by browser
- Database indexes on common queries
- Pagination recommended for large product lists

---

## Future API Enhancements

- [ ] RESTful API endpoints (`/api/v1/`)
- [ ] JWT authentication for mobile apps
- [ ] GraphQL endpoint
- [ ] WebSocket for real-time notifications
- [ ] Rate limiting on API endpoints
- [ ] API documentation (Swagger/OpenAPI)

---

**Last Updated**: February 2026  
**Routes Total**: 40+  
**Admin Routes**: 20+  
**Customer Routes**: 15+
