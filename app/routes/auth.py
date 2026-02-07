from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from flask_login import login_user, logout_user, login_required, current_user
from app.models import db, User

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            if user.is_active:
                login_user(user)
                return redirect(url_for('main.index'))
            else:
                flash('Your account has been deactivated.', 'danger')
        else:
            flash('Invalid username or password.', 'danger')
    
    cart = session.get('cart', {})
    cart_count = sum(i.get('quantity', 0) for i in cart.values())
    return render_template('login.html', cart_count=cart_count)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        first_name = request.form.get('first_name')
        last_name = request.form.get('last_name')
        phone = request.form.get('phone')
        country = request.form.get('country')
        address_line1 = request.form.get('address_line1')
        address_line2 = request.form.get('address_line2')
        city = request.form.get('city')
        postal_code = request.form.get('postal_code')
        
        if not password or password != confirm_password:
            flash('Passwords do not match.', 'danger')
            return redirect(url_for('auth.register'))
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists.', 'danger')
            return redirect(url_for('auth.register'))
        
        if User.query.filter_by(email=email).first():
            flash('Email already exists.', 'danger')
            return redirect(url_for('auth.register'))
        
        user = User(
            username=username, 
            email=email,
            first_name=first_name,
            last_name=last_name,
            phone=phone,
            country=country,
            address_line1=address_line1,
            address_line2=address_line2,
            city=city,
            postal_code=postal_code
        )
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('auth.login'))
    
    cart = session.get('cart', {})
    cart_count = sum(i.get('quantity', 0) for i in cart.values())
    return render_template('register.html', cart_count=cart_count)

@auth_bp.route('/profile')
@login_required
def profile():
    """User profile page"""
    cart = session.get('cart', {})
    cart_count = sum(i.get('quantity', 0) for i in cart.values())
    return render_template('profile.html', user=current_user, cart_count=cart_count)

@auth_bp.route('/profile-edit', methods=['GET', 'POST'])
@login_required
def edit_profile():
    """Edit user profile"""
    if request.method == 'POST':
        current_user.first_name = request.form.get('first_name')
        current_user.last_name = request.form.get('last_name')
        current_user.phone = request.form.get('phone')
        current_user.country = request.form.get('country')
        current_user.address_line1 = request.form.get('address_line1')
        current_user.address_line2 = request.form.get('address_line2')
        current_user.city = request.form.get('city')
        current_user.postal_code = request.form.get('postal_code')
        
        db.session.commit()
        flash('Profile updated successfully.', 'success')
        return redirect(url_for('auth.profile'))
    
    cart = session.get('cart', {})
    cart_count = sum(i.get('quantity', 0) for i in cart.values())
    return render_template('profile_edit.html', user=current_user, cart_count=cart_count)

@auth_bp.route('/logout')
@login_required
def logout():
    """User logout"""
    logout_user()
    return redirect(url_for('main.index'))

@auth_bp.route('/admin-login', methods=['GET', 'POST'])
def admin_login():
    """Admin login"""
    if current_user.is_authenticated and current_user.is_admin:
        return redirect(url_for('admin.dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username, is_admin=True).first()
        
        if user and user.check_password(password) and user.is_active:
            login_user(user)
            return redirect(url_for('admin.dashboard'))
        else:
            flash('Invalid admin credentials or account inactive.', 'danger')
    
    return render_template('admin_login.html')
