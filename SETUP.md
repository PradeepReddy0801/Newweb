# Setup Instructions for Developers

## Step 1: Install Required Software

### Windows Setup

1. **Python 3.11**
   - Download from: https://www.python.org/downloads/
   - ✅ Check "Add Python to PATH"
   - Install

2. **SQL Server 2019 Express (FREE)**
   - Download: https://www.microsoft.com/en-us/sql-server/sql-server-downloads
   - Choose Express Edition
   - Install with default settings
   - Download SQL Server Management Studio (SSMS) to manage databases

3. **Node.js 18+**
   - Download from: https://nodejs.org/
   - Choose LTS version
   - Install with default settings

4. **Visual Studio Code**
   - Download from: https://code.visualstudio.com/
   - Install

5. **Android Studio**
   - Download from: https://developer.android.com/studio
   - Follow installation wizard
   - Install recommended components

6. **Git**
   - Download from: https://git-scm.com/
   - Install with default settings

## Step 2: Configure SQL Server Database

### Using SQL Server Management Studio (SSMS)

1. Open **SQL Server Management Studio**
2. Connect to: `(local)` or `localhost`
3. Right-click "Databases" → "New Database"
4. Name: `harvester_shop`
5. Click "OK"

Or run this query:
```sql
CREATE DATABASE harvester_shop;
GO
USE harvester_shop;
GO
```

## Step 3: Backend Setup

```bash
# Navigate to backend folder
cd d:\APP\harvester-shop\backend

# Create Python virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install Python packages
pip install -r requirements.txt

# Create .env file
copy .env.example .env

# Edit .env with your credentials:
# DB_USER=sa
# DB_PASSWORD=YourPassword123!
# DB_HOST=localhost
# DB_PORT=1433
```

**Edit the .env file:**
- Open with Notepad or VS Code
- Update SQL Server credentials
- Save

**Run Django migrations:**
```bash
python manage.py makemigrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser
# Username: admin
# Email: admin@example.com
# Password: (choose a password)

# Start Django server
python manage.py runserver
```

✅ **Backend ready**: http://localhost:8000
✅ **Admin panel**: http://localhost:8000/admin

## Step 4: Frontend Setup

```bash
# In new terminal, navigate to frontend
cd d:\APP\harvester-shop\frontend

# Install dependencies
npm install

# Start React development server
npm start
```

✅ **Frontend ready**: http://localhost:3000

## Step 5: Android App Setup

1. Open **Android Studio**
2. File → Open → Select `d:\APP\harvester-shop\android-app`
3. Click "Open"
4. Wait for Gradle to sync (bottom right)
5. Click "Run" (▶️) or press Shift+F10
6. Select "Android Emulator" → Create or choose device
7. Click "OK"

✅ **App ready**: Opens in Android emulator

## Step 6: Add Sample Products

### Quick Method - Admin Panel

1. Go to http://localhost:8000/admin
2. Login with admin credentials
3. Click "Categories" → "Add Category"
4. Add: "Harvesters", "Tractors", "Parts"
5. Click "Products" → "Add Product"
6. Fill in details and save

### Sample Product Data

**Category**: Harvesters
- **Product**: CLAAS Combine Harvester
  - Price: $85,000
  - Brand: CLAAS
  - Model: LEXION 770
  - Condition: New
  - Stock: 5

**Category**: Tractors  
- **Product**: John Deere Tractor
  - Price: $45,000
  - Brand: John Deere
  - Model: 7R 330
  - Condition: Used
  - Stock: 3

## Testing the Full Stack

### Test Product Listing
1. Website: http://localhost:3000 → See products
2. Mobile: Open in Android emulator → See products

### Test Search & Filter
1. Website: Search for "Tractor"
2. Filter by Category: "Tractors"

### Test Add to Cart
1. Click "Add to Cart" on any product
2. Check cart is updated

### Test Orders
1. Complete purchase flow
2. Check order in admin panel

## Troubleshooting

### Django Won't Start
```bash
# Make sure virtual environment is activated
venv\Scripts\activate

# Check Python installation
python --version

# Reinstall packages
pip install -r requirements.txt
```

### "Cannot connect to database"
1. Check SQL Server is running (Services app)
2. Verify credentials in .env file
3. Test connection in SSMS first

### React won't start
```bash
# Clear cache
rd /s /q node_modules
npm install
npm start
```

### Android emulator issues
- Ensure AMD/Intel virtualization is enabled in BIOS
- Try creating a new emulator device
- Check Android SDK is installed

## Environment Variables (.env)

Create `.env` in backend folder with:
```
DEBUG=True
SECRET_KEY=your-secret-key-change-this
ALLOWED_HOSTS=localhost,127.0.0.1

# Database
DB_ENGINE=mssql
DB_NAME=harvester_shop
DB_USER=sa
DB_PASSWORD=YourPassword123!
DB_HOST=localhost
DB_PORT=1433

# CORS
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8000
```

## Development Workflow

1. **Terminal 1**: Django backend
```bash
cd d:\APP\harvester-shop\backend
venv\Scripts\activate
python manage.py runserver
```

2. **Terminal 2**: React frontend
```bash
cd d:\APP\harvester-shop\frontend
npm start
```

3. **Terminal 3**: Android emulator
- Run from Android Studio

## Azure Setup (Optional)

After local testing, deploy to Azure:

```bash
# Install Azure CLI
# https://learn.microsoft.com/en-us/cli/azure/install-azure-cli

# Login
az login

# Follow README.md deployment instructions
```

## Next: Import Your Products

You mentioned you have product data on your laptop. Here's how to import:

1. **CSV Format** (Recommended)
   - Column headers: name, description, price, brand, model_number, category, stock, condition
   - Use admin panel bulk upload or create Python script

2. **Via Admin Panel**
   - Login to http://localhost:8000/admin
   - Click Products → Add Product
   - Fill in details manually

3. **Via API**
   - Use Postman to POST products to `/api/shop/products/`

## Ready to Go! 🚜

Your app is now set up and ready for development. Test everything locally before deploying to Azure.

Got questions? Check:
- Django docs: https://docs.djangoproject.com/
- React docs: https://react.dev/
- Android docs: https://developer.android.com/
