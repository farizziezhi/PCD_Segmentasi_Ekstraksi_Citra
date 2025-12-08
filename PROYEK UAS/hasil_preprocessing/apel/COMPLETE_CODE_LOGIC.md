# LaundryKu - Complete Code Logic Explanation

## Table of Contents
1. [System Initialization & Configuration](#system-initialization--configuration)
2. [Customer Journey - Complete Logic Flow](#customer-journey---complete-logic-flow)
3. [Admin Operations - Complete Logic Flow](#admin-operations---complete-logic-flow)
4. [Database Logic & Relationships](#database-logic--relationships)
5. [Security Logic Implementation](#security-logic-implementation)
6. [Business Rules & Calculations](#business-rules--calculations)

---

## System Initialization & Configuration

### Database Connection Logic (`config/config.php`)

```php
<?php
$host = 'localhost';    // Database server location
$user = 'root';         // MySQL username (default XAMPP)
$pass = '';             // MySQL password (empty for XAMPP)
$db   = 'laundry_app_db'; // Target database name

// Create MySQLi connection object
$conn = new mysqli($host, $user, $pass, $db);

// Check if connection failed
if ($conn->connect_error) {
    // Stop execution and show error message
    die('Koneksi gagal: ' . $conn->connect_error);
}
?>
```

**Logic Explanation:**
1. **Variable Declaration**: Store database credentials in variables
2. **Connection Creation**: Use MySQLi constructor to establish connection
3. **Error Checking**: Test `connect_error` property for connection failures
4. **Failure Handling**: Use `die()` to stop execution if connection fails
5. **Success State**: If no error, `$conn` object is ready for queries

---

## Customer Journey - Complete Logic Flow

### 1. Landing Page Logic (`pages/index.php`)

#### Page Initialization
```php
<?php 
include('../config/config.php'); 
?>
```

**Logic Flow:**
1. **Include Database**: Load database connection (even though not actively used)
2. **Static Content**: Display hardcoded service information for performance
3. **Navigation Setup**: Prepare links to order system

#### Service Display Logic
```html
<a href="order_form.php?layanan=Cuci Kering" class="btn btn-outline-primary rounded-pill">
    Pesan Layanan Ini
</a>
```

**Logic Explanation:**
1. **Direct Linking**: Each service card links directly to order form
2. **Parameter Passing**: Service name passed via GET parameter `layanan`
3. **URL Encoding**: Spaces in service names handled by browser automatically

---

### 2. Service Selection Logic (`pages/order.php`)

#### Interactive Card Logic
```html
<div class="service-card-new h-100" style="cursor: pointer;" 
     onclick="window.location.href='order_form.php?layanan=Cuci Kering'">
```

**Logic Flow:**
1. **Click Detection**: `onclick` event listener on entire card
2. **JavaScript Navigation**: `window.location.href` changes URL
3. **Parameter Transmission**: Service name embedded in URL
4. **Visual Feedback**: `cursor: pointer` indicates clickability

#### Service Information Logic
```html
<p class="price">Rp 8.000 <span>/ Kg</span></p>
<ul>
  <li><i class="bi bi-check text-success"></i> Proses Cepat 24 Jam</li>
  <li><i class="bi bi-check text-success"></i> Setrika Uap Halus</li>
  <li><i class="bi bi-check text-success"></i> Parfum Tahan Lama</li>
</ul>
```

**Logic Explanation:**
1. **Static Pricing**: Hardcoded prices for fast loading
2. **Feature Lists**: Static feature descriptions per service
3. **Visual Consistency**: Same structure for all service cards

---

### 3. Order Form Logic (`pages/order_form.php`)

#### Service Validation Logic
```php
<?php
// Get service name from URL parameter
$layanan = $_GET['layanan'] ?? '';

// Define allowed services (whitelist approach)
$valid_layanan = ["Cuci Kering", "Cuci Setrika", "Express"];

// Check if requested service is valid
if (!in_array($layanan, $valid_layanan)) {
    // Redirect to service selection if invalid
    header('Location: order.php');
    exit();
}
?>
```

**Logic Flow:**
1. **Parameter Extraction**: Get `layanan` from URL using null coalescing operator
2. **Whitelist Check**: Compare against predefined valid services array
3. **Validation**: Use `in_array()` to check if service exists in whitelist
4. **Security Redirect**: If invalid, redirect to safe page and stop execution
5. **Success Path**: If valid, continue to form display

#### Form Structure Logic
```html
<form method="POST" action="simpan_order.php">
    <input type="hidden" name="layanan" value="<?= htmlspecialchars($layanan) ?>">
    
    <div class="mb-3">
        <label for="nama" class="form-label">Nama Lengkap</label>
        <input type="text" id="nama" name="nama" class="form-control" 
               placeholder="Masukkan nama Anda" required>
    </div>
```

**Logic Explanation:**
1. **Form Method**: POST for secure data transmission
2. **Action Target**: Points to processing script
3. **Hidden Field**: Preserves service selection through form submission
4. **XSS Prevention**: `htmlspecialchars()` escapes special characters
5. **HTML5 Validation**: `required` attribute for client-side validation
6. **Input Types**: Specific types (`tel`, `number`) for better UX and validation

#### Weight Input Logic
```html
<input type="number" id="berat" name="berat" class="form-control" 
       min="1" step="0.1" placeholder="Minimal 1 Kg" required>
```

**Logic Details:**
1. **Number Type**: Ensures numeric input only
2. **Minimum Value**: `min="1"` prevents zero or negative weights
3. **Step Precision**: `step="0.1"` allows decimal weights (0.1 kg precision)
4. **Validation**: `required` ensures field is filled

---

### 4. Order Processing Logic (`pages/simpan_order.php`)

#### Service Configuration System
```php
$services_config = [
    'Cuci Kering'  => ['id' => 1, 'table' => 'orders_cuci_kering',  'prefix' => 'CK'],
    'Cuci Setrika' => ['id' => 2, 'table' => 'orders_cuci_setrika', 'prefix' => 'CS'],
    'Express'      => ['id' => 3, 'table' => 'orders_express',      'prefix' => 'EX']
];
```

**Logic Purpose:**
1. **Configuration Array**: Single source of truth for service definitions
2. **Database Mapping**: Links service names to database tables
3. **ID Mapping**: Maps to `layanan` table primary keys
4. **Prefix System**: Defines order number prefixes for each service
5. **Scalability**: Easy to add new services by extending array

#### Input Processing & Validation Logic
```php
// Extract and sanitize form data
$layanan_nama = trim($_POST['layanan'] ?? '');
$nama = trim($_POST['nama'] ?? '');
$hp = trim($_POST['hp'] ?? '');
$alamat = trim($_POST['alamat'] ?? '');
$berat = (float)($_POST['berat'] ?? 0);

// Comprehensive validation check
if (empty($layanan_nama) || empty($nama) || empty($hp) || 
    empty($alamat) || $berat <= 0 || !isset($services_config[$layanan_nama])) {
    $msg = "error";
} else {
    // Proceed with order processing
}
```

**Logic Breakdown:**
1. **Null Coalescing**: `??` provides default values for missing POST data
2. **String Sanitization**: `trim()` removes leading/trailing whitespace
3. **Type Casting**: `(float)` ensures numeric weight value
4. **Empty Checks**: Validate all required fields are not empty
5. **Numeric Validation**: Ensure weight is positive number
6. **Service Validation**: Check if service exists in configuration
7. **Error Flag**: Set error message for any validation failure

#### Transaction Management Logic
```php
// Get service configuration
$layanan_id = $services_config[$layanan_nama]['id'];

// Start database transaction
$conn->begin_transaction();

try {
    // STEP 1: Create master transaction record
    $stmt_transaksi = $conn->prepare("INSERT INTO transaksi (layanan_id, no_pesanan) VALUES (?, NULL)");
    $stmt_transaksi->bind_param("i", $layanan_id);
    $stmt_transaksi->execute();
    $transaksi_id = $conn->insert_id;
    
    // Check if transaction creation succeeded
    if ($transaksi_id == 0) throw new Exception("Gagal membuat record transaksi.");

    // STEP 2: Generate unique order number
    $prefix = $services_config[$layanan_nama]['prefix'];
    $no_pesanan = $prefix . "-" . date("Ymd") . "-" . str_pad($transaksi_id, 4, "0", STR_PAD_LEFT);
    
    // Update transaction with order number
    $stmt_update_no = $conn->prepare("UPDATE transaksi SET no_pesanan = ? WHERE id = ?");
    $stmt_update_no->bind_param("si", $no_pesanan, $transaksi_id);
    $stmt_update_no->execute();

    // STEP 3: Calculate total price
    $layanan_info = $conn->query("SELECT harga_perkg FROM layanan WHERE id = $layanan_id")->fetch_assoc();
    $total = $berat * $layanan_info['harga_perkg'];
    
    // STEP 4: Insert detailed order information
    $table_name = $services_config[$layanan_nama]['table'];
    $stmt_order = $conn->prepare(
        "INSERT INTO $table_name (transaksi_id, no_pesanan, nama, hp, alamat, berat, total) VALUES (?, ?, ?, ?, ?, ?, ?)"
    );
    $stmt_order->bind_param("issssdi", $transaksi_id, $no_pesanan, $nama, $hp, $alamat, $berat, $total);
    $stmt_order->execute();
    $order_id = $stmt_order->insert_id;

    // If all operations successful, commit transaction
    $conn->commit();
    
    // Set success variables for notification
    $msg = "success";
    $no_pesanan_untuk_notif = $no_pesanan;
    $layanan_nama_untuk_notif = $layanan_nama;
    $order_id_untuk_notif = $order_id;

} catch (Exception $e) {
    // If any operation fails, rollback all changes
    $conn->rollback();
    $msg = "error";
}
```

**Transaction Logic Explanation:**

**Step 1 - Master Record Creation:**
1. **Service ID Lookup**: Get service ID from configuration array
2. **Transaction Start**: `begin_transaction()` starts atomic operation
3. **Master Insert**: Create record in `transaksi` table with service reference
4. **ID Capture**: `insert_id` gets auto-generated transaction ID
5. **Failure Check**: Throw exception if ID is 0 (insert failed)

**Step 2 - Order Number Generation:**
1. **Prefix Extraction**: Get service-specific prefix from configuration
2. **Date Component**: `date("Ymd")` creates YYYYMMDD format
3. **Sequence Padding**: `str_pad()` creates 4-digit padded sequence number
4. **Format Assembly**: Combine prefix, date, and sequence (e.g., "CK-20241215-0001")
5. **Master Update**: Update transaction record with generated order number

**Step 3 - Price Calculation:**
1. **Price Lookup**: Query `layanan` table for current price per kg
2. **Calculation**: Multiply weight by price per kg
3. **Dynamic Pricing**: Allows price changes without code modification

**Step 4 - Detail Record Creation:**
1. **Table Selection**: Use configuration to determine target table
2. **Complete Insert**: Store all order details in service-specific table
3. **Foreign Key**: Link to master transaction via `transaksi_id`
4. **Order ID Capture**: Get service-specific order ID for confirmation page

**Transaction Control:**
1. **Success Path**: `commit()` makes all changes permanent
2. **Failure Path**: `rollback()` undoes all changes if any step fails
3. **Exception Handling**: Any database error triggers rollback
4. **Atomic Operation**: All-or-nothing approach ensures data integrity

#### Order Number Generation Algorithm
```php
$prefix = $services_config[$layanan_nama]['prefix'];  // "CK", "CS", or "EX"
$date_part = date("Ymd");                            // "20241215"
$sequence = str_pad($transaksi_id, 4, "0", STR_PAD_LEFT); // "0001"
$no_pesanan = $prefix . "-" . $date_part . "-" . $sequence;
// Result: "CK-20241215-0001"
```

**Algorithm Logic:**
1. **Service Prefix**: Identifies service type (CK/CS/EX)
2. **Date Stamp**: YYYYMMDD format for chronological sorting
3. **Sequence Number**: 4-digit padded auto-increment ID
4. **Uniqueness**: Combination ensures globally unique order numbers
5. **Readability**: Human-readable format for customer reference

#### Success/Error Notification Logic
```javascript
document.addEventListener("DOMContentLoaded", function() {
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
});
```

**Notification Logic:**
1. **DOM Ready**: Wait for page load before showing popup
2. **PHP-JS Integration**: PHP variables embedded in JavaScript
3. **Success Flow**: Show success message with order number, then redirect
4. **Error Flow**: Show error message, then return to previous page
5. **User Experience**: Modal popups provide clear feedback
6. **URL Encoding**: `urlencode()` handles special characters in service names

---

### 5. Order Confirmation Logic (`pages/thanks.php`)

#### Parameter Validation Logic
```php
$layanan = $_GET['layanan'] ?? '';
$id      = (int)($_GET['id'] ?? 0);

// Service to table mapping
$mapping = [
    "Cuci Kering"  => "orders_cuci_kering",
    "Cuci Setrika" => "orders_cuci_setrika",
    "Express"      => "orders_express",
];

// Validate service parameter
if (!isset($mapping[$layanan])) {
    die("Layanan tidak valid!");
}

$table = $mapping[$layanan];
```

**Logic Flow:**
1. **Parameter Extraction**: Get service name and order ID from URL
2. **Type Safety**: Cast ID to integer to prevent SQL injection
3. **Service Mapping**: Map service names to database table names
4. **Validation**: Check if service exists in mapping array
5. **Error Handling**: Stop execution if invalid service
6. **Table Selection**: Set target table for query

#### Order Data Retrieval Logic
```php
// Secure database query using prepared statement
$stmt = $conn->prepare("SELECT * FROM $table WHERE id = ?");
$stmt->bind_param("i", $id);
$stmt->execute();
$result = $stmt->get_result();
$order = $result->fetch_assoc();

// Check if order exists
if (!$order) {
    die("Data pesanan tidak ditemukan!");
}
```

**Security Logic:**
1. **Prepared Statement**: Prevents SQL injection attacks
2. **Parameter Binding**: Safely insert user input into query
3. **Type Specification**: "i" indicates integer parameter
4. **Existence Check**: Verify order exists before displaying
5. **Error Handling**: Stop execution if order not found

#### Display Logic
```html
<table class="table table-bordered">
  <tbody>
    <tr>
      <th>No Pesanan</th>
      <td><strong><?= htmlspecialchars($order['no_pesanan']); ?></strong></td>
    </tr>
    <tr>
      <th>Total Tagihan</th>
      <td>Rp <?= number_format($order['total'], 0, ',', '.'); ?></td>
    </tr>
  </tbody>
</table>
```

**Display Logic:**
1. **XSS Prevention**: `htmlspecialchars()` escapes HTML characters
2. **Number Formatting**: `number_format()` adds thousand separators
3. **Currency Display**: Indonesian Rupiah format with dots as separators

---

## Admin Operations - Complete Logic Flow

### 1. Admin Authentication Logic (`admin/index.php`)

#### Login Processing Logic
```php
if ($_SERVER['REQUEST_METHOD'] == 'POST') {
    // Get form data
    $username = $_POST['username'];
    $password = $_POST['password'];

    // Query database for matching credentials
    $result = $conn->query("SELECT * FROM admin WHERE username='$username' AND password='$password'");
    
    if ($result->num_rows > 0) {
        // Login successful - create session
        $_SESSION['admin'] = $username;
        header('Location: dashboard.php');
        exit;
    } else {
        // Login failed - set error message
        $error = "Login gagal! Username atau password salah.";
    }
}
```

**Logic Flow:**
1. **Method Check**: Only process POST requests (form submissions)
2. **Data Extraction**: Get username and password from form
3. **Database Query**: Search for matching credentials in admin table
4. **Result Check**: Count returned rows to verify match
5. **Success Path**: Create session variable and redirect to dashboard
6. **Failure Path**: Set error message for display
7. **Session Security**: Store username in session for authentication

**Security Issue**: This code is vulnerable to SQL injection. Should use prepared statements.

#### Session Management Logic
```php
session_start();
if (!isset($_SESSION['admin'])) {
    header('Location: index.php');
    exit();
}
```

**Authentication Logic:**
1. **Session Start**: Initialize or resume PHP session
2. **Session Check**: Verify admin session variable exists
3. **Access Control**: Redirect to login if not authenticated
4. **Execution Stop**: `exit()` prevents further code execution

---

### 2. Dashboard Logic (`admin/dashboard.php`)

#### Statistics Calculation Logic
```php
// Count orders in each service table
$totalCuciKering   = $conn->query("SELECT COUNT(*) as total FROM orders_cuci_kering")->fetch_assoc()['total'] ?? 0;
$totalCuciSetrika  = $conn->query("SELECT COUNT(*) as total FROM orders_cuci_setrika")->fetch_assoc()['total'] ?? 0;
$totalExpress      = $conn->query("SELECT COUNT(*) as total FROM orders_express")->fetch_assoc()['total'] ?? 0;

// Calculate total across all services
$totalOrder = $totalCuciKering + $totalCuciSetrika + $totalExpress;
```

**Logic Explanation:**
1. **Individual Counts**: Query each service table for order count
2. **Null Safety**: `?? 0` provides default value if query fails
3. **Aggregation**: Sum individual counts for total orders
4. **Real-time Data**: Queries execute on each page load for current data

#### Recent Orders Logic
```php
// Get 5 most recent orders from each service
$ordersCuciKering  = $conn->query("SELECT * FROM orders_cuci_kering ORDER BY id DESC LIMIT 5");
$ordersCuciSetrika = $conn->query("SELECT * FROM orders_cuci_setrika ORDER BY id DESC LIMIT 5");
$ordersExpress     = $conn->query("SELECT * FROM orders_express ORDER BY id DESC LIMIT 5");
```

**Query Logic:**
1. **Ordering**: `ORDER BY id DESC` shows newest orders first
2. **Limiting**: `LIMIT 5` restricts results for performance
3. **Service Separation**: Separate queries for each service type

#### Status Badge Logic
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

**Function Logic:**
1. **Case Normalization**: `strtolower()` handles case variations
2. **Switch Statement**: Maps status values to HTML badges
3. **CSS Classes**: Different classes for visual distinction
4. **Default Case**: Handles unexpected status values safely
5. **XSS Prevention**: `htmlspecialchars()` in default case

---

### 3. Order Management Logic (`admin/edit_order.php`)

#### Service Configuration Logic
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

**Configuration Logic:**
1. **Service Mapping**: Links service keys to database tables
2. **Table Pairs**: Each service has active and history tables
3. **Scalability**: Easy to add new services
4. **Consistency**: Same structure for all services

#### Parameter Validation Logic
```php
$service_key = $_GET['service'] ?? '';
$id = (int)($_GET['id'] ?? 0);

if (!array_key_exists($service_key, $services_config)) die("Layanan tidak valid!");

$config = $services_config[$service_key];
$table_name = $config['table'];
```

**Validation Flow:**
1. **Parameter Extraction**: Get service and ID from URL
2. **Type Safety**: Cast ID to integer
3. **Service Validation**: Check if service exists in configuration
4. **Error Handling**: Stop execution if invalid service
5. **Configuration Lookup**: Get table names for service

#### Order Retrieval Logic
```php
// Join query to ensure data integrity
$stmt = $conn->prepare("SELECT o.* FROM $table_name o JOIN transaksi t ON o.transaksi_id = t.id WHERE o.id = ?");
$stmt->bind_param("i", $id);
$stmt->execute();
$result = $stmt->get_result();
$order = $result->fetch_assoc();

if (!$order) die("Order tidak ditemukan!");
```

**Query Logic:**
1. **JOIN Operation**: Ensures order has valid transaction reference
2. **Prepared Statement**: Prevents SQL injection
3. **Data Integrity**: JOIN validates foreign key relationship
4. **Existence Check**: Verify order exists before proceeding

#### Status Update Logic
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

        // Check if order is being completed
        if ($status === "Diantar") {
            // Move to history and delete from active orders
            // [History migration logic here]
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

**Status Update Flow:**
1. **Form Check**: Only process POST requests
2. **Data Extraction**: Get new status from form
3. **Transaction Start**: Begin atomic operation
4. **Status Update**: Update order status in database
5. **Completion Check**: Special handling for "Diantar" status
6. **History Migration**: Move completed orders to history
7. **Transaction Control**: Commit or rollback based on success
8. **Redirect**: Return to dashboard with status message

#### History Migration Logic
```php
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
```

**Migration Logic:**
1. **Trigger Condition**: Only when status is "Diantar"
2. **Default Values**: Assume full payment (uang_bayar = total, kembalian = 0)
3. **Status Change**: Set history status to "Lunas"
4. **Data Copy**: Transfer all order data to history table
5. **Timestamp**: Use NOW() for completion time
6. **Cleanup**: Remove order from active table
7. **Atomicity**: All operations within same transaction

---

### 4. Transaction History Logic (`admin/riwayat_transaksi.php`)

#### Reusable Function Logic
```php
function generateHistoryTable($title, $icon, $resultSet, $viewAllLink) {
    echo '<div class="card data-card mb-4">';
    echo '<div class="card-header">';
    echo '<span><i class="bi ' . $icon . ' me-2"></i>' . htmlspecialchars($title) . '</span>';
    echo '<a href="' . $viewAllLink . '" class="btn btn-sm btn-outline-primary">Lihat Semua <i class="bi bi-arrow-right-short"></i></a>';
    echo '</div>';
    
    // Table structure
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

**Function Logic:**
1. **Parameter Flexibility**: Accepts title, icon, data, and link
2. **HTML Generation**: Builds complete table structure
3. **Data Iteration**: Loops through result set
4. **XSS Prevention**: Escapes all output data
5. **Number Formatting**: Formats currency display
6. **Empty State**: Handles case with no data
7. **Reusability**: Same function for all service types

#### Function Usage Logic
```php
// Get recent history from each service
$riwayat_ck = $conn->query("SELECT * FROM riwayat_cuci_kering ORDER BY id DESC LIMIT 5");
$riwayat_cs = $conn->query("SELECT * FROM riwayat_cuci_setrika ORDER BY id DESC LIMIT 5");
$riwayat_ex = $conn->query("SELECT * FROM riwayat_express ORDER BY id DESC LIMIT 5");

// Generate tables using reusable function
generateHistoryTable('Riwayat Cuci Kering', 'bi-sun', $riwayat_ck, 'cuci_kering/riwayat.php');
generateHistoryTable('Riwayat Cuci Setrika', 'bi-stars', $riwayat_cs, 'cuci_setrika/riwayat.php');
generateHistoryTable('Riwayat Express', 'bi-lightning-charge', $riwayat_ex, 'express/riwayat.php');
```

**Usage Logic:**
1. **Data Queries**: Get recent history for each service
2. **Function Calls**: Pass service-specific parameters
3. **DRY Principle**: Avoid code duplication
4. **Consistent Display**: Same format for all services

---

### 5. Invoice Printing Logic (`admin/cetak.php`)

#### Service Resolution Logic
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

$config = $services_config[$service_key];
$history_table = $config['history_table'];
$display_name = $config['display_name'];
```

**Resolution Logic:**
1. **Service Configuration**: Map service keys to table and display names
2. **Parameter Validation**: Validate service and ID parameters
3. **Configuration Lookup**: Get table and display name for service
4. **Error Handling**: Stop execution if invalid service

#### Data Retrieval Logic
```php
$stmt = $conn->prepare("SELECT * FROM $history_table WHERE id = ?");
$stmt->bind_param("i", $id);
$stmt->execute();
$result = $stmt->get_result();
$transaksi = $result->fetch_assoc();

if (!$transaksi) {
    die("Data transaksi tidak ditemukan!");
}
```

**Retrieval Logic:**
1. **Prepared Statement**: Secure query execution
2. **Parameter Binding**: Safe ID parameter handling
3. **Existence Check**: Verify transaction exists
4. **Error Handling**: Stop if transaction not found

#### Print Optimization Logic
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

```html
<body onload="window.print()">
```

**Print Logic:**
1. **CSS Media Query**: Special styles for print output
2. **Layout Optimization**: Remove shadows and borders for printing
3. **Auto-Print**: Automatically trigger print dialog on page load
4. **Thermal Printer**: Optimized for receipt printers

---

### 6. Delete Order Logic (`admin/{service}/delete_order_action.php`)

#### Cascade Deletion Logic
```php
$order_id = (int)($_GET['id'] ?? 0);
$table_name = 'orders_cuci_kering'; // Service-specific table

if ($order_id === 0) {
    die("ID Order tidak valid.");
}

$conn->begin_transaction();
try {
    // Get transaction ID from service-specific order
    $stmt_get_id = $conn->prepare("SELECT transaksi_id FROM $table_name WHERE id = ?");
    $stmt_get_id->bind_param("i", $order_id);
    $stmt_get_id->execute();
    $result = $stmt_get_id->get_result();
    $order = $result->fetch_assoc();

    if ($order) {
        $transaksi_id_to_delete = $order['transaksi_id'];

        // Delete master transaction (cascades to service tables via foreign keys)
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

**Deletion Logic:**
1. **Parameter Validation**: Ensure valid order ID
2. **Transaction Start**: Begin atomic operation
3. **ID Lookup**: Get master transaction ID from service order
4. **Cascade Delete**: Delete master record, let foreign keys handle rest
5. **Transaction Control**: Commit or rollback based on success
6. **Redirect**: Return to dashboard with success message

**Cascade Strategy**: Delete parent record and rely on database foreign key constraints to automatically delete child records.

---

## Database Logic & Relationships

### Foreign Key Cascade Logic

```sql
CONSTRAINT fk_order_ck_transaksi
  FOREIGN KEY (transaksi_id) REFERENCES transaksi(id)
  ON DELETE CASCADE
```

**Cascade Logic:**
1. **Parent-Child Relationship**: `transaksi` is parent, `orders_*` are children
2. **Automatic Cleanup**: Deleting parent automatically deletes children
3. **Data Integrity**: Prevents orphaned records
4. **Simplified Deletion**: Only need to delete master record

### Transaction ID Generation Logic

```sql
-- Auto-increment in transaksi table
id INT AUTO_INCREMENT PRIMARY KEY
```

**ID Logic:**
1. **Sequential Generation**: Database automatically assigns next number
2. **Uniqueness**: Primary key constraint ensures no duplicates
3. **Order Number Base**: Transaction ID becomes part of order number
4. **Referential Integrity**: Used as foreign key in service tables

---

## Security Logic Implementation

### SQL Injection Prevention Logic

#### Prepared Statement Pattern
```php
// SECURE: Using prepared statements
$stmt = $conn->prepare("SELECT * FROM orders_cuci_kering WHERE id = ?");
$stmt->bind_param("i", $id);
$stmt->execute();

// VULNERABLE: Direct string concatenation (found in admin login)
$result = $conn->query("SELECT * FROM admin WHERE username='$username' AND password='$password'");
```

**Security Logic:**
1. **Parameter Separation**: SQL and data kept separate
2. **Type Binding**: Specify parameter types ("i" for integer, "s" for string)
3. **Automatic Escaping**: Database driver handles special characters
4. **Injection Prevention**: Malicious input cannot alter query structure

### XSS Prevention Logic

```php
// Output escaping
echo htmlspecialchars($order['nama']);
echo htmlspecialchars($order['no_pesanan']);

// Number formatting (safe for numeric data)
echo number_format($order['total'], 0, ',', '.');
```

**XSS Logic:**
1. **Output Escaping**: Convert HTML special characters to entities
2. **Context Awareness**: Different escaping for different contexts
3. **Consistent Application**: Escape all user-generated content
4. **Safe Functions**: Use functions that don't interpret HTML

### Input Validation Logic

```php
// Type casting for security
$id = (int)($_GET['id'] ?? 0);
$berat = (float)($_POST['berat'] ?? 0);

// Whitelist validation
$valid_layanan = ["Cuci Kering", "Cuci Setrika", "Express"];
if (!in_array($layanan, $valid_layanan)) {
    header('Location: order.php');
    exit();
}
```

**Validation Logic:**
1. **Type Casting**: Force expected data types
2. **Whitelist Approach**: Only allow known good values
3. **Range Checking**: Validate numeric ranges
4. **Redirect on Failure**: Send to safe page if validation fails

---

## Business Rules & Calculations

### Pricing Calculation Logic

```php
// Get current price from database
$layanan_info = $conn->query("SELECT harga_perkg FROM layanan WHERE id = $layanan_id")->fetch_assoc();

// Calculate total price
$total = $berat * $layanan_info['harga_perkg'];
```

**Calculation Logic:**
1. **Dynamic Pricing**: Prices stored in database, not hardcoded
2. **Real-time Lookup**: Get current price at order time
3. **Simple Multiplication**: Weight × Price per kg
4. **Flexibility**: Easy to change prices without code changes

### Status Progression Logic

```
Proses → Selesai → Diantar → [History Archive]
```

**Status Rules:**
1. **Linear Progression**: Orders move through defined stages
2. **No Backwards Movement**: Cannot revert to previous status
3. **Completion Trigger**: "Diantar" status triggers archival
4. **History Preservation**: Completed orders moved to history tables

### Order Number Format Logic

```
Format: [PREFIX]-[YYYYMMDD]-[SEQUENCE]
Examples:
- CK-20241215-0001 (Cuci Kering)
- CS-20241215-0002 (Cuci Setrika)  
- EX-20241215-0003 (Express)
```

**Format Rules:**
1. **Service Identification**: Prefix identifies service type
2. **Date Grouping**: Orders grouped by date
3. **Sequential Numbering**: Unique sequence within system
4. **Human Readable**: Easy for customers to reference
5. **Sortable**: Chronological sorting by format

This comprehensive code logic explanation covers every aspect of how your LaundryKu system works, from user interactions to database operations, security measures, and business rules.