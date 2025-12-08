# LaundryKu - Detailed Code Analysis & Implementation

## Table of Contents
1. [Customer Service Endpoints](#customer-service-endpoints)
2. [Admin Service Endpoints](#admin-service-endpoints)
3. [Database Operations](#database-operations)
4. [Security Implementation](#security-implementation)
5. [Business Logic Flow](#business-logic-flow)
6. [Error Handling](#error-handling)

---

## Customer Service Endpoints

### 1. Landing Page Service (`pages/index.php`)

#### Code Structure Analysis
```php
<?php 
include('../config/config.php'); 
?>
```
**Purpose**: Establishes database connection for potential dynamic content loading.

#### Key Implementation Features

**Service Display Logic**:
```html
<div class="col-lg-4 col-md-6">
  <div class="service-card-new">
    <div class="icon"><i class="bi bi-sun"></i></div>
    <h5 class="my-3">Cuci Kering</h5>
    <p class="price">Rp 8.000 <span>/ Kg</span></p>
    <ul>
      <li><i class="bi bi-check text-success"></i> Proses Cepat 24 Jam</li>
      <li><i class="bi bi-check text-success"></i> Setrika Uap Halus</li>
      <li><i class="bi bi-check text-success"></i> Parfum Tahan Lama</li>
    </ul>
    <a href="order_form.php?layanan=Cuci Kering" class="btn btn-outline-primary rounded-pill">Pesan Layanan Ini</a>
  </div>
</div>
```

**Analysis**:
- **Static Content**: Services are hardcoded for performance
- **URL Parameters**: Service name passed via GET parameter `layanan`
- **Responsive Design**: Bootstrap grid system with breakpoints
- **Call-to-Action**: Direct links to order forms with service pre-selection

---

### 2. Service Selection Service (`pages/order.php`)

#### Code Implementation
```php
<?php include('../config/config.php'); ?>
```

#### Interactive Service Cards
```html
<div class="service-card-new h-100" style="cursor: pointer;" 
     onclick="window.location.href='order_form.php?layanan=Cuci Kering'">
  <div class="icon"><i class="bi bi-sun"></i></div>
  <h5 class="my-3">Cuci Kering</h5>
  <p class="price">Rp 8.000 <span>/ Kg</span></p>
  <!-- Service features list -->
  <div class="mt-auto">
    <span class="btn btn-brand-nav">Pilih Layanan Ini</span>
  </div>
</div>
```

**Key Features**:
- **JavaScript Navigation**: `onclick` events for card interaction
- **Flexbox Layout**: `h-100` and `mt-auto` for equal height cards
- **Service Encoding**: URL encoding for service names with spaces

---

### 3. Order Form Service (`pages/order_form.php`)

#### Service Validation Logic
```php
<?php
$layanan = $_GET['layanan'] ?? '';
$valid_layanan = ["Cuci Kering", "Cuci Setrika", "Express"];

if (!in_array($layanan, $valid_layanan)) {
    header('Location: order.php');
    exit();
}
?>
```

**Security Analysis**:
- **Input Validation**: Whitelist approach for service validation
- **Null Coalescing**: `??` operator for safe parameter handling
- **Redirect Protection**: Automatic redirect for invalid services

#### Form Implementation
```html
<form method="POST" action="simpan_order.php">
  <input type="hidden" name="layanan" value="<?= htmlspecialchars($layanan) ?>">
  
  <div class="mb-3">
    <label for="nama" class="form-label">Nama Lengkap</label>
    <input type="text" id="nama" name="nama" class="form-control" 
           placeholder="Masukkan nama Anda" required>
  </div>
  
  <div class="mb-3">
    <label for="hp" class="form-label">No. Handphone (WhatsApp)</label>
    <input type="tel" id="hp" name="hp" class="form-control" 
           placeholder="Contoh: 081234567890" required>
  </div>
  
  <div class="mb-3">
    <label for="alamat" class="form-label">Alamat Penjemputan</label>
    <textarea id="alamat" name="alamat" class="form-control" rows="3" 
              placeholder="Masukkan alamat lengkap" required></textarea>
  </div>
  
  <div class="mb-4">
    <label for="berat" class="form-label">Perkiraan Berat (Kg)</label>
    <input type="number" id="berat" name="berat" class="form-control" 
           min="1" step="0.1" placeholder="Minimal 1 Kg" required>
  </div>
  
  <button type="submit" class="btn btn-brand-nav">
    Kirim Pesanan <i class="bi bi-send-fill"></i>
  </button>
</form>
```

**Form Security Features**:
- **XSS Prevention**: `htmlspecialchars()` for output escaping
- **HTML5 Validation**: `required`, `min`, `step` attributes
- **Input Types**: Specific input types (`tel`, `number`) for better UX

---

### 4. Order Processing Service (`pages/simpan_order.php`)

#### Service Configuration System
```php
$services_config = [
    'Cuci Kering'  => ['id' => 1, 'table' => 'orders_cuci_kering',  'prefix' => 'CK'],
    'Cuci Setrika' => ['id' => 2, 'table' => 'orders_cuci_setrika', 'prefix' => 'CS'],
    'Express'      => ['id' => 3, 'table' => 'orders_express',      'prefix' => 'EX']
];
```

**Design Pattern**: Configuration-driven architecture for scalability.

#### Input Validation & Sanitization
```php
$layanan_nama = trim($_POST['layanan'] ?? '');
$nama = trim($_POST['nama'] ?? '');
$hp = trim($_POST['hp'] ?? '');
$alamat = trim($_POST['alamat'] ?? '');
$berat = (float)($_POST['berat'] ?? 0);

if (empty($layanan_nama) || empty($nama) || empty($hp) || 
    empty($alamat) || $berat <= 0 || !isset($services_config[$layanan_nama])) {
    $msg = "error";
}
```

**Validation Strategy**:
- **Type Casting**: `(float)` for numeric validation
- **Whitespace Removal**: `trim()` for clean data
- **Comprehensive Checks**: Multiple validation conditions

#### Transaction Management System
```php
$conn->begin_transaction();
try {
    // STEP 1: Create master transaction record
    $stmt_transaksi = $conn->prepare("INSERT INTO transaksi (layanan_id, no_pesanan) VALUES (?, NULL)");
    $stmt_transaksi->bind_param("i", $layanan_id);
    $stmt_transaksi->execute();
    $transaksi_id = $conn->insert_id;
    
    if ($transaksi_id == 0) throw new Exception("Gagal membuat record transaksi.");

    // STEP 2: Generate unique order number
    $prefix = $services_config[$layanan_nama]['prefix'];
    $no_pesanan = $prefix . "-" . date("Ymd") . "-" . str_pad($transaksi_id, 4, "0", STR_PAD_LEFT);
    
    $stmt_update_no = $conn->prepare("UPDATE transaksi SET no_pesanan = ? WHERE id = ?");
    $stmt_update_no->bind_param("si", $no_pesanan, $transaksi_id);
    $stmt_update_no->execute();

    // STEP 3: Calculate total and save detailed order
    $layanan_info = $conn->query("SELECT harga_perkg FROM layanan WHERE id = $layanan_id")->fetch_assoc();
    $total = $berat * $layanan_info['harga_perkg'];
    $table_name = $services_config[$layanan_nama]['table'];
    
    $stmt_order = $conn->prepare(
        "INSERT INTO $table_name (transaksi_id, no_pesanan, nama, hp, alamat, berat, total) VALUES (?, ?, ?, ?, ?, ?, ?)"
    );
    $stmt_order->bind_param("issssdi", $transaksi_id, $no_pesanan, $nama, $hp, $alamat, $berat, $total);
    $stmt_order->execute();
    $order_id = $stmt_order->insert_id;

    $conn->commit();
    $msg = "success";
    
} catch (Exception $e) {
    $conn->rollback();
    $msg = "error";
}
```

**Transaction Analysis**:
- **ACID Compliance**: Full transaction rollback on any failure
- **Unique ID Generation**: Auto-increment with formatted order numbers
- **Dynamic Table Operations**: Service-specific table insertion
- **Price Calculation**: Real-time pricing from database

#### Order Number Generation Algorithm
```php
$prefix = $services_config[$layanan_nama]['prefix'];  // CK, CS, or EX
$no_pesanan = $prefix . "-" . date("Ymd") . "-" . str_pad($transaksi_id, 4, "0", STR_PAD_LEFT);
// Example: CK-20241215-0001
```

**Format**: `[SERVICE_PREFIX]-[YYYYMMDD]-[SEQUENCE_NUMBER]`

#### Success/Error Notification System
```javascript
<?php if ($msg == "success") { ?>
    Swal.fire({
        icon: 'success',
        title: 'Pesanan Berhasil!',
        html: 'Pesanan Anda sudah masuk ke sistem.<br>Nomor Pesanan: <strong><?= $no_pesanan_untuk_notif; ?></strong>',
        confirmButtonText: 'OK'
    }).then(() => {
        window.location.href = "thanks.php?layanan=<?= urlencode($layanan_nama_untuk_notif); ?>&id=<?= $order_id_untuk_notif; ?>";
    });
<?php } elseif ($msg == "error") { ?>
    Swal.fire({
        icon: 'error',
        title: 'Gagal!',
        text: 'Terjadi kesalahan saat menyimpan pesanan. Pastikan semua data terisi.',
        confirmButtonText: 'Coba Lagi'
    }).then(() => {
        window.history.back();
    });
<?php } ?>
```

**Notification Features**:
- **SweetAlert2 Integration**: Modern popup notifications
- **Dynamic Content**: PHP variables in JavaScript
- **Navigation Control**: Automatic redirection on success

---

### 5. Order Confirmation Service (`pages/thanks.php`)

#### Parameter Validation & Security
```php
$layanan = $_GET['layanan'] ?? '';
$id      = (int)($_GET['id'] ?? 0);

$mapping = [
    "Cuci Kering"  => "orders_cuci_kering",
    "Cuci Setrika" => "orders_cuci_setrika",
    "Express"      => "orders_express",
];

if (!isset($mapping[$layanan])) {
    die("Layanan tidak valid!");
}

$table = $mapping[$layanan];
```

#### Secure Database Query
```php
$stmt = $conn->prepare("SELECT * FROM $table WHERE id = ?");
$stmt->bind_param("i", $id);
$stmt->execute();
$result = $stmt->get_result();
$order = $result->fetch_assoc();

if (!$order) {
    die("Data pesanan tidak ditemukan!");
}
```

**Security Features**:
- **Type Casting**: `(int)` prevents SQL injection
- **Prepared Statements**: Parameterized queries
- **Data Validation**: Existence checks before display

---

## Admin Service Endpoints

### 1. Admin Authentication Service (`admin/index.php`)

#### Login Processing Logic
```php
if ($_SERVER['REQUEST_METHOD'] == 'POST') {
    $username = $_POST['username'];
    $password = $_POST['password'];

    $result = $conn->query("SELECT * FROM admin WHERE username='$username' AND password='$password'");
    if ($result->num_rows > 0) {
        $_SESSION['admin'] = $username;
        header('Location: dashboard.php');
        exit;
    } else {
        $error = "Login gagal! Username atau password salah.";
    }
}
```

**Security Note**: This implementation has SQL injection vulnerability. Should be:
```php
$stmt = $conn->prepare("SELECT * FROM admin WHERE username = ? AND password = ?");
$stmt->bind_param("ss", $username, $password);
```

---

### 2. Dashboard Service (`admin/dashboard.php`)

#### Statistics Calculation
```php
$totalCuciKering   = $conn->query("SELECT COUNT(*) as total FROM orders_cuci_kering")->fetch_assoc()['total'] ?? 0;
$totalCuciSetrika  = $conn->query("SELECT COUNT(*) as total FROM orders_cuci_setrika")->fetch_assoc()['total'] ?? 0;
$totalExpress      = $conn->query("SELECT COUNT(*) as total FROM orders_express")->fetch_assoc()['total'] ?? 0;
$totalOrder        = $totalCuciKering + $totalCuciSetrika + $totalExpress;
```

#### Recent Orders Query
```php
$ordersCuciKering  = $conn->query("SELECT * FROM orders_cuci_kering ORDER BY id DESC LIMIT 5");
$ordersCuciSetrika = $conn->query("SELECT * FROM orders_cuci_setrika ORDER BY id DESC LIMIT 5");
$ordersExpress     = $conn->query("SELECT * FROM orders_express ORDER BY id DESC LIMIT 5");
```

#### Status Badge Helper Function
```php
function getStatusBadge($status) {
    switch (strtolower($status)) {
        case 'menunggu penjemputan':
            return '<span class="badge status-waiting">Menunggu Penjemputan</span>';
        case 'diproses':
            return '<span class="badge status-processing">Diproses</span>';
        case 'selesai':
            return '<span class="badge status-completed">Selesai</span>';
        default:
            return '<span class="badge status-default">' . htmlspecialchars($status) . '</span>';
    }
}
```

---

### 3. Order Management Service (`admin/edit_order.php`)

#### Dynamic Service Configuration
```php
$services_config = [
    'cuci_kering' => [
        'table' => 'orders_cuci_kering',
        'history_table' => 'riwayat_cuci_kering'
    ],
    'cuci_setrika' => [
        'table' => 'orders_cuci_setrika',
        'history_table' => 'riwayat_cuci_setrika'
    ],
    'express' => [
        'table' => 'orders_express',
        'history_table' => 'riwayat_express'
    ]
];
```

#### Parameter Validation
```php
$service_key = $_GET['service'] ?? '';
$id = (int)($_GET['id'] ?? 0);

if (!array_key_exists($service_key, $services_config)) die("Layanan tidak valid!");

$config = $services_config[$service_key];
$table_name = $config['table'];
```

#### Order Data Retrieval with JOIN
```php
$stmt = $conn->prepare("SELECT o.* FROM $table_name o JOIN transaksi t ON o.transaksi_id = t.id WHERE o.id = ?");
$stmt->bind_param("i", $id);
$stmt->execute();
$result = $stmt->get_result();
$order = $result->fetch_assoc();
```

**JOIN Analysis**: Ensures data integrity by verifying transaction relationship.

#### Status Update with History Migration
```php
if ($_SERVER['REQUEST_METHOD'] == 'POST') {
    $status = $_POST['status'];
    $transaksi_id = $order['transaksi_id']; 

    $conn->begin_transaction();
    try {
        // Update status in active order table
        $update_stmt = $conn->prepare("UPDATE $table_name SET status=? WHERE id=?");
        $update_stmt->bind_param("si", $status, $id);
        $update_stmt->execute();

        if ($status === "Diantar") {
            $history_table = $config['history_table'];
            $status_riwayat = "Lunas";
            $uang_bayar_default = $order['total'];
            $kembalian_default = 0;
            
            // Insert into history table
            $history_stmt = $conn->prepare(
                "INSERT INTO $history_table (transaksi_id, no_pesanan, nama, berat, total, uang_bayar, kembalian, status, created_at)
                 VALUES (?, ?, ?, ?, ?, ?, ?, ?, NOW())"
            );
            $history_stmt->bind_param("isssiiis", 
                $transaksi_id, $order['no_pesanan'], $order['nama'], $order['berat'], $order['total'], 
                $uang_bayar_default, $kembalian_default, $status_riwayat
            );
            $history_stmt->execute();

            // Delete from active orders
            $delete_stmt = $conn->prepare("DELETE FROM $table_name WHERE id = ?");
            $delete_stmt->bind_param("i", $id);
            $delete_stmt->execute();
        }
        
        $conn->commit();
        header('Location: dashboard.php?status=updated');
        exit();

    } catch (Exception $e) {
        $conn->rollback();
        die("Error saat memindahkan data: " . $e->getMessage());
    }
}
```

**Business Logic Analysis**:
- **Status Progression**: Proses → Selesai → Diantar
- **Automatic Archival**: "Diantar" status triggers history migration
- **Data Integrity**: Transaction ensures atomic operation
- **Default Values**: Automatic payment calculation (assumes full payment)

---

### 4. Transaction History Service (`admin/riwayat_transaksi.php`)

#### Reusable Table Generation Function
```php
function generateHistoryTable($title, $icon, $resultSet, $viewAllLink) {
    echo '<div class="card data-card mb-4">';
    echo '<div class="card-header">';
    echo '<span><i class="bi ' . $icon . ' me-2"></i>' . htmlspecialchars($title) . '</span>';
    echo '<a href="' . $viewAllLink . '" class="btn btn-sm btn-outline-primary">Lihat Semua <i class="bi bi-arrow-right-short"></i></a>';
    echo '</div>';
    echo '<div class="table-responsive">';
    echo '<table class="table table-hover mb-0">';
    echo '<thead><tr><th>No Pesanan</th><th>Nama</th><th>Total</th><th>Status</th></tr></thead>';
    echo '<tbody>';

    if ($resultSet->num_rows > 0) {
        while ($row = $resultSet->fetch_assoc()) {
            echo '<tr>';
            echo '<td><strong>' . htmlspecialchars($row['no_pesanan']) . '</strong></td>';
            echo '<td>' . htmlspecialchars($row['nama']) . '</td>';
            echo '<td>Rp ' . number_format($row['total'], 0, ',', '.') . '</td>';
            echo '<td><span class="badge status-completed">' . htmlspecialchars($row['status']) . '</span></td>';
            echo '</tr>';
        }
    } else {
        echo '<tr><td colspan="4" class="text-center py-3">Belum ada riwayat transaksi.</td></tr>';
    }

    echo '</tbody></table></div></div>';
}
```

**Function Usage**:
```php
generateHistoryTable('Riwayat Cuci Kering', 'bi-sun', $riwayat_ck, 'cuci_kering/riwayat.php');
generateHistoryTable('Riwayat Cuci Setrika', 'bi-stars', $riwayat_cs, 'cuci_setrika/riwayat.php');
generateHistoryTable('Riwayat Express', 'bi-lightning-charge', $riwayat_ex, 'express/riwayat.php');
```

**DRY Principle**: Single function handles all service types with parameters.

---

### 5. Invoice Printing Service (`admin/cetak.php`)

#### Service Configuration Validation
```php
$services_config = [
    'cuci_kering' => [
        'history_table' => 'riwayat_cuci_kering',
        'display_name' => 'Cuci Kering'
    ],
    'cuci_setrika' => [
        'history_table' => 'riwayat_cuci_setrika',
        'display_name' => 'Cuci Setrika'
    ],
    'express' => [
        'history_table' => 'riwayat_express',
        'display_name' => 'Express'
    ]
];

$service_key = $_GET['service'] ?? '';
$id = (int)($_GET['id'] ?? 0);

if (!array_key_exists($service_key, $services_config)) {
    die("Layanan tidak valid!");
}
```

#### Print-Optimized CSS
```css
@media print {
  body { margin: 0; background: #fff; }
  .invoice-container {
    box-shadow: none;
    border: none;
    margin: 0;
    padding: 5mm;
    width: 100%;
  }
}
```

#### Auto-Print JavaScript
```html
<body onload="window.print()">
```

---

### 6. Delete Order Services (`admin/{service}/delete_order_action.php`)

#### Cascade Deletion Logic
```php
$conn->begin_transaction();
try {
    // Get transaction ID from service-specific table
    $stmt_get_id = $conn->prepare("SELECT transaksi_id FROM $table_name WHERE id = ?");
    $stmt_get_id->bind_param("i", $order_id);
    $stmt_get_id->execute();
    $result = $stmt_get_id->get_result();
    $order = $result->fetch_assoc();

    if ($order) {
        $transaksi_id_to_delete = $order['transaksi_id'];

        // Delete master transaction (cascades to service tables)
        $stmt_delete = $conn->prepare("DELETE FROM transaksi WHERE id = ?");
        $stmt_delete->bind_param("i", $transaksi_id_to_delete);
        $stmt_delete->execute();
    }
    
    $conn->commit();
    header("Location: ../dashboard.php?msg=delete_success");
    exit();

} catch (Exception $e) {
    $conn->rollback();
    die("Gagal menghapus order: " . $e->getMessage());
}
```

**Cascade Strategy**: Delete master record, let foreign key constraints handle service-specific deletion.

---

## Database Operations

### 1. Connection Management (`config/config.php`)

```php
<?php
$host = 'localhost';
$user = 'root';
$pass = '';
$db   = 'laundry_app_db';
$conn = new mysqli($host, $user, $pass, $db);
if ($conn->connect_error) {
    die('Koneksi gagal: ' . $conn->connect_error);
}
?>
```

**Analysis**:
- **MySQLi Extension**: Object-oriented approach
- **Error Handling**: Immediate termination on connection failure
- **Global Connection**: Single connection instance across application

### 2. Prepared Statement Patterns

#### Standard Query Pattern
```php
$stmt = $conn->prepare("SELECT * FROM table_name WHERE id = ?");
$stmt->bind_param("i", $id);
$stmt->execute();
$result = $stmt->get_result();
$data = $result->fetch_assoc();
```

#### Insert with Auto-Increment Retrieval
```php
$stmt = $conn->prepare("INSERT INTO table_name (column1, column2) VALUES (?, ?)");
$stmt->bind_param("ss", $value1, $value2);
$stmt->execute();
$new_id = $conn->insert_id;
```

#### Dynamic Table Operations
```php
$table_name = $config['table'];
$stmt = $conn->prepare("UPDATE $table_name SET status=? WHERE id=?");
```

**Security Note**: Table names cannot be parameterized, so validation is crucial.

---

## Security Implementation

### 1. Input Validation Patterns

#### GET Parameter Validation
```php
$service_key = $_GET['service'] ?? '';
$id = (int)($_GET['id'] ?? 0);

if (!array_key_exists($service_key, $services_config)) die("Layanan tidak valid!");
```

#### POST Data Sanitization
```php
$nama = trim($_POST['nama'] ?? '');
$berat = (float)($_POST['berat'] ?? 0);

if (empty($nama) || $berat <= 0) {
    $msg = "error";
}
```

#### Output Escaping
```php
echo htmlspecialchars($order['nama']);
echo number_format($order['total'], 0, ',', '.');
```

### 2. Session Management

#### Authentication Check Pattern
```php
session_start();
if (!isset($_SESSION['admin'])) {
    header('Location: index.php');
    exit();
}
```

#### Session Creation
```php
if ($result->num_rows > 0) {
    $_SESSION['admin'] = $username;
    header('Location: dashboard.php');
    exit;
}
```

---

## Business Logic Flow

### 1. Order Processing Workflow

```
Customer Order → Validation → Transaction Creation → Order Number Generation → Database Storage → Confirmation
```

#### Detailed Flow Analysis:

1. **Form Submission** (`order_form.php` → `simpan_order.php`)
2. **Input Validation** (Service type, required fields, data types)
3. **Service Configuration Lookup** (Dynamic table and pricing)
4. **Transaction Initialization** (`BEGIN TRANSACTION`)
5. **Master Record Creation** (`transaksi` table)
6. **Order Number Generation** (Format: PREFIX-YYYYMMDD-SEQUENCE)
7. **Price Calculation** (Weight × Service Rate)
8. **Detail Record Creation** (Service-specific table)
9. **Transaction Commit** (All-or-nothing approach)
10. **Success Notification** (SweetAlert2 popup)
11. **Redirect to Confirmation** (`thanks.php`)

### 2. Status Management Workflow

```
Proses → Selesai → Diantar → History Archive
```

#### Implementation Details:

1. **Status Update** (Admin selects new status)
2. **Conditional Logic** (Check if status is "Diantar")
3. **History Migration** (Copy to history table with payment info)
4. **Active Record Deletion** (Remove from active orders)
5. **Transaction Integrity** (Rollback on any failure)

---

## Error Handling

### 1. Database Error Handling

#### Transaction Rollback Pattern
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

#### Connection Error Handling
```php
if ($conn->connect_error) {
    die('Koneksi gagal: ' . $conn->connect_error);
}
```

### 2. Application Error Handling

#### Validation Error Responses
```php
if (!$order) die("Order tidak ditemukan!");
if (!array_key_exists($service_key, $services_config)) die("Layanan tidak valid!");
```

#### User-Friendly Error Messages
```javascript
Swal.fire({
    icon: 'error',
    title: 'Gagal!',
    text: 'Terjadi kesalahan saat menyimpan pesanan. Pastikan semua data terisi.',
    confirmButtonText: 'Coba Lagi'
}).then(() => {
    window.history.back();
});
```

---

## Performance Considerations

### 1. Query Optimization

#### Efficient JOINs
```php
$stmt = $conn->prepare("SELECT o.* FROM $table_name o JOIN transaksi t ON o.transaksi_id = t.id WHERE o.id = ?");
```

#### Limited Result Sets
```php
$orders = $conn->query("SELECT * FROM orders_cuci_kering ORDER BY id DESC LIMIT 5");
```

### 2. Code Efficiency

#### Configuration-Driven Architecture
- Single configuration array handles multiple services
- Reduces code duplication
- Enables easy service addition

#### Reusable Functions
- `generateHistoryTable()` function eliminates HTML duplication
- `getStatusBadge()` centralizes status display logic

---

This detailed code analysis provides line-by-line explanations of how each service and endpoint works in your LaundryKu system, including security considerations, business logic implementation, and performance optimizations.