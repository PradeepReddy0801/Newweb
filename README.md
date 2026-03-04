# Harvester & Tractor Shop - Full Stack Project

A complete e-commerce solution for your dad's harvester and tractor business, featuring:
- **Backend API**: Django REST Framework with SQL Server
- **Website**: React frontend with Bootstrap
- **Mobile App**: Native Android app with Kotlin & Jetpack Compose

## Project Structure

```
harvester-shop/
├── backend/           # Django REST API
│   ├── harvester_shop/   # Project settings
│   ├── shop/             # Main app with models & APIs
│   ├── manage.py
│   └── requirements.txt
├── frontend/          # React website
│   ├── src/
│   ├── package.json
│   └── public/
└── android-app/       # Android mobile app
    ├── src/
    ├── build.gradle
    └── settings.gradle
```

## Prerequisites

- **Python 3.9+** - For Django backend
- **Node.js 16+** - For React frontend
- **Android Studio** - For Android development
- **SQL Server 2019+** - Database (or SQL Server Express for free)
- **Visual Studio Code** - Code editor

## Quick Start Guide

### 1. Setup Database (SQL Server)

Download and install **SQL Server 2019 Express** (FREE):
https://www.microsoft.com/en-us/sql-server/sql-server-downloads

Create database:
```sql
CREATE DATABASE harvester_shop;
```

### 2. Backend Setup (Django)

```bash
# Navigate to backend
cd harvester-shop/backend

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # On Windows

# Install dependencies
pip install -r requirements.txt

# Create .env file (copy from .env.example)
copy .env.example .env

# Update .env with your SQL Server credentials
# Edit: DB_USER, DB_PASSWORD, DB_HOST

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser for admin dashboard
python manage.py createsuperuser

# Run development server
python manage.py runserver
```

**Backend API**: http://localhost:8000
**Admin Dashboard**: http://localhost:8000/admin

### 3. Frontend Setup (React)

```bash
# Navigate to frontend
cd harvester-shop/frontend

# Install dependencies
npm install

# Start development server
npm start
```

**Website**: http://localhost:3000

### 4. Android App Setup

1. Open **Android Studio**
2. Click "Open Project"
3. Navigate to `harvester-shop/android-app`
4. Wait for Gradle sync
5. Click "Run" or press Shift+F10 to launch emulator

## Database Models

### Products
- Name, description, price
- Brand, model number, condition (new/used/refurbished)
- Category tags, stock levels
- Multiple images support

### Orders
- Order number, status tracking
- Shipping address & details
- Total with tax and shipping
- Order items with quantities

### Shopping Cart
- User-specific carts
- Add/remove/update items
- Cart persistence

### Users & Authentication
- User registration & login
- Customer profiles
- Order history

## API Endpoints

### Products
- `GET /api/shop/products/` - List all products with filters
- `GET /api/shop/products/{id}/` - Get product details
- `GET /api/shop/products/featured/` - Get featured items
- `GET /api/shop/categories/` - List categories

### Shopping Cart
- `GET /api/shop/cart/` - Get user's cart
- `POST /api/shop/cart/add_item/` - Add item to cart
- `POST /api/shop/cart/remove_item/` - Remove item
- `POST /api/shop/cart/update_item/` - Update quantity
- `POST /api/shop/cart/clear/` - Clear entire cart

### Orders
- `GET /api/shop/orders/` - List user's orders
- `POST /api/shop/orders/create_from_cart/` - Create order from cart

## Import Products

### Via Django Admin
1. Login: http://localhost:8000/admin
2. Click "Products" → "Add Product"
3. Fill details and save
4. Upload images

### Via API
Use Postman/Insomnia to POST to `/api/shop/products/`

### Via CSV (Recommended for bulk import)
Create a Python script to parse your CSV and bulk create products.

## Deployment to Azure

### Deploy Backend
```bash
# Install Azure CLI
# Login to Azure
az login

# Create App Service
az appservice plan create --name harvester-shop-plan --resource-group mygroup --sku F1
az webapp create --resource-group mygroup --plan harvester-shop-plan --name harvester-shop-api

# Deploy
cd backend
az webapp deployment source config-zip --resource-group mygroup --name harvester-shop-api --src deployment.zip
```

### Deploy Frontend
```bash
# Build React app
npm run build

# Deploy to Azure Static Web Apps or Blob Storage
```

### Database
- Use **Azure SQL Database** (free tier: 5 DTU)
- Update connection string in settings.py

## Troubleshooting

### "ModuleNotFoundError: No module named 'django'"
```bash
pip install -r requirements.txt
```

### "Cannot connect to SQL Server"
- Check DB_HOST, DB_USER, DB_PASSWORD in .env
- Ensure SQL Server is running
- On Windows, use: `localhost` or `127.0.0.1`

### CORS Errors
Update `CORS_ALLOWED_ORIGINS` in backend/harvester_shop/settings.py

### Android App Connection Issues
- Use `10.0.2.2` as localhost in Android emulator
- Check backend is running: `http://10.0.2.2:8000`

## Free/Budget Tools Used

- ✅ **Python/Django** - Free & Open Source
- ✅ **React** - Free & Open Source
- ✅ **Android Studio** - Free
- ✅ **SQL Server Express** - Free (15GB limit)
- ✅ **Azure App Service** - F1 tier (Free for 12 months)
- ✅ **Azure SQL Database** - Free tier available
- ✅ **Azure DevOps** - Free tier with unlimited public repos

## Next Steps

1. Import your product catalog
2. Test all features across devices
3. Set up Azure deployment
4. Configure payment gateway (Stripe/PayPal)
5. Add email notifications
6. Setup CI/CD pipeline in Azure DevOps
7. Monitor performance & scaling

## Support & Documentation

- **Django**: https://docs.djangoproject.com/
- **Django REST Framework**: https://www.django-rest-framework.org/
- **React**: https://react.dev/
- **Android Jetpack**: https://developer.android.com/jetpack
- **Azure**: https://learn.microsoft.com/en-us/azure/

## License

This project is ready for production use. Modify as needed for your business!
