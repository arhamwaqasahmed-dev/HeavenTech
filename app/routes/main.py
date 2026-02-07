from flask import Blueprint, render_template, request, session, redirect, url_for, jsonify, flash
from flask_login import login_required, current_user
from app.models import db, Product, Announcement, Order, OrderItem, User
from datetime import datetime

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    """Homepage"""
    active_announcements = Announcement.query.filter_by(status='active').all()
    home_products = Product.query.filter_by(category='home', status='active').all()
    tech_products = Product.query.filter_by(category='tech', status='active').all()
    
    cart = session.get('cart', {})
    cart_count = sum(item.get('quantity', 0) for item in cart.values())
    
    return render_template('index.html', 
                         announcements=active_announcements,
                         home_products=home_products[:20],
                         tech_products=tech_products,
                         cart_count=cart_count)

@main_bp.route('/products')
def products():
    """All products page"""
    category = request.args.get('category', 'all')
    search = request.args.get('search', '')
    
    query = Product.query.filter_by(status='active')
    
    if category != 'all':
        query = query.filter_by(category=category)
    
    if search:
        query = query.filter(Product.name.ilike(f'%{search}%'))
    
    products_list = query.all()
    cart = session.get('cart', {})
    cart_count = sum(item.get('quantity', 0) for item in cart.values())
    
    return render_template('products.html', products=products_list, cart_count=cart_count)

@main_bp.route('/product/<int:product_id>')
def product_detail(product_id):
    """Product detail page"""
    product = Product.query.get_or_404(product_id)
    related = Product.query.filter_by(category=product.category, status='active').limit(4).all()
    cart = session.get('cart', {})
    cart_count = sum(item.get('quantity', 0) for item in cart.values())
    
    return render_template('product_detail.html', product=product, related=related, cart_count=cart_count)

@main_bp.route('/add-to-cart/<int:product_id>', methods=['POST'])
def add_to_cart(product_id):
    """Add product to cart"""
    product = Product.query.get_or_404(product_id)
    quantity = request.json.get('quantity', 1)
    
    if 'cart' not in session:
        session['cart'] = {}
    
    cart = session['cart']
    product_id_str = str(product_id)
    
    if product_id_str in cart:
        cart[product_id_str]['quantity'] += quantity
    else:
        cart[product_id_str] = {
            'name': product.name,
            'price': product.price,
            'quantity': quantity,
            'image': product.image
        }
    
    session.modified = True
    
    return jsonify({'success': True, 'cart_count': sum(item.get('quantity', 0) for item in cart.values())})

@main_bp.route('/cart')
def view_cart():
    """View shopping cart"""
    cart = session.get('cart', {})
    total = 0
    cart_items = []
    
    for product_id, item in cart.items():
        subtotal = item['price'] * item['quantity']
        total += subtotal
        cart_items.append({
            'product_id': product_id,
            'name': item['name'],
            'price': item['price'],
            'quantity': item['quantity'],
            'subtotal': subtotal,
            'image': item.get('image', '/static/images/placeholder.png')
        })
    
    cart_count = sum(i.get('quantity', 0) for i in cart.values())
    
    return render_template('cart.html', items=cart_items, total=total, cart_count=cart_count)

@main_bp.route('/update-cart/<int:product_id>', methods=['POST'])
def update_cart(product_id):
    """Update cart item quantity"""
    quantity = request.json.get('quantity', 1)
    product_id_str = str(product_id)
    
    cart = session.get('cart', {})
    
    if product_id_str in cart:
        if quantity <= 0:
            del cart[product_id_str]
        else:
            cart[product_id_str]['quantity'] = quantity
        session.modified = True
    
    return jsonify({'success': True})

@main_bp.route('/remove-from-cart/<int:product_id>', methods=['POST'])
def remove_from_cart(product_id):
    """Remove item from cart"""
    product_id_str = str(product_id)
    cart = session.get('cart', {})
    
    if product_id_str in cart:
        del cart[product_id_str]
        session.modified = True
    
    return jsonify({'success': True})

@main_bp.route('/checkout', methods=['GET', 'POST'])
@login_required
def checkout():
    """Checkout page - requires complete profile"""
    # Check if user profile is complete
    if not current_user.is_profile_complete():
        flash('Please complete your profile before placing an order.', 'warning')
        return redirect(url_for('auth.edit_profile'))
    
    if request.method == 'POST':
        data = request.json
        cart = session.get('cart', {})
        
        if not cart:
            return jsonify({'success': False, 'message': 'Cart is empty'}), 400
        
        total = 0
        for product_id, item in cart.items():
            total += item['price'] * item['quantity']
        
        # Create order using authenticated user's profile data
        order = Order(
            user_id=current_user.id,
            customer_name=f"{current_user.first_name} {current_user.last_name}",
            customer_email=current_user.email,
            customer_phone=current_user.phone,
            shipping_address=f"{current_user.address_line1}, {current_user.address_line2 or ''} {current_user.city}, {current_user.postal_code}, {current_user.country}".replace('  ', ' '),
            total_amount=total,
            status='pending'
        )
        
        # Add order items
        for product_id, item in cart.items():
            order_item = OrderItem(
                product_id=int(product_id),
                quantity=item['quantity'],
                price_at_purchase=item['price']
            )
            order.items.append(order_item)
        
        db.session.add(order)
        db.session.commit()
        
        # Clear cart
        session['cart'] = {}
        session.modified = True
        
        return jsonify({'success': True, 'order_id': order.id})
    
    cart = session.get('cart', {})
    total = sum(item['price'] * item['quantity'] for item in cart.values())
    cart_count = sum(i.get('quantity', 0) for i in cart.values())
    
    return render_template('checkout.html', total=total, cart_count=cart_count)

@main_bp.route('/order-confirmation/<int:order_id>')
def order_confirmation(order_id):
    """Order confirmation page"""
    order = Order.query.get_or_404(order_id)
    cart = session.get('cart', {})
    cart_count = sum(i.get('quantity', 0) for i in cart.values())
    
    return render_template('order_confirmation.html', order=order, cart_count=cart_count)


@main_bp.route('/order-track', methods=['GET', 'POST'])
def order_track():
    """Order tracking page where user can enter Order ID to check status"""
    order = None
    message = None
    if request.method == 'POST':
        order_id = request.form.get('order_id')
        if order_id:
            order = Order.query.filter_by(id=int(order_id)).first()
            if not order:
                message = f'Order with ID {order_id} not found.'

    cart = session.get('cart', {})
    cart_count = sum(i.get('quantity', 0) for i in cart.values())
    return render_template('order_track.html', order=order, message=message, cart_count=cart_count)

@main_bp.route('/about')
def about():
    """About Us page"""
    cart = session.get('cart', {})
    cart_count = sum(i.get('quantity', 0) for i in cart.values())
    return render_template('about.html', cart_count=cart_count)

@main_bp.route('/contact', methods=['GET', 'POST'])
def contact():
    """Contact page"""
    message = None
    if request.method == 'POST':
        message = 'Thank you for your message. We will get back to you soon!'
    
    cart = session.get('cart', {})
    cart_count = sum(i.get('quantity', 0) for i in cart.values())
    return render_template('contact.html', message=message, cart_count=cart_count)
