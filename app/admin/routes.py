from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify, current_app
from flask_login import login_required, current_user
from functools import wraps
from app.models import db, User, Product, Order, Announcement
from datetime import datetime
from werkzeug.utils import secure_filename
import os

admin_bp = Blueprint('admin', __name__)

def admin_required(f):
    """Decorator to require admin access"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            flash('Admin access required.', 'danger')
            return redirect(url_for('auth.admin_login'))
        return f(*args, **kwargs)
    return decorated_function

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']

def save_product_image(file):
    """Save uploaded image and return the file path"""
    if not file or file.filename == '':
        return None
    
    if not allowed_file(file.filename):
        flash('Invalid file type. Allowed types: png, jpg, jpeg, gif, webp', 'danger')
        return None
    
    # Create upload folder if it doesn't exist
    upload_folder = current_app.config['UPLOAD_FOLDER']
    os.makedirs(upload_folder, exist_ok=True)
    
    # Generate a secure filename with timestamp to avoid conflicts
    filename = secure_filename(file.filename)
    name, ext = os.path.splitext(filename)
    filename = f"{name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}{ext}"
    
    filepath = os.path.join(upload_folder, filename)
    file.save(filepath)
    
    # Return the web-accessible path
    return f'/static/images/products/{filename}'

@admin_bp.route('/')
@login_required
@admin_required
def dashboard():
    """Admin dashboard"""
    total_users = User.query.count()
    total_products = Product.query.count()
    total_orders = Order.query.count()
    total_revenue = db.session.query(db.func.sum(Order.total_amount)).scalar() or 0
    
    recent_orders = Order.query.order_by(Order.order_date.desc()).limit(10).all()
    
    return render_template('admin/dashboard.html',
                         total_users=total_users,
                         total_products=total_products,
                         total_orders=total_orders,
                         total_revenue=total_revenue,
                         recent_orders=recent_orders)

# USER MANAGEMENT
@admin_bp.route('/users')
@login_required
@admin_required
def users():
    """View all users"""
    users_list = User.query.filter_by(is_admin=False).all()
    return render_template('admin/users.html', users=users_list)


@admin_bp.route('/user/<int:user_id>/orders')
@login_required
@admin_required
def user_orders(user_id):
    """View orders for a specific user"""
    user = User.query.get_or_404(user_id)
    orders = Order.query.filter_by(user_id=user.id).order_by(Order.order_date.desc()).all()
    return render_template('admin/user_orders.html', user=user, orders=orders)

@admin_bp.route('/user/<int:user_id>/toggle', methods=['POST'])
@login_required
@admin_required
def toggle_user(user_id):
    """Activate/deactivate user"""
    user = User.query.get_or_404(user_id)
    user.is_active = not user.is_active
    db.session.commit()
    return jsonify({'success': True, 'is_active': user.is_active})

@admin_bp.route('/user/<int:user_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_user(user_id):
    """Delete user"""
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    return jsonify({'success': True})

# PRODUCT MANAGEMENT
@admin_bp.route('/products')
@login_required
@admin_required
def manage_products():
    """Manage products"""
    products = Product.query.all()
    return render_template('admin/products.html', products=products)

@admin_bp.route('/product/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_product():
    """Add product"""
    if request.method == 'POST':
        # Validate required fields
        if not request.form.get('name') or not request.form.get('category'):
            flash('Product name and category are required.', 'danger')
            return render_template('admin/add_product.html')
        
        # Get image from file upload
        image_path = '/static/images/placeholder.png'  # Default image
        if 'product_image' in request.files:
            file = request.files['product_image']
            if file and file.filename != '':
                saved_image = save_product_image(file)
                if saved_image:
                    image_path = saved_image
                else:
                    return render_template('admin/add_product.html')
        
        product = Product(
            name=request.form.get('name'),
            category=request.form.get('category'),
            sub_category=request.form.get('sub_category'),
            description=request.form.get('description'),
            price=float(request.form.get('price')),
            stock=int(request.form.get('stock')),
            status=request.form.get('status', 'active'),
            image=image_path
        )
        db.session.add(product)
        db.session.commit()
        flash('Product added successfully.', 'success')
        return redirect(url_for('admin.manage_products'))
    
    return render_template('admin/add_product.html')

@admin_bp.route('/product/<int:product_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_product(product_id):
    """Edit product"""
    product = Product.query.get_or_404(product_id)
    
    if request.method == 'POST':
        product.name = request.form.get('name')
        product.category = request.form.get('category')
        product.sub_category = request.form.get('sub_category')
        product.description = request.form.get('description')
        product.price = float(request.form.get('price'))
        product.stock = int(request.form.get('stock'))
        product.status = request.form.get('status')
        
        # Handle image upload if file is provided
        if 'product_image' in request.files:
            file = request.files['product_image']
            if file and file.filename != '':
                saved_image = save_product_image(file)
                if saved_image:
                    product.image = saved_image
                else:
                    return render_template('admin/edit_product.html', product=product)
        
        product.updated_at = datetime.utcnow()
        db.session.commit()
        flash('Product updated successfully.', 'success')
        return redirect(url_for('admin.manage_products'))
    
    return render_template('admin/edit_product.html', product=product)

@admin_bp.route('/product/<int:product_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_product(product_id):
    """Delete product"""
    product = Product.query.get_or_404(product_id)
    db.session.delete(product)
    db.session.commit()
    return jsonify({'success': True})

# ORDER MANAGEMENT
@admin_bp.route('/orders')
@login_required
@admin_required
def manage_orders():
    """Manage orders"""
    orders = Order.query.order_by(Order.order_date.desc()).all()
    return render_template('admin/orders.html', orders=orders)

@admin_bp.route('/order/<int:order_id>')
@login_required
@admin_required
def order_details(order_id):
    """View order details"""
    order = Order.query.get_or_404(order_id)
    return render_template('admin/order_details.html', order=order)

@admin_bp.route('/order/<int:order_id>/status', methods=['POST'])
@login_required
@admin_required
def update_order_status(order_id):
    """Update order status"""
    order = Order.query.get_or_404(order_id)
    status = request.json.get('status')
    order.status = status
    db.session.commit()
    return jsonify({'success': True})


@admin_bp.route('/order/<int:order_id>/add-payment', methods=['POST'])
@login_required
@admin_required
def add_payment(order_id):
    """Add a payment to an order"""
    order = Order.query.get_or_404(order_id)
    try:
        data = request.get_json() or {}
        amount = float(data.get('amount', 0))
    except (ValueError, TypeError):
        return jsonify({'success': False, 'message': 'Invalid amount'}), 400

    if amount <= 0:
        return jsonify({'success': False, 'message': 'Amount must be greater than zero'}), 400

    order.paid_amount = (order.paid_amount or 0.0) + amount
    # If fully paid, mark completed
    if order.paid_amount >= order.total_amount:
        order.status = 'completed'

    db.session.commit()
    return jsonify({'success': True, 'paid_amount': order.paid_amount, 'remaining': order.remaining_balance, 'status': order.status})

@admin_bp.route('/order/<int:order_id>/invoice')
@login_required
@admin_required
def order_invoice(order_id):
    """View order invoice"""
    order = Order.query.get_or_404(order_id)
    return render_template('admin/invoice.html', order=order)

# ANNOUNCEMENT MANAGEMENT
@admin_bp.route('/announcements')
@login_required
@admin_required
def manage_announcements():
    """Manage announcements"""
    announcements = Announcement.query.all()
    return render_template('admin/announcements.html', announcements=announcements)

@admin_bp.route('/announcement/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_announcement():
    """Add announcement"""
    if request.method == 'POST':
        announcement = Announcement(
            title=request.form.get('title'),
            description=request.form.get('description'),
            status=request.form.get('status', 'active'),
            publish_date=datetime.utcnow()
        )
        db.session.add(announcement)
        db.session.commit()
        flash('Announcement added successfully.', 'success')
        return redirect(url_for('admin.manage_announcements'))
    
    return render_template('admin/add_announcement.html')

@admin_bp.route('/announcement/<int:announcement_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_announcement(announcement_id):
    """Edit announcement"""
    announcement = Announcement.query.get_or_404(announcement_id)
    
    if request.method == 'POST':
        announcement.title = request.form.get('title')
        announcement.description = request.form.get('description')
        announcement.status = request.form.get('status')
        announcement.updated_at = datetime.utcnow()
        
        db.session.commit()
        flash('Announcement updated successfully.', 'success')
        return redirect(url_for('admin.manage_announcements'))
    
    return render_template('admin/edit_announcement.html', announcement=announcement)

@admin_bp.route('/announcement/<int:announcement_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_announcement(announcement_id):
    """Delete announcement"""
    announcement = Announcement.query.get_or_404(announcement_id)
    db.session.delete(announcement)
    db.session.commit()
    return jsonify({'success': True})
