#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
老挝重庆商会网站克隆版 - Flask 后端
端口: 5002
"""

import json
import os
import sqlite3
import hashlib
import uuid
from functools import wraps
from datetime import datetime, timedelta
import time
import uuid
from flask import Flask, render_template, request, jsonify, redirect, session, send_from_directory
from werkzeug.utils import secure_filename

app = Flask(__name__, 
            static_folder='static',
            static_url_path='/static')
app.secret_key = 'lccc-secret-key-2026-xiaoxiao'
app.config['SESSION_COOKIE_AGE'] = 86400  # 24h

DB_PATH = os.path.join(os.path.dirname(__file__), 'data.db')

# ============================================================
# Database init
# ============================================================
def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    c = conn.cursor()
    # Users table
    c.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        role TEXT DEFAULT 'admin',
        created_at TEXT DEFAULT (datetime('now','localtime'))
    )''')
    # Categories table
    c.execute('''CREATE TABLE IF NOT EXISTS categories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        name_lo TEXT DEFAULT '',
        icon TEXT DEFAULT '',
        sort_order INTEGER DEFAULT 0,
        created_at TEXT DEFAULT (datetime('now','localtime'))
    )''')
    # Articles/News table
    c.execute('''CREATE TABLE IF NOT EXISTS articles (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        title_lo TEXT DEFAULT '',
        summary TEXT DEFAULT '',
        content TEXT DEFAULT '',
        category_id INTEGER DEFAULT 0,
        cover_image TEXT DEFAULT '',
        is_published INTEGER DEFAULT 1,
        is_home_featured INTEGER DEFAULT 0,
        views INTEGER DEFAULT 0,
        created_at TEXT DEFAULT (datetime('now','localtime')),
        updated_at TEXT DEFAULT (datetime('now','localtime'))
    )''')
    # Members table
    c.execute('''CREATE TABLE IF NOT EXISTS members (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        title TEXT DEFAULT '',
        company TEXT DEFAULT '',
        avatar TEXT DEFAULT '',
        sort_order INTEGER DEFAULT 0,
        is_published INTEGER DEFAULT 1,
        created_at TEXT DEFAULT (datetime('now','localtime'))
    )''')
    # Banners table
    c.execute('''CREATE TABLE IF NOT EXISTS banners (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT DEFAULT '',
        subtitle TEXT DEFAULT '',
        image_url TEXT DEFAULT '',
        link_url TEXT DEFAULT '',
        sort_order INTEGER DEFAULT 0,
        is_published INTEGER DEFAULT 1,
        created_at TEXT DEFAULT (datetime('now','localtime'))
    )''')
    # Messages (contact form submissions)
    c.execute('''CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT DEFAULT '',
        phone TEXT DEFAULT '',
        message TEXT NOT NULL,
        is_read INTEGER DEFAULT 0,
        created_at TEXT DEFAULT (datetime('now','localtime'))
    )''')
    # Settings
    c.execute('''CREATE TABLE IF NOT EXISTS settings (
        key TEXT PRIMARY KEY,
        value TEXT DEFAULT ''
    )''')
    
    # Default admin user
    existing = c.execute("SELECT id FROM users WHERE username=?", ['admin']).fetchone()
    if not existing:
        pwd = hashlib.sha256('admin123'.encode()).hexdigest()
        c.execute("INSERT INTO users (username, password) VALUES (?, ?)", ['admin', pwd])
    
    # Default categories
    if not c.execute("SELECT id FROM categories LIMIT 1").fetchone():
        cats = [
            ('商会动态', 'ຂ່າວສະພາການຄ້າ', '/static/images/cat_news.png', 1),
            ('经贸信息', 'ຂໍ້ມູນເສດຖະກິດ-ການຄ້າ', '/static/images/cat_trade.png', 2),
            ('商会成员', 'ສະມາຊິກສະພາການຄ້າ', '/static/images/cat_members.png', 3),
            ('老挝风情', 'ແຫຼ່ງທ່ອງທ່ຽວລາວ', '/static/images/cat_culture.png', 4),
            ('会员服务', 'ບໍລິການສະມາຊິກ', '/static/images/cat_service.png', 5),
        ]
        for n, nl, ico, sort in cats:
            c.execute("INSERT INTO categories (name, name_lo, icon, sort_order) VALUES (?,?,?,?)", [n, nl, ico, sort])
    
    # Default settings
    defaults = {
        'site_name': '老挝重庆商会',
        'site_name_lo': 'ສະພາການຄ້າລາວ-ຊົງຊີງ',
        'site_description': '促进老挝与重庆经贸合作，服务两地企业',
        'contact_phone': '(+856) 2097668276',
        'contact_email': 'lccc@lccc.la',
        'contact_address': '老挝万象市',
        'footer_copyright': '© 2026 老挝重庆商会 All Rights Reserved',
    }
    for k, v in defaults.items():
        c.execute("INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)", [k, v])
    
    conn.commit()
    conn.close()

# ============================================================
# Helper functions
# ============================================================
def json_response(data=None, msg='ok', code=0):
    return jsonify({'code': code, 'msg': msg, 'data': data})

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            return jsonify({'code': 401, 'msg': '未登录', 'data': None})
        return f(*args, **kwargs)
    return decorated

def get_setting(key):
    conn = get_db()
    r = conn.execute("SELECT value FROM settings WHERE key=?", [key]).fetchone()
    conn.close()
    return r['value'] if r else ''

def get_settings_dict():
    conn = get_db()
    rows = conn.execute("SELECT key, value FROM settings").fetchall()
    conn.close()
    return {r['key']: r['value'] for r in rows}

# ============================================================
# Frontend routes
# ============================================================
@app.route('/')
def index():
    settings = get_settings_dict()
    conn = get_db()
    # Banners
    banners = conn.execute(
        "SELECT * FROM banners WHERE is_published=1 ORDER BY sort_order ASC"
    ).fetchall()
    # Chamber featured (商会动态, category 1) - 1 featured article
    chamber_featured = conn.execute(
        "SELECT * FROM articles WHERE is_published=1 AND category_id=1 ORDER BY created_at DESC LIMIT 1"
    ).fetchall()
    feat_id = chamber_featured[0]['id'] if chamber_featured else -1
    # Chamber news - 5 articles excluding featured one
    chamber_news = conn.execute(
        "SELECT * FROM articles WHERE is_published=1 AND category_id=1 AND id!=? ORDER BY created_at DESC LIMIT 5",
        [feat_id]
    ).fetchall()
    # Trade news (经贸信息, category 2)
    trade_news = conn.execute(
        "SELECT * FROM articles WHERE is_published=1 AND category_id=2 ORDER BY created_at DESC LIMIT 4"
    ).fetchall()
    # Culture news (老挝风情, category 4)
    culture_news = conn.execute(
        "SELECT * FROM articles WHERE is_published=1 AND category_id=4 ORDER BY created_at DESC LIMIT 3"
    ).fetchall()
    # Latest news for sidebar
    news = conn.execute(
        "SELECT * FROM articles WHERE is_published=1 ORDER BY created_at DESC LIMIT 8"
    ).fetchall()
    # Members
    members = conn.execute(
        "SELECT * FROM members WHERE is_published=1 ORDER BY sort_order ASC LIMIT 6"
    ).fetchall()
    conn.close()
    
    return render_template('index.html',
                         settings=settings,
                         banners=[dict(b) for b in banners],
                         chamber_featured=dict(chamber_featured[0]) if chamber_featured else None,
                         chamber_news=[dict(a) for a in chamber_news],
                         trade_news=[dict(a) for a in trade_news],
                         culture_news=[dict(a) for a in culture_news],
                         news=[dict(n) for n in news],
                         members=[dict(m) for m in members])

@app.route('/article/<int:id>')
def article_detail(id):
    settings = get_settings_dict()
    conn = get_db()
    art = conn.execute("SELECT * FROM articles WHERE id=?", [id]).fetchone()
    if not art:
        conn.close()
        return '<h1>404 未找到</h1>', 404
    conn.execute("UPDATE articles SET views=views+1 WHERE id=?", [id])
    conn.commit()
    conn.close()
    return render_template('article.html', settings=settings, article=dict(art))

@app.route('/news')
def news_list():
    settings = get_settings_dict()
    page = request.args.get('page', 1, type=int)
    per_page = 12
    conn = get_db()
    total = conn.execute("SELECT COUNT(*) FROM articles WHERE is_published=1").fetchone()[0]
    articles = conn.execute(
        "SELECT * FROM articles WHERE is_published=1 ORDER BY created_at DESC LIMIT ? OFFSET ?",
        [per_page, (page-1)*per_page]
    ).fetchall()
    conn.close()
    return render_template('news.html', settings=settings,
                         articles=[dict(a) for a in articles],
                         page=page, total=total, per_page=per_page)

@app.route('/category/<int:id>')
def category_page(id):
    settings = get_settings_dict()
    conn = get_db()
    cat = conn.execute("SELECT * FROM categories WHERE id=?", [id]).fetchone()
    if not cat:
        conn.close()
        return '<h1>404</h1>', 404
    page = request.args.get('page', 1, type=int)
    per_page = 12
    total = conn.execute("SELECT COUNT(*) FROM articles WHERE is_published=1 AND category_id=?", [id]).fetchone()[0]
    articles = conn.execute(
        "SELECT * FROM articles WHERE is_published=1 AND category_id=? ORDER BY created_at DESC LIMIT ? OFFSET ?",
        [id, per_page, (page-1)*per_page]
    ).fetchall()
    conn.close()
    return render_template('category.html', settings=settings,
                         cat=dict(cat), articles=[dict(a) for a in articles],
                         page=page, total=total, per_page=per_page)

@app.route('/about')
def about():
    settings = get_settings_dict()
    return render_template('about.html', settings=settings)

@app.route('/chairman')
def chairman():
    settings = get_settings_dict()
    conn = get_db()
    members = conn.execute("SELECT * FROM members WHERE is_published=1 ORDER BY sort_order ASC").fetchall()
    conn.close()
    return render_template('chairman.html', settings=settings, members=[dict(m) for m in members])

@app.route('/council_member')
def council_member():
    settings = get_settings_dict()
    conn = get_db()
    members = conn.execute("SELECT * FROM members WHERE is_published=1 ORDER BY sort_order ASC").fetchall()
    conn.close()
    return render_template('council_member.html', settings=settings, members=[dict(m) for m in members])

@app.route('/join')
def join():
    settings = get_settings_dict()
    return render_template('join.html', settings=settings)

@app.route('/culture')
def culture():
    settings = get_settings_dict()
    return render_template('culture.html', settings=settings)

@app.route('/member_info')
def member_info():
    settings = get_settings_dict()
    return render_template('member-information.html', settings=settings)

@app.route('/service')
def service():
    settings = get_settings_dict()
    return render_template('service-introduction.html', settings=settings)

@app.route('/practical')
def practical():
    settings = get_settings_dict()
    return render_template('practical-information.html', settings=settings)

@app.route('/investment')
def investment():
    settings = get_settings_dict()
    return render_template('investment-guide.html', settings=settings)

@app.route('/combat')
def combat():
    settings = get_settings_dict()
    return render_template('combat-coronavirus.html', settings=settings)

@app.route('/trade')
def trade():
    settings = get_settings_dict()
    return render_template('trade.html', settings=settings)

@app.route('/contact')
def contact():
    settings = get_settings_dict()
    return render_template('contact.html', settings=settings)

@app.errorhandler(404)
def not_found(e):
    settings = get_settings_dict()
    return render_template('404.html', settings=settings), 404


@app.route('/map3')
def map3():
    settings = get_settings_dict()
    return render_template('map3.html', settings=settings)


@app.route('/api/contact', methods=['POST'])
def submit_contact():
    data = request.json or request.form
    name = data.get('name', '').strip()
    email = data.get('email', '').strip()
    phone = data.get('phone', '').strip()
    message = data.get('message', '').strip()
    if not name or not message:
        return json_response(None, '请填写姓名和留言内容', 1)
    conn = get_db()
    conn.execute("INSERT INTO messages (name, email, phone, message) VALUES (?,?,?,?)",
                 [name, email, phone, message])
    conn.commit()
    conn.close()
    return json_response(None, '提交成功！')

# ============================================================
# Admin routes (HTML pages)
# ============================================================
@app.route('/admin')
def admin_index():
    if 'user_id' not in session:
        return redirect('/admin/login')
    return redirect('/admin/dashboard')

@app.route('/admin/login')
def admin_login():
    return render_template('admin_login.html')

@app.route('/admin/dashboard')
def admin_dashboard():
    if 'user_id' not in session:
        return redirect('/admin/login')
    return render_template('admin_dashboard.html', username=session.get('username', ''))

@app.route('/admin/articles')
def admin_articles():
    if 'user_id' not in session:
        return redirect('/admin/login')
    conn = get_db()
    cats = conn.execute("SELECT * FROM categories ORDER BY sort_order ASC").fetchall()
    conn.close()
    return render_template('admin_articles.html', categories=[dict(c) for c in cats], username=session.get('username', ''))

@app.route('/admin/categories')
def admin_categories():
    if 'user_id' not in session:
        return redirect('/admin/login')
    return render_template('admin_categories.html', username=session.get('username', ''))

@app.route('/admin/members')
def admin_members():
    if 'user_id' not in session:
        return redirect('/admin/login')
    return render_template('admin_members.html', username=session.get('username', ''))

@app.route('/admin/messages')
def admin_messages():
    if 'user_id' not in session:
        return redirect('/admin/login')
    return render_template('admin_messages.html', username=session.get('username', ''))

@app.route('/admin/banners')
def admin_banners():
    if 'user_id' not in session:
        return redirect('/admin/login')
    return render_template('admin_banners.html', username=session.get('username', ''))

@app.route('/admin/settings')
def admin_settings():
    if 'user_id' not in session:
        return redirect('/admin/login')
    return render_template('admin_settings.html', username=session.get('username', ''))

@app.route('/admin/page-settings')
def admin_page_settings():
    if 'user_id' not in session:
        return redirect('/admin/login')
    return render_template('admin_page_settings.html', username=session.get('username', ''))

# ============================================================
# Auth API
# ============================================================
@app.route('/api/auth/login', methods=['POST'])
def api_login():
    data = request.json or request.form
    username = data.get('username', '').strip()
    password = data.get('password', '').strip()
    if not username or not password:
        return json_response(None, '请输入账号和密码', 1)
    pwd_hash = hashlib.sha256(password.encode()).hexdigest()
    conn = get_db()
    user = conn.execute("SELECT * FROM users WHERE username=? AND password=?", [username, pwd_hash]).fetchone()
    conn.close()
    if not user:
        return json_response(None, '账号或密码错误', 1)
    session['user_id'] = user['id']
    session['username'] = user['username']
    session['role'] = user['role']
    return json_response({'username': user['username'], 'role': user['role']}, '登录成功')

@app.route('/api/auth/logout', methods=['POST'])
def api_logout():
    session.clear()
    return json_response(None, '已退出')

@app.route('/api/auth/check')
def api_auth_check():
    if 'user_id' in session:
        return json_response({'username': session['username'], 'role': session['role']}, '已登录')
    return json_response(None, '未登录', 401)

@app.route('/api/auth/change_password', methods=['POST'])
@login_required
def api_change_password():
    data = request.json or request.form
    old_pwd = data.get('old_password', '')
    new_pwd = data.get('new_password', '')
    if not old_pwd or not new_pwd:
        return json_response(None, '请填写旧密码和新密码', 1)
    if len(new_pwd) < 6:
        return json_response(None, '新密码至少6位', 1)
    conn = get_db()
    user = conn.execute("SELECT * FROM users WHERE id=?", [session['user_id']]).fetchone()
    if hashlib.sha256(old_pwd.encode()).hexdigest() != user['password']:
        conn.close()
        return json_response(None, '旧密码错误', 1)
    new_hash = hashlib.sha256(new_pwd.encode()).hexdigest()
    conn.execute("UPDATE users SET password=? WHERE id=?", [new_hash, session['user_id']])
    conn.commit()
    conn.close()
    return json_response(None, '密码修改成功')

# ============================================================
# Articles API
# ============================================================
@app.route('/api/articles', methods=['GET'])
def api_articles():
    conn = get_db()
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    cat_id = request.args.get('category_id', 0, type=int)
    published = request.args.get('is_published', None, type=int)
    
    where = []
    params = []
    if cat_id > 0:
        where.append("category_id=?")
        params.append(cat_id)
    if published is not None:
        where.append("is_published=?")
        params.append(published)
    
    where_sql = " AND ".join(where) if where else "1=1"
    total = conn.execute(f"SELECT COUNT(*) FROM articles WHERE {where_sql}", params).fetchone()[0]
    articles = conn.execute(
        f"SELECT * FROM articles WHERE {where_sql} ORDER BY created_at DESC LIMIT ? OFFSET ?",
        params + [per_page, (page-1)*per_page]
    ).fetchall()
    conn.close()
    return json_response({
        'total': total,
        'page': page,
        'per_page': per_page,
        'items': [dict(a) for a in articles]
    })

@app.route('/api/articles/<int:id>', methods=['GET'])
def api_article_get(id):
    conn = get_db()
    art = conn.execute("SELECT * FROM articles WHERE id=?", [id]).fetchone()
    conn.close()
    if not art:
        return json_response(None, '未找到', 404)
    return json_response(dict(art))

@app.route('/api/articles', methods=['POST'])
@login_required
def api_article_create():
    data = request.json or request.form
    title = data.get('title', '').strip()
    if not title:
        return json_response(None, '标题不能为空', 1)
    conn = get_db()
    c = conn.execute('''INSERT INTO articles 
        (title, title_lo, summary, content, category_id, cover_image, is_published, is_home_featured)
        VALUES (?,?,?,?,?,?,?,?)''', [
        title,
        data.get('title_lo', ''),
        data.get('summary', ''),
        data.get('content', ''),
        int(data.get('category_id', 0)),
        data.get('cover_image', ''),
        int(data.get('is_published', 1)),
        int(data.get('is_home_featured', 0)),
    ])
    conn.commit()
    new_id = c.lastrowid
    conn.close()
    return json_response({'id': new_id}, '创建成功')

@app.route('/api/articles/<int:id>', methods=['PUT'])
@login_required
def api_article_update(id):
    data = request.json or request.form
    conn = get_db()
    conn.execute('''UPDATE articles SET
        title=?, title_lo=?, summary=?, content=?, category_id=?,
        cover_image=?, is_published=?, is_home_featured=?,
        updated_at=datetime('now','localtime')
        WHERE id=?''', [
        data.get('title', ''),
        data.get('title_lo', ''),
        data.get('summary', ''),
        data.get('content', ''),
        int(data.get('category_id', 0)),
        data.get('cover_image', ''),
        int(data.get('is_published', 1)),
        int(data.get('is_home_featured', 0)),
        id
    ])
    conn.commit()
    conn.close()
    return json_response(None, '更新成功')

@app.route('/api/articles/<int:id>', methods=['DELETE'])
@login_required
def api_article_delete(id):
    conn = get_db()
    conn.execute("DELETE FROM articles WHERE id=?", [id])
    conn.commit()
    conn.close()
    return json_response(None, '删除成功')

# ============================================================
# Categories API
# ============================================================
@app.route('/api/categories', methods=['GET'])
def api_categories():
    conn = get_db()
    cats = conn.execute("SELECT * FROM categories ORDER BY sort_order ASC").fetchall()
    conn.close()
    return json_response([dict(c) for c in cats])

@app.route('/api/categories', methods=['POST'])
@login_required
def api_category_create():
    data = request.json or request.form
    name = data.get('name', '').strip()
    if not name:
        return json_response(None, '名称不能为空', 1)
    conn = get_db()
    c = conn.execute("INSERT INTO categories (name, name_lo, icon, sort_order) VALUES (?,?,?,?)",
                     [name, data.get('name_lo', ''), data.get('icon', ''), int(data.get('sort_order', 0))])
    conn.commit()
    conn.close()
    return json_response({'id': c.lastrowid}, '创建成功')

@app.route('/api/categories/<int:id>', methods=['PUT'])
@login_required
def api_category_update(id):
    data = request.json or request.form
    conn = get_db()
    conn.execute("UPDATE categories SET name=?, name_lo=?, icon=?, sort_order=? WHERE id=?",
                 [data.get('name', ''), data.get('name_lo', ''), data.get('icon', ''),
                  int(data.get('sort_order', 0)), id])
    conn.commit()
    conn.close()
    return json_response(None, '更新成功')

@app.route('/api/categories/<int:id>', methods=['DELETE'])
@login_required
def api_category_delete(id):
    conn = get_db()
    conn.execute("DELETE FROM categories WHERE id=?", [id])
    conn.commit()
    conn.close()
    return json_response(None, '删除成功')

# ============================================================
# Members API
# ============================================================
@app.route('/api/members', methods=['GET'])
def api_members():
    conn = get_db()
    members = conn.execute("SELECT * FROM members ORDER BY sort_order ASC").fetchall()
    conn.close()
    return json_response([dict(m) for m in members])

@app.route('/api/members', methods=['POST'])
@login_required
def api_member_create():
    data = request.json or request.form
    name = data.get('name', '').strip()
    if not name:
        return json_response(None, '名称不能为空', 1)
    conn = get_db()
    c = conn.execute("INSERT INTO members (name, title, company, avatar, sort_order, is_published) VALUES (?,?,?,?,?,?)",
                     [name, data.get('title', ''), data.get('company', ''),
                      data.get('avatar', ''), int(data.get('sort_order', 0)),
                      int(data.get('is_published', 1))])
    conn.commit()
    conn.close()
    return json_response({'id': c.lastrowid}, '创建成功')

@app.route('/api/members/<int:id>', methods=['PUT'])
@login_required
def api_member_update(id):
    data = request.json or request.form
    conn = get_db()
    conn.execute("UPDATE members SET name=?, title=?, company=?, avatar=?, sort_order=?, is_published=? WHERE id=?",
                 [data.get('name', ''), data.get('title', ''), data.get('company', ''),
                  data.get('avatar', ''), int(data.get('sort_order', 0)),
                  int(data.get('is_published', 1)), id])
    conn.commit()
    conn.close()
    return json_response(None, '更新成功')

@app.route('/api/members/<int:id>', methods=['DELETE'])
@login_required
def api_member_delete(id):
    conn = get_db()
    conn.execute("DELETE FROM members WHERE id=?", [id])
    conn.commit()
    conn.close()
    return json_response(None, '删除成功')

# ============================================================
# Banners API
# ============================================================
@app.route('/api/banners', methods=['GET'])
def api_banners():
    conn = get_db()
    banners = conn.execute("SELECT * FROM banners ORDER BY sort_order ASC").fetchall()
    conn.close()
    return json_response([dict(b) for b in banners])

@app.route('/api/banners', methods=['POST'])
@login_required
def api_banner_create():
    data = request.json or request.form
    conn = get_db()
    c = conn.execute("INSERT INTO banners (title, subtitle, image_url, link_url, sort_order, is_published) VALUES (?,?,?,?,?,?)",
                     [data.get('title',''), data.get('subtitle',''), data.get('image_url',''),
                      data.get('link_url',''), int(data.get('sort_order',0)), int(data.get('is_published',1))])
    conn.commit()
    conn.close()
    return json_response({'id': c.lastrowid}, '创建成功')

@app.route('/api/banners/<int:id>', methods=['PUT'])
@login_required
def api_banner_update(id):
    data = request.json or request.form
    conn = get_db()
    conn.execute("UPDATE banners SET title=?, subtitle=?, image_url=?, link_url=?, sort_order=?, is_published=? WHERE id=?",
                 [data.get('title',''), data.get('subtitle',''), data.get('image_url',''),
                  data.get('link_url',''), int(data.get('sort_order',0)), int(data.get('is_published',1)), id])
    conn.commit()
    conn.close()
    return json_response(None, '更新成功')

@app.route('/api/banners/<int:id>', methods=['DELETE'])
@login_required
def api_banner_delete(id):
    conn = get_db()
    conn.execute("DELETE FROM banners WHERE id=?", [id])
    conn.commit()
    conn.close()
    return json_response(None, '删除成功')

# ============================================================
# Messages API
# ============================================================
@app.route('/api/messages', methods=['GET'])
@login_required
def api_messages():
    conn = get_db()
    messages = conn.execute("SELECT * FROM messages ORDER BY created_at DESC").fetchall()
    conn.close()
    return json_response([dict(m) for m in messages])

@app.route('/api/messages/<int:id>/read', methods=['POST'])
@login_required
def api_message_read(id):
    conn = get_db()
    conn.execute("UPDATE messages SET is_read=1 WHERE id=?", [id])
    conn.commit()
    conn.close()
    return json_response(None, '已标记为已读')

@app.route('/api/messages/<int:id>', methods=['DELETE'])
@login_required
def api_message_delete(id):
    conn = get_db()
    conn.execute("DELETE FROM messages WHERE id=?", [id])
    conn.commit()
    conn.close()
    return json_response(None, '删除成功')

@app.route('/api/messages/unread_count')
@login_required
def api_messages_unread():
    conn = get_db()
    cnt = conn.execute("SELECT COUNT(*) FROM messages WHERE is_read=0").fetchone()[0]
    conn.close()
    return json_response({'count': cnt})

# ============================================================
# Settings API
# ============================================================
@app.route('/api/settings', methods=['GET'])
def api_settings():
    return json_response(get_settings_dict())

@app.route('/api/settings', methods=['PUT'])
@login_required
def api_settings_update():
    data = request.json or request.form
    conn = get_db()
    for k, v in data.items():
        conn.execute("INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)", [k, str(v)])
    conn.commit()
    conn.close()
    return json_response(None, '保存成功')

# ============================================================
# Dashboard stats API
# ============================================================
@app.route('/api/dashboard/stats')
@login_required
def api_dashboard_stats():
    conn = get_db()
    article_count = conn.execute("SELECT COUNT(*) FROM articles").fetchone()[0]
    published_count = conn.execute("SELECT COUNT(*) FROM articles WHERE is_published=1").fetchone()[0]
    member_count = conn.execute("SELECT COUNT(*) FROM members").fetchone()[0]
    msg_unread = conn.execute("SELECT COUNT(*) FROM messages WHERE is_read=0").fetchone()[0]
    msg_total = conn.execute("SELECT COUNT(*) FROM messages").fetchone()[0]
    cat_count = conn.execute("SELECT COUNT(*) FROM categories").fetchone()[0]
    total_views = conn.execute("SELECT COALESCE(SUM(views),0) FROM articles").fetchone()[0]
    recent_articles = conn.execute(
        "SELECT id, title, created_at FROM articles ORDER BY created_at DESC LIMIT 5"
    ).fetchall()
    conn.close()
    return json_response({
        'article_count': article_count,
        'published_count': published_count,
        'member_count': member_count,
        'msg_unread': msg_unread,
        'msg_total': msg_total,
        'cat_count': cat_count,
        'total_views': total_views,
        'recent_articles': [dict(a) for a in recent_articles],
    })

# ============================================================
# API docs
# ============================================================
@app.route('/api')
def api_docs():
    return json_response({
        'version': '1.0',
        'endpoints': {
            'auth': {
                'login': 'POST /api/auth/login',
                'logout': 'POST /api/auth/logout',
                'check': 'GET /api/auth/check',
                'change_password': 'POST /api/auth/change_password',
            },
            'articles': {
                'list': 'GET /api/articles[?page=&per_page=&category_id=&is_published=]',
                'get': 'GET /api/articles/<id>',
                'create': 'POST /api/articles',
                'update': 'PUT /api/articles/<id>',
                'delete': 'DELETE /api/articles/<id>',
            },
            'categories': {
                'list': 'GET /api/categories',
                'create': 'POST /api/categories',
                'update': 'PUT /api/categories/<id>',
                'delete': 'DELETE /api/categories/<id>',
            },
            'members': {
                'list': 'GET /api/members',
                'create': 'POST /api/members',
                'update': 'PUT /api/members/<id>',
                'delete': 'DELETE /api/members/<id>',
            },
            'banners': {
                'list': 'GET /api/banners',
                'create': 'POST /api/banners',
                'update': 'PUT /api/banners/<id>',
                'delete': 'DELETE /api/banners/<id>',
            },
            'messages': {
                'list': 'GET /api/messages',
                'mark_read': 'POST /api/messages/<id>/read',
                'delete': 'DELETE /api/messages/<id>',
                'unread_count': 'GET /api/messages/unread_count',
            },
            'settings': {
                'get': 'GET /api/settings',
                'update': 'PUT /api/settings',
            },
            'contact': {
                'submit': 'POST /api/contact',
            },
            'dashboard': {
                'stats': 'GET /api/dashboard/stats',
            }
        },
        'auth': 'Session-based (login first, cookie auto-handled)',
        'admin_credentials': 'admin / admin123',
    })

# ============================================================
# Templates (inline for simplicity)
# ============================================================
TEMPLATES_DIR = os.path.join(os.path.dirname(__file__), 'templates')
os.makedirs(TEMPLATES_DIR, exist_ok=True)

# Import template rendering helper
from jinja2 import Environment, FileSystemLoader
app.jinja_env.auto_reload = True

# ============================================================
# File upload
# ============================================================
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'static', 'upload')
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp', 'svg', 'bmp'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/api/upload', methods=['POST'])
def api_upload():
    if 'file' not in request.files:
        return json_response(None, '没有选择文件', 1)
    file = request.files['file']
    if file.filename == '':
        return json_response(None, '文件名为空', 1)
    if not allowed_file(file.filename):
        return json_response(None, '不支持的文件类型，请上传图片文件', 1)
    ext = file.filename.rsplit('.', 1)[1].lower()
    new_name = f"{int(time.time())}_{uuid.uuid4().hex[:8]}.{ext}"
    file.save(os.path.join(UPLOAD_FOLDER, new_name))
    url = f"/upload/{new_name}"
    return json_response({'url': url, 'filename': new_name}, '上传成功')

@app.route('/upload/<path:filename>')
def uploaded_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

# ============================================================
# Backup & Restore
# ============================================================
BACKUP_DIR = UPLOAD_FOLDER  # reuse upload dir for backups

def create_backup():
    """Create a backup of the database and return the file path"""
    ts = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_name = f'backup_{ts}.db'
    backup_path = os.path.join(BACKUP_DIR, backup_name)
    
    conn = sqlite3.connect(DB_PATH)
    backup_conn = sqlite3.connect(backup_path)
    conn.backup(backup_conn)
    backup_conn.close()
    conn.close()
    
    # Also save a JSON export for easy inspection
    json_path = os.path.join(BACKUP_DIR, f'backup_{ts}.json')
    export_json(json_path)
    
    return backup_name

def export_json(filepath):
    """Export all data to JSON"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    data = {}
    for table in ['settings', 'articles', 'categories', 'members', 'banners', 'messages']:
        rows = conn.execute(f"SELECT * FROM {table}").fetchall()
        data[table] = [dict(r) for r in rows]
    conn.close()
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def import_json(filepath):
    """Import data from JSON file"""
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    conn = get_db()
    cursor = conn.cursor()
    
    for table, rows in data.items():
        if not rows:
            continue
        # Get columns (skip 'id' for insert to preserve auto-increment)
        sample = rows[0]
        columns = [k for k in sample.keys() if k != 'id']
        placeholders = ','.join(['?' for _ in columns])
        col_names = ','.join(columns)
        
        # Clear table
        cursor.execute(f"DELETE FROM {table}")
        
        for row in rows:
            values = [row.get(c, '') for c in columns]
            cursor.execute(f"INSERT INTO {table} ({col_names}) VALUES ({placeholders})", values)
    
    conn.commit()
    conn.close()

@app.route('/admin/backup')
@login_required
def admin_backup():
    # List existing backups
    backups = []
    for f in sorted(os.listdir(BACKUP_DIR), reverse=True):
        if f.startswith('backup_') and f.endswith('.db'):
            fpath = os.path.join(BACKUP_DIR, f)
            size = os.path.getsize(fpath)
            created = datetime.fromtimestamp(os.path.getmtime(fpath)).strftime('%Y-%m-%d %H:%M:%S')
            backups.append({'name': f, 'size': f'{size/1024:.1f} KB', 'created': created})
            if len(backups) >= 10:
                break
    return render_template('admin_backup.html', username=session.get('username', ''), backups=backups)

@app.route('/api/backup', methods=['POST'])
@login_required
def api_backup_create():
    name = create_backup()
    return json_response({'name': name, 'url': f'/upload/{name}'}, '备份成功')

@app.route('/api/backup/list')
@login_required
def api_backup_list():
    backups = []
    for f in sorted(os.listdir(BACKUP_DIR), reverse=True):
        if f.startswith('backup_') and f.endswith('.db'):
            fpath = os.path.join(BACKUP_DIR, f)
            size = os.path.getsize(fpath)
            created = datetime.fromtimestamp(os.path.getmtime(fpath)).strftime('%Y-%m-%d %H:%M:%S')
            backups.append({'name': f, 'size': f'{size/1024:.1f} KB', 'created': created})
    return json_response(backups)

@app.route('/api/backup/download/<filename>')
@login_required
def api_backup_download(filename):
    return send_from_directory(BACKUP_DIR, filename)

@app.route('/api/backup/restore', methods=['POST'])
@login_required
def api_backup_restore():
    data = request.json or request.form
    filename = data.get('filename', '')
    if not filename:
        return json_response(None, '请指定备份文件', 1)
    filepath = os.path.join(BACKUP_DIR, filename)
    if not os.path.exists(filepath):
        return json_response(None, '备份文件不存在', 1)
    
    # Restore from .db file
    conn = sqlite3.connect(DB_PATH)
    backup_conn = sqlite3.connect(filepath)
    backup_conn.backup(conn)
    backup_conn.close()
    conn.close()
    return json_response(None, '恢复成功')

# ============================================================
# Main
# ============================================================
if __name__ == '__main__':
    init_db()
    print("=" * 50)
    print("  老挝重庆商会网站克隆版")
    print("  http://localhost:5002")
    print("  后台: http://localhost:5002/admin/login")
    print("  账号: admin / admin123")
    print("  API:  http://localhost:5002/api")
    print("=" * 50)
    app.run(host='0.0.0.0', port=5002, debug=True)
