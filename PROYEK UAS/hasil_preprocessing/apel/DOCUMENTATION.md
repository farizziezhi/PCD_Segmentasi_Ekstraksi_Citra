# LaundryKu - Complete Technical Documentation

## Table of Contents
1. [Project Overview](#project-overview)
2. [System Architecture](#system-architecture)
3. [Database Design](#database-design)
4. [File Structure](#file-structure)
5. [Core Features](#core-features)
6. [User Interface](#user-interface)
7. [Admin Panel](#admin-panel)
8. [Security Implementation](#security-implementation)
9. [Code Analysis](#code-analysis)
10. [Installation Guide](#installation-guide)
11. [API Endpoints](#api-endpoints)
12. [Future Enhancements](#future-enhancements)

---

## Project Overview

**LaundryKu** is a comprehensive web-based laundry management system built with PHP and MySQL. The system provides both customer-facing services and administrative management capabilities.

### Key Objectives
- Streamline laundry order management
- Provide online ordering system for customers
- Enable real-time order tracking and status updates
- Automate invoice generation and transaction history
- Offer multi-service support with dynamic pricing

### Technology Stack
- **Backend**: PHP 7.4+, MySQL 8.0+
- **Frontend**: HTML5, CSS3, Bootstrap 5.3.2
- **JavaScript**: Vanilla JS, SweetAlert2
- **Icons**: Bootstrap Icons 1.11.3
- **Fonts**: Google Fonts (Poppins)
- **Server**: Apache (XAMPP)

---

## System Architecture

### Architecture Pattern
The system follows a **Model-View-Controller (MVC)** inspired architecture with clear separation of concerns:

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Presentation  │    │   Business      │    │   Data Access   │
│   Layer (Views) │◄──►│   Logic Layer   │◄──►│   Layer (DB)    │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

### System Components

1. **User Interface Layer**
   - Landing page (`pages/index.php`)
   - Service selection (`pages/order.php`)
   - Order forms (`pages/order_form.php`)
   - Confirmation pages (`pages/thanks.php`)

2. **Admin Interface Layer**
   - Dashboard (`admin/dashboard.php`)
   - Order management (`admin/edit_order.php`)
   - Transaction history (`admin/riwayat_transaksi.php`)
   - Service management (`admin/daftar_layanan.php`)

3. **Business Logic Layer**
   - Order processing (`pages/simpan_order.php`)
   - Status management (`admin/edit_order.php`)
   - Authentication (`admin/index.php`)

4. **Data Access Layer**
   - Database configuration (`config/config.php`)
   - MySQL database with relational structure

---

## Database Design

### Entity Relationship Diagram

```
┌─────────────┐    ┌─────────────┐    ┌─────────────────┐
│   admin     │    │   layanan   │    │   transaksi     │
├─────────────┤    ├─────────────┤    ├─────────────────┤
│ id (PK)     │    │ id (PK)     │    │ id (PK)         │
│ username    │    │ nama_layanan│    │ layanan_id (FK) │
│ password    │    │ harga_perkg │    │ no_pesanan      │
└─────────────┘    │ waktu_kerja │    │ created_at      │
                   └─────────────┘    └─────────────────┘
                                               │
                   ┌────────────────────────────┼────────────────────────────┐
                   │                            │                            │
          ┌─────────────────┐         ┌─────────────────┐         ┌─────────────────┐
          │orders_cuci_kering│         │orders_cuci_setrika│       │orders_express   │
          ├─────────────────┤         ├─────────────────┤         ├─────────────────┤
          │ id (PK)         │         │ id (PK)         │         │ id (PK)         │
          │ transaksi_id(FK)│         │ transaksi_id(FK)│         │ transaksi_id(FK)│
          │ no_pesanan      │         │ no_pesanan      │         │ no_pesanan      │
          │ nama            │         │ nama            │         │ nama            │
          │ hp              │         │ hp              │         │ hp              │
          │ alamat          │         │ alamat          │         │ alamat          │
          │ berat           │         │ berat           │         │ berat           │
          │ total           │         │ total           │         │ total           │
          │ status          │         │ status          │         │ status          │
          │ created_at      │         │ created_at      │         │ created_at      │
          └─────────────────┘         └─────────────────┘         └─────────────────┘
                   │                            │                            │
          ┌─────────────────┐         ┌─────────────────┐         ┌─────────────────┐
          │riwayat_cuci_kering│       │riwayat_cuci_setrika│     │riwayat_express  │
          ├─────────────────┤         ├─────────────────┤         ├─────────────────┤
          │ id (PK)         │         │ id (PK)         │         │ id (PK)         │
          │ transaksi_id(FK)│         │ transaksi_id(FK)│         │ transaksi_id(FK)│
          │ no_pesanan      │         │ no_pesanan      │         │ no_pesanan      │
          │ nama            │         │ nama            │         │ nama            │
          │ berat           │         │ berat           │         │ berat           │
          │ total           │         │ total           │         │ total           │
          │ uang_bayar      │         │ uang_bayar      │         │ uang_bayar      │
          │ kembalian       │         │ kembalian       │         │ kembalian       │
          │ status          │         │ status          │         │ status          │
          │ created_at      │         │ created_at      │         │ created_at      │
          └─────────────────┘         └─────────────────┘         └─────────────────┘
```

### Database Tables

#### 1. Core Tables

**admin**
- Stores administrator credentials
- Simple authentication system
- Fields: id, username, password

**layanan**
- Service definitions and pricing
- Fields: id, nama_layanan, harga_perkg, waktu_kerja
- Default services: Cuci Kering (8000), Cuci Setrika (12000), Express (15000)

**transaksi**
- Master transaction table
- Links all service-specific orders
- Fields: id, layanan_id, no_pesanan, created_at

#### 2. Service-Specific Order Tables

**orders_cuci_kering / orders_cuci_setrika / orders_express**
- Active orders for each service type
- Fields: id, transaksi_id, no_pesanan, nama, hp, alamat, berat, total, status, created_at
- Status values: 'Proses', 'Selesai', 'Diantar'

#### 3. History Tables

**riwayat_cuci_kering / riwayat_cuci_setrika / riwayat_express**
- Completed transactions archive
- Additional fields: uang_bayar, kembalian
- Status: 'Lunas'

### Database Relationships

1. **One-to-Many**: layanan → transaksi
2. **One-to-One**: transaksi → orders_* (service-specific)
3. **One-to-One**: transaksi → riwayat_* (after completion)

---

## File Structure

```
laundry_website/
├── index.php                          # Root redirect
├── database.sql                       # Database schema
├── config/
│   └── config.php                     # Database configuration
├── pages/                             # Customer-facing pages
│   ├── index.php                      # Landing page
│   ├── order.php                      # Service selection
│   ├── order_form.php                 # Order form
│   ├── simpan_order.php               # Order processing
│   └── thanks.php                     # Order confirmation
├── admin/                             # Administrative panel
│   ├── index.php                      # Admin login
│   ├── dashboard.php                  # Main dashboard
│   ├── edit_order.php                 # Order management
│   ├── riwayat_transaksi.php          # Transaction history
│   ├── daftar_layanan.php             # Service list
│   ├── cetak.php                      # Invoice printing
│   ├── logout.php                     # Session termination
│   ├── cuci_kering/                   # Dry cleaning module
│   │   ├── delete_order.php
│   │   ├── delete_order_action.php
│   │   └── riwayat.php
│   ├── cuci_setrika/                  # Wash & iron module
│   │   ├── delete_order.php
│   │   ├── delete_order_action.php
│   │   └── riwayat.php
│   └── express/                       # Express service module
│       ├── delete_order.php
│       ├── delete_order_action.php
│       └── riwayat.php
├── assets/
│   ├── css/
│   │   ├── style_admin.css            # Admin styles
│   │   └── style_user.css             # User styles
│   └── images/
│       └── hero.jpg                   # Hero image
└── docs/
    └── functional/
        └── 01_halaman_utama.md        # Functional documentation
```

---

## Core Features

### 1. Customer Features

#### Order Management Flow
```
Landing Page → Service Selection → Order Form → Processing → Confirmation
```

**Landing Page (`pages/index.php`)**
- Hero section with call-to-action
- Service overview with pricing
- Company information and contact details
- Responsive design with modern UI

**Service Selection (`pages/order.php`)**
- Three service options with detailed pricing
- Interactive service cards
- Direct navigation to order forms

**Order Form (`pages/order_form.php`)**
- Customer information collection
- Service-specific form validation
- Weight-based pricing calculation

**Order Processing (`pages/simpan_order.php`)**
- Transaction creation with unique order numbers
- Database transaction management
- Success/error notification system

**Order Confirmation (`pages/thanks.php`)**
- Order details display
- Receipt-style layout
- Return navigation options

### 2. Administrative Features

#### Dashboard (`admin/dashboard.php`)
- Order statistics overview
- Recent orders display by service type
- Quick action buttons for order management

#### Order Management (`admin/edit_order.php`)
- Dynamic service configuration
- Status update functionality
- Automatic history migration on completion

#### Transaction History (`admin/riwayat_transaksi.php`)
- Consolidated history view
- Service-specific filtering
- Print functionality integration

#### Invoice System (`admin/cetak.php`)
- Thermal printer-optimized layout
- Dynamic service information
- Professional invoice format

---

## User Interface

### Design System

#### Color Palette
```css
:root {
  --primary-color: #1e3c72;      /* Deep Blue */
  --secondary-color: #2a5298;    /* Medium Blue */
  --accent-color: #4db8ff;       /* Light Blue */
  --light-bg-color: #f8f9fa;     /* Light Gray */
  --text-dark: #343a40;          /* Dark Gray */
}
```

#### Typography
- **Primary Font**: Poppins (Google Fonts)
- **Weights**: 400 (Regular), 500 (Medium), 600 (Semi-Bold), 700 (Bold)
- **Hierarchy**: Clear heading structure with consistent sizing

#### Component Library
- **Cards**: Rounded corners (15px), subtle shadows
- **Buttons**: Gradient backgrounds, hover animations
- **Forms**: Consistent styling with focus states
- **Tables**: Hover effects, clean borders

### Responsive Design
- **Mobile-First**: Bootstrap 5 grid system
- **Breakpoints**: sm (576px), md (768px), lg (992px), xl (1200px)
- **Navigation**: Collapsible mobile menu
- **Cards**: Stacked layout on mobile devices

---

## Admin Panel

### Authentication System
```php
// Session-based authentication
session_start();
if (!isset($_SESSION['admin'])) {
    header('Location: index.php');
    exit();
}
```

### Dashboard Analytics
- **Total Orders**: Aggregated count across all services
- **Service Breakdown**: Individual service statistics
- **Recent Activity**: Latest 5 orders per service type

### Order Management Workflow
1. **View Orders**: Service-specific order lists
2. **Edit Status**: Three-stage status progression
3. **History Migration**: Automatic archival on completion
4. **Delete Orders**: Cascade deletion with transaction integrity

### Service Configuration
```php
$services_config = [
    'cuci_kering' => [
        'table' => 'orders_cuci_kering',
        'history_table' => 'riwayat_cuci_kering'
    ],
    // ... other services
];
```

---

## Security Implementation

### 1. Authentication
- **Session Management**: PHP sessions for admin authentication
- **Login Protection**: Simple username/password validation
- **Access Control**: Route-level authentication checks

### 2. SQL Injection Prevention
```php
// Prepared statements usage
$stmt = $conn->prepare("SELECT * FROM orders_cuci_kering WHERE id = ?");
$stmt->bind_param("i", $id);
$stmt->execute();
```

### 3. Input Validation
- **Server-side Validation**: PHP validation for all form inputs
- **Client-side Validation**: HTML5 form validation
- **Data Sanitization**: `htmlspecialchars()` for output escaping

### 4. Transaction Integrity
```php
$conn->begin_transaction();
try {
    // Multiple database operations
    $conn->commit();
} catch (Exception $e) {
    $conn->rollback();
    die("Error: " . $e->getMessage());
}
```

---

## Code Analysis

### 1. Architecture Patterns

#### Configuration-Driven Design
```php
// Dynamic service configuration
$services_config = [
    'cuci_kering' => [
        'table' => 'orders_cuci_kering',
        'history_table' => 'riwayat_cuci_kering'
    ]
];
```

#### DRY Principle Implementation
- Reusable service configuration arrays
- Common CSS variables and classes
- Shared database connection logic

### 2. Code Quality Features

#### Error Handling
```php
if (!$order) die("Order tidak ditemukan!");

try {
    // Database operations
} catch (Exception $e) {
    $conn->rollback();
    die("Error: " . $e->getMessage());
}
```

#### Input Sanitization
```php
$id = (int)($_GET['id'] ?? 0);
$layanan_nama = trim($_POST['layanan'] ?? '');
echo htmlspecialchars($order['nama']);
```

#### Database Best Practices
- Prepared statements for all queries
- Transaction management for data integrity
- Foreign key constraints for referential integrity

### 3. Performance Optimizations

#### Efficient Queries
```php
// JOIN queries to reduce database calls
$stmt = $conn->prepare("SELECT o.* FROM $table_name o JOIN transaksi t ON o.transaksi_id = t.id WHERE o.id = ?");
```

#### Lazy Loading
- Service-specific data loading
- Pagination-ready structure (LIMIT clauses)

---

## Installation Guide

### Prerequisites
- **XAMPP**: Apache + MySQL + PHP 7.4+
- **Web Browser**: Modern browser with JavaScript support
- **Database**: MySQL 8.0+ or MariaDB 10.4+

### Installation Steps

1. **Download and Setup XAMPP**
   ```bash
   # Download XAMPP from https://www.apachefriends.org/
   # Install and start Apache + MySQL services
   ```

2. **Clone/Copy Project Files**
   ```bash
   # Copy project to XAMPP htdocs directory
   cp -r laundry_website/ C:/xampp/htdocs/
   ```

3. **Database Setup**
   ```sql
   -- Access phpMyAdmin (http://localhost/phpmyadmin)
   -- Import database.sql file
   -- Or run SQL commands manually
   ```

4. **Configuration**
   ```php
   // config/config.php
   $host = 'localhost';
   $user = 'root';
   $pass = '';  // Default XAMPP MySQL password
   $db   = 'laundry_app_db';
   ```

5. **Access Application**
   - **Customer Interface**: `http://localhost/laundry_website/`
   - **Admin Panel**: `http://localhost/laundry_website/admin/`
   - **Default Admin**: username: `admin`, password: `admin`

### Post-Installation Configuration

1. **Change Default Admin Password**
   ```sql
   UPDATE admin SET password = 'new_secure_password' WHERE username = 'admin';
   ```

2. **Update Service Pricing** (if needed)
   ```sql
   UPDATE layanan SET harga_perkg = 10000 WHERE nama_layanan = 'Cuci Kering';
   ```

3. **Configure Company Information**
   - Update contact details in footer sections
   - Replace hero image in `assets/images/`

---

## API Endpoints

### Customer Endpoints

| Endpoint | Method | Description | Parameters |
|----------|--------|-------------|------------|
| `/pages/index.php` | GET | Landing page | - |
| `/pages/order.php` | GET | Service selection | - |
| `/pages/order_form.php` | GET | Order form | `layanan` (service name) |
| `/pages/simpan_order.php` | POST | Process order | Form data |
| `/pages/thanks.php` | GET | Order confirmation | `layanan`, `id` |

### Admin Endpoints

| Endpoint | Method | Description | Parameters |
|----------|--------|-------------|------------|
| `/admin/index.php` | GET/POST | Admin login | `username`, `password` |
| `/admin/dashboard.php` | GET | Admin dashboard | - |
| `/admin/edit_order.php` | GET/POST | Edit order status | `service`, `id` |
| `/admin/riwayat_transaksi.php` | GET | Transaction history | - |
| `/admin/cetak.php` | GET | Print invoice | `service`, `id` |

### Service-Specific Endpoints

| Endpoint | Method | Description | Parameters |
|----------|--------|-------------|------------|
| `/admin/{service}/riwayat.php` | GET | Service history | - |
| `/admin/{service}/delete_order.php` | GET | Delete confirmation | `id` |
| `/admin/{service}/delete_order_action.php` | GET | Execute deletion | `id` |

---

## Future Enhancements

### 1. Technical Improvements

#### Security Enhancements
- **Password Hashing**: Implement bcrypt for admin passwords
- **CSRF Protection**: Add CSRF tokens to forms
- **Rate Limiting**: Implement login attempt limitations
- **HTTPS**: SSL certificate implementation

#### Performance Optimizations
- **Caching**: Implement Redis/Memcached for session storage
- **Database Indexing**: Add indexes for frequently queried columns
- **Image Optimization**: Compress and optimize images
- **Minification**: CSS/JS minification and compression

#### Code Quality
- **PSR Standards**: Implement PSR-4 autoloading
- **Error Logging**: Comprehensive error logging system
- **Unit Testing**: PHPUnit test implementation
- **Code Documentation**: PHPDoc comments

### 2. Feature Enhancements

#### Customer Features
- **User Registration**: Customer account system
- **Order Tracking**: Real-time status updates
- **Payment Integration**: Online payment gateway
- **SMS Notifications**: Order status notifications
- **Rating System**: Service feedback and ratings

#### Admin Features
- **Advanced Analytics**: Revenue and performance metrics
- **Inventory Management**: Supply tracking system
- **Staff Management**: Employee role management
- **Reporting**: Automated report generation
- **API Integration**: Third-party service integrations

#### Mobile Application
- **Progressive Web App**: PWA implementation
- **Mobile App**: Native iOS/Android applications
- **Push Notifications**: Real-time mobile notifications

### 3. Business Logic Enhancements

#### Pricing System
- **Dynamic Pricing**: Time-based and demand-based pricing
- **Discount System**: Coupon and loyalty programs
- **Bulk Pricing**: Volume-based discounts

#### Service Management
- **Service Customization**: Additional service options
- **Pickup Scheduling**: Time slot management
- **Route Optimization**: Delivery route planning

---

## Conclusion

LaundryKu represents a well-architected, scalable laundry management system that successfully balances functionality with usability. The system demonstrates solid software engineering principles including:

- **Separation of Concerns**: Clear distinction between user and admin interfaces
- **Data Integrity**: Robust transaction management and foreign key constraints
- **Security**: Input validation and SQL injection prevention
- **Maintainability**: Configuration-driven design and reusable components
- **User Experience**: Responsive design and intuitive navigation

The modular architecture allows for easy extension and modification, making it suitable for both small laundry businesses and larger operations with multiple service types.

---

**Document Version**: 1.0  
**Last Updated**: December 2024  
**Author**: LaundryKu Development Team  
**Contact**: [Your Contact Information]