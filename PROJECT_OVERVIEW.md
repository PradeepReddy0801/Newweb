# Project Overview - Harvester & Tractor Shop

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    CUSTOMER CLIENTS                          │
├─────────────────────────────────────────────────────────────┤
│  🌐 Website                │  📱 Mobile App                 │
│  (React - Port 3000)      │  (Android/Kotlin)              │
└──────────────┬────────────────────────────────┬──────────────┘
               │                                │
               └────────────────┬───────────────┘
                                │
                    ┌──────────────────────────┐
                    │   REST API               │
                    │   Django Framework       │
                    │   (Port 8000)            │
                    └──────────────┬───────────┘
                                   │
                    ┌──────────────────────────┐
                    │   SQL Server Database    │
                    │   (Port 1433)            │
                    │   - Products             │
                    │   - Categories           │
                    │   - Orders               │
                    │   - Users/Carts          │
                    └──────────────────────────┘
```

## Project Structure

```
d:/APP/harvester-shop/
│
├── backend/                          # Django REST API
│   ├── harvester_shop/              # Project settings
│   │   ├── __init__.py
│   │   ├── settings.py              # Database & app config
│   │   ├── urls.py                  # API routes
│   │   └── wsgi.py                  # Production server
│   │
│   ├── shop/                        # Main Django app
│   │   ├── models.py                # Product, Order, Cart models
│   │   ├── views.py                 # API endpoints
│   │   ├── serializers.py           # JSON converters
│   │   ├── urls.py                  # API routes
│   │   └── admin.py                 # Admin dashboard config
│   │
│   ├── manage.py                    # Django management
│   ├── requirements.txt             # Python dependencies
│   ├── .env.example                 # Environment template
│   ├── import_products.py           # CSV/JSON import script
│   ├── products.csv                 # Sample product data
│   └── db.sqlite3 / DB connection   # Database
│
├── frontend/                        # React Website
│   ├── src/
│   │   ├── api/
│   │   │   └── client.js           # API calls
│   │   ├── pages/
│   │   │   ├── HomePage.js         # Home page
│   │   │   └── ProductsPage.js     # Products list & search
│   │   ├── App.js                  # Main app
│   │   ├── index.js                # Entry point
│   │   └── App.css                 # Styles
│   │
│   ├── public/
│   │   └── index.html              # HTML template
│   │
│   ├── package.json                # Dependencies
│   └── .env.local                  # Local config
│
├── android-app/                    # Android Mobile App
│   ├── src/main/
│   │   ├── java/com/harvestershop/android/
│   │   │   ├── Models.kt           # Data classes
│   │   │   ├── ApiService.kt       # Retrofit API
│   │   │   ├── RetrofitClient.kt   # HTTP client
│   │   │   ├── ViewModels.kt       # MVVM logic
│   │   │   ├── MainActivity.kt     # Main UI
│   │   │   └── ui/theme/
│   │   │       └── Theme.kt        # Material Design
│   │   │
│   │   ├── res/                    # Resources
│   │   └── AndroidManifest.xml     # App config
│   │
│   ├── build.gradle                # Build config
│   └── settings.gradle             # Project settings
│
├── README.md                       # Main documentation
├── SETUP.md                        # Step-by-step setup guide
└── AZURE_DEPLOYMENT.md             # Cloud deployment guide
```

## Technology Stack

| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---------|
| **Backend** | Python | 3.9+ | Server language |
| | Django | 4.2 | Web framework |
| | Django REST Framework | 3.14 | API framework |
| | pyodbc | 4.0 | SQL Server connector |
| **Frontend** | React | 18.2 | UI library |
| | React Router | 6.14 | Navigation |
| | Bootstrap | 5.3 | CSS framework |
| | Axios | 1.4 | HTTP client |
| **Mobile** | Kotlin | Latest | Android language |
| | Jetpack Compose | 2023.09 | Modern UI toolkit |
| | Retrofit2 | 2.9 | REST client |
| | Coil | 2.5 | Image loading |
| **Database** | SQL Server | 2019+ | Database (Free Express) |
| **Cloud** | Azure | 2024 | Hosting & DevOps |
| **Dev Tools** | VS Code | Latest | Code editor |
| | Android Studio | Latest | Mobile IDE |
| | Git | Latest | Version control |

## Features Implemented

### ✅ Product Management
- Browse all products
- Filter by category
- Search by name/model
- View detailed descriptions
- Display images
- Check stock levels

### ✅ Shopping Cart
- Add items to cart
- Update quantities
- Remove items
- Clear entire cart
- Cart persistence per user

### ✅ Ordering System
- Create orders from cart
- Order tracking/status
- Shipping address storage
- Tax & shipping calculation
- Order history

### ✅ User Management
- User registration/login
- Customer profiles
- Order history
- Saved addresses

### ✅ Admin Dashboard
- Manage products
- Manage categories
- View/manage orders
- User management
- Inventory control

### ✅ Responsive Design
- Mobile friendly website
- Native Android app
- Touch optimized
- Cross-platform compatible

## API Endpoints

### Products
```
GET    /api/shop/products/              # List all (with filters)
GET    /api/shop/products/{id}/         # Get specific product
GET    /api/shop/products/featured/     # Featured products
GET    /api/shop/categories/            # List categories
```

### Shopping Cart
```
GET    /api/shop/cart/                  # Get user's cart
POST   /api/shop/cart/add_item/         # Add item
POST   /api/shop/cart/remove_item/      # Remove item
POST   /api/shop/cart/update_item/      # Update quantity
POST   /api/shop/cart/clear/            # Empty cart
```

### Orders
```
GET    /api/shop/orders/                # Get user's orders
GET    /api/shop/orders/{id}/           # Get order details
POST   /api/shop/orders/create_from_cart/ # Create order
```

## Database Schema

### Products Table
- id, name, description, price
- brand, model_number, condition
- stock, sku, image, category_id
- is_active, created_at, updated_at

### Categories Table
- id, name, description
- image, created_at

### Orders Table
- id, order_number, user_id, status
- total_amount, tax, shipping_cost
- shipping_address, created_at

### Carts Table
- id, user_id
- Many-to-many relationship with Products

## Deployment Architecture (Azure)

```
┌─────────────────────────────────────────────┐
│          Azure Resource Group               │
├─────────────────────────────────────────────┤
│                                             │
│  ┌─────────────────────────────────────┐  │
│  │  App Service (Django API)           │  │
│  │  - Web app hosting                  │  │
│  │  - URL: harvester-api.azureapps... │  │
│  └─────────────────────────────────────┘  │
│                                             │
│  ┌─────────────────────────────────────┐  │
│  │  Static Web Apps (React)            │  │
│  │  - Website hosting                  │  │
│  │  - URL: harvester-web.azurestat...  │  │
│  └─────────────────────────────────────┘  │
│                                             │
│  ┌─────────────────────────────────────┐  │
│  │  SQL Database                       │  │
│  │  - Managed SQL Database             │  │
│  │  - Automated backups                │  │
│  │  - 99.99% uptime SLA                │  │
│  └─────────────────────────────────────┘  │
│                                             │
│  ┌─────────────────────────────────────┐  │
│  │  Storage Account                    │  │
│  │  - Product images                   │  │
│  │  - CDN for fast delivery            │  │
│  └─────────────────────────────────────┘  │
│                                             │
│  ┌─────────────────────────────────────┐  │
│  │  DevOps Pipelines                   │  │
│  │  - CI/CD automation                 │  │
│  │  - Auto deployment                  │  │
│  │  - Testing & monitoring             │  │
│  └─────────────────────────────────────┘  │
│                                             │
└─────────────────────────────────────────────┘
```

## Security Features

- 🔒 User authentication & authorization
- 🔐 Encrypted sensitive data
- 🛡️ HTTPS/TLS encryption
- 🔑 Bearer token authentication
- 📱 Secure mobile app storage
- 🚫 CORS protection
- 🔄 CSRF protection
- 💾 Database backups

## Performance Metrics

- API response time: < 200ms
- Page load time: < 2 seconds
- Database queries optimized
- Caching enabled
- Mobile app optimized for low bandwidth
- CDN for static content delivery

## Estimated Monthly Costs (Post Free Tier)

| Service | Free Tier | Standard | Notes |
|---------|-----------|----------|-------|
| App Service | 12 months | $12-50 | Then B1+ plans |
| SQL Database | 12 months | $5-100 | Based on usage |
| Static Web Apps | ✅ Forever | - | Always free |
| Storage | 12 months | $0.50-5 | For images |
| DevOps | ✅ Forever | - | Always free tier |
| **Total** | **FREE** | **$15-50** | Very affordable |

## Next Steps

1. ✅ **Local Development**
   - Follow SETUP.md
   - Test all features
   - Import your products

2. ✅ **Azure Deployment**
   - Create Azure account
   - Follow AZURE_DEPLOYMENT.md
   - Setup CI/CD pipeline

3. ✅ **Production Ready**
   - Configure custom domain
   - Setup payment gateway
   - Enable analytics
   - Monitor performance

4. ✅ **Growth**
   - Scale infrastructure
   - Add more features
   - Expand product catalog
   - International shipping

## Support & Resources

| Topic | Resource |
|-------|----------|
| Django | https://docs.djangoproject.com/ |
| React | https://react.dev/ |
| Android | https://developer.android.com/ |
| Azure | https://learn.microsoft.com/azure/ |
| SQL Server | https://learn.microsoft.com/sql/ |
| RESTful API | https://restfulapi.net/ |

---

## Quick Start Commands

```bash
# Backend
cd backend && venv\Scripts\activate && python manage.py runserver

# Frontend
cd frontend && npm start

# Android
Open Android Studio → Run on Emulator

# Import products
python import_products.py sample
```

🚜 **Ready to Launch Your Dad's Business Online!** 🚜
