# DjangoBlog

[![Python](https://img.shields.io/badge/python-3.x-blue)](https://www.python.org/) 
[![Django](https://img.shields.io/badge/django-5.2.6-green)](https://www.djangoproject.com/) 
[![License](https://img.shields.io/badge/license-MIT-orange)](LICENSE)

A fully-featured Django blog application with posts, categories, tags, comments, user accounts, and a media library.

---

## Table of Contents

- [Features](#features)  
- [Admin Access](#admin-access)  
- [Admin Features](#admin-features)  
- [Configuration](#configuration)  
- [Requirements](#requirements)
- [Important Note](#note)

---

## Features 📝

- **Posts**: Create, edit, and feature posts with optional images or media library files  
- **Categories & Tags**: Organize posts efficiently with automatic slug generation  
- **Comments**: Supports threaded comments with optional auto-approval  
- **Pagination**: Posts, search results, categories, and tags support pagination  
- **Media Library**: Upload and manage images, videos, audio, PDFs, and other files  
- **Navbar**: Dynamic navbar with support for custom URLs, categories, tags, and dropdowns  
- **User Accounts**:
  - Register, login, logout  
  - Update profile with avatar upload  
  - Change password  
- **Admin Panel Enhancements**:
  - Image previews in admin  
  - Conditional form fields (e.g., NavbarLink)  
  - Singleton site settings (prevent multiple instances)  
  - Media library management  
- **Responsive Design**: Built with Bootstrap for mobile-friendly layouts  

---

## Admin Access 🔑

- **URL**: `/admin/`  
- **Default Credentials**:
  - Username: `admin`  
  - Password: `admin`  

⚠️ **Important:** Change these credentials in production for security.

---

## Admin Features 🛠️

- Manage posts with image previews  
- Approve or disapprove comments  
- Media library management for images, videos, audio, PDFs, and other files  
- Navbar management with conditional fields  
- Singleton site settings (prevents multiple instances)  
- User profile management with avatar preview  
- Edit categories, tags, and site-wide settings  

---

## Configuration ⚙️

- Set `DEBUG = False` in `settings.py` for production  
- Update `ALLOWED_HOSTS` with your domain or IP  
- Media files are served from `/media/`  
- Static files are served from `/static/`  
- In production, configure a web server (e.g., Nginx or Apache) to serve static and media files  
- Ensure `MEDIA_ROOT` and `MEDIA_URL` are correctly set in `settings.py`  

---

## Requirements 📦

- Python 3.x  
- Django==5.2.6  
- asgiref==3.9.1  
- sqlparse==0.5.3  
- tzdata==2025.2  
- pillow==11.3.0  
- django-cleanup==9.0.0  
- django-tinymce==4.1.0  

Install dependencies:

```bash
pip install -r requirements.txt
```
---

## ⚠️ Note

This DjangoBlog application is **not production-ready**.  
It is intended for learning and demonstration purposes only.  

- The project comes with a **default database** and some **dummy posts and media files**.  
- To start a fresh blog:  
  1. Delete the `media/` folder  
  2. Delete the default database (e.g., `db.sqlite3`)  
  3. Run migrations with:  
     ```bash
     python manage.py makemigrations
     python manage.py migrate
     ```

More features could be added in the future, such as:  
- Post scheduling  
- Rich user roles and permissions  
- API support for mobile apps  
