# 🚀 Quick Start Checklist

## ✅ Phase 1: Installation (1-2 hours)

### Prerequisites Installation
- [ ] Install Python 3.11 (https://python.org)
- [ ] Add Python to PATH during installation
- [ ] Install SQL Server 2019 Express (FREE) (https://microsoft.com/sql-server)
- [ ] Install SQL Server Management Studio (SSMS)
- [ ] Install Node.js 18+ (https://nodejs.org)
- [ ] Install Visual Studio Code (https://code.visualstudio.com)
- [ ] Install Git (https://git-scm.com)
- [ ] Install Android Studio (https://developer.android.com/studio)

### Database Setup
- [ ] Open SQL Server Management Studio
- [ ] Connect to: `(local)` 
- [ ] Create new database: `harvester_shop`
- [ ] Verify connection works

---

## ✅ Phase 2: Backend Setup (30-45 minutes)

```bash
cd d:\APP\harvester-shop\backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

### Edit `.env` file with credentials:
```
DB_USER=sa
DB_PASSWORD=YourPassword123!
DB_HOST=localhost
```

### Initialize database:
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

**Verify at:** http://localhost:8000/admin

---

## ✅ Phase 3: Frontend Setup (20-30 minutes)

```bash
cd d:\APP\harvester-shop\frontend
npm install
npm start
```

**Verify at:** http://localhost:3000

---

## ✅ Phase 4: Android Setup (15-20 minutes)

1. Open Android Studio
2. File → Open → `d:\APP\harvester-shop\android-app`
3. Wait for Gradle sync (bottom right)
4. Click Run ▶️
5. Select emulator (or create new one)
6. Wait for app to launch

**Verify:** App appears in emulator

---

## ✅ Phase 5: Add Sample Products (10-15 minutes)

### Option A: Quick Script (Recommended)
```bash
cd d:\APP\harvester-shop\backend
python import_products.py sample
```

### Option B: Admin Panel
1. Go to http://localhost:8000/admin
2. Login with superuser credentials
3. Add categories: Harvesters, Tractors, Parts
4. Add products manually

### Option C: Import Your Own Data
1. Prepare CSV file with your products
2. Run: `python import_products.py csv your_file.csv`

---

## ✅ Phase 6: Test All Features

### Website Testing
- [ ] Visit http://localhost:3000
- [ ] Search for products
- [ ] Filter by category
- [ ] Add item to cart
- [ ] View cart

### Mobile App Testing
- [ ] Open app in emulator
- [ ] View featured products
- [ ] Add item to cart
- [ ] Check cart updates

### API Testing
- [ ] Visit http://localhost:8000/api/shop/products/
- [ ] Visit http://localhost:8000/api/shop/categories/
- [ ] Use Postman to test other endpoints

### Admin Dashboard
- [ ] Login at http://localhost:8000/admin
- [ ] View products, orders, users
- [ ] Add/edit products
- [ ] Manage inventory

---

## ✅ Phase 7: Deploy to Azure (Optional - 1-2 hours)

### Create Azure Account
- [ ] Sign up at https://azure.microsoft.com (Free $200 credit)
- [ ] Create resource group: `harvester-rg`

### Deploy Backend
```bash
# Create App Service
az appservice plan create --name harvester-plan --resource-group harvester-rg --sku F1
az webapp create --resource-group harvester-rg --plan harvester-plan --name harvester-api
```

### Deploy Frontend
```bash
# Create Static Web App
az staticwebapp create --name harvester-web --resource-group harvester-rg
cd frontend && npm run build
```

### Deploy Database
```bash
# Create SQL Database
az sql server create --name harvester-db-server --resource-group harvester-rg
az sql db create --resource-group harvester-rg --server harvester-db-server --name harvester_shop
```

---

## 🎯 Success Criteria

After completing all phases, you should have:

✅ Django API running at http://localhost:8000
✅ React website at http://localhost:3000
✅ Android app running in emulator
✅ 5+ sample products in database
✅ Shopping cart functionality working
✅ Admin panel accessible at http://localhost:8000/admin
✅ All platforms can connect and display products

---

## 🐛 Common Issues & Fixes

### "Python not found"
- Add to PATH: Control Panel → Environment Variables
- Restart terminal after adding

### "SQL Server connection failed"
- Start SQL Server: Services → SQL Server
- Check credentials in .env
- Test connection in SSMS first

### "npm ERR! Cannot find module"
```bash
cd frontend
rm -r node_modules
npm install
npm start
```

### "React blank page"
- Clear browser cache (Ctrl+Shift+Delete)
- Check browser console (F12) for errors
- Ensure backend is running

### "Android emulator won't launch"
- Enable virtualization in BIOS
- Restart Android Studio
- Create new emulator device

### "CORS errors"
- Backend running on http://localhost:8000? ✓
- Frontend on http://localhost:3000? ✓
- Check CORS_ALLOWED_ORIGINS in settings.py

---

## 📱 Terminal Commands Reference

### Backend Terminal
```bash
# Activate environment
d:\APP\harvester-shop\backend\venv\Scripts\activate

# Run server
python manage.py runserver

# Create superuser
python manage.py createsuperuser

# Import products
python import_products.py sample

# Make migrations
python manage.py makemigrations
python manage.py migrate

# Open shell
python manage.py shell
```

### Frontend Terminal
```bash
# Navigate to frontend
cd d:\APP\harvester-shop\frontend

# Install packages
npm install

# Start dev server
npm start

# Build for production
npm run build

# Run tests
npm test
```

---

## 📊 Testing Scenarios

### Scenario 1: Customer Browsing
1. Open http://localhost:3000
2. Browse home page
3. Go to Products page
4. Search for "tractor"
5. Filter by category
6. Add product to cart
7. View cart
✅ Should work smoothly

### Scenario 2: Admin Adding Products
1. Go to http://localhost:8000/admin
2. Login
3. Click Products → Add Product
4. Fill details, upload image
5. Click Save
✅ Product appears on homepage/app

### Scenario 3: Mobile Shopping
1. Open Android emulator
2. Launch app
3. See featured products
4. Add item to cart
5. Check cart updates
✅ App should display products

### Scenario 4: Order Creation
1. Add multiple items to cart (website)
2. Click checkout
3. Enter shipping info
4. Create order
5. Check admin dashboard
✅ Order appears in admin

---

## 📸 Screenshots to Take (for portfolio)

- [ ] Homepage with products
- [ ] Product search/filter working
- [ ] Shopping cart
- [ ] Admin dashboard
- [ ] Mobile app in emulator
- [ ] Order confirmation
- [ ] Azure deployment dashboard

---

## 💡 Tips for Success

1. **Keep Terminals Organized**
   - Terminal 1: Django (`python manage.py runserver`)
   - Terminal 2: React (`npm start`)
   - Terminal 3: Android Studio (open separately)

2. **Use Admin Panel First**
   - Test backend by adding products via admin
   - Easier than API testing initially

3. **Browser DevTools**
   - F12 → Network tab to see API calls
   - Console tab for JavaScript errors

4. **Check Migrations**
   - Always run `python manage.py migrate` after code changes
   - Models need migration-serialization sync

5. **Environment Variables**
   - Never commit `.env` file
   - Always use `.env.example` as template

6. **Testing on Phone**
   - Android emulator: Backend at `10.0.2.2:8000`
   - Real phone: Backend at your computer's IP (ipconfig → IPv4)

---

## ⏱️ Timeline Estimate

| Phase | Time | Status |
|-------|------|--------|
| Installation | 1-2 hrs | Setup |
| Backend | 30 min | Development |
| Frontend | 20 min | Development |
| Android | 15 min | Development |
| Products | 15 min | Data |
| Testing | 20 min | Validation |
| Azure | 1-2 hrs | Deployment |
| **Total** | **~4-5 hours** | 🚀 Ready |

---

## 🎉 After Launch

1. **Monitor Performance**
   - Check load times
   - Monitor API response times
   - Track user behavior

2. **Gather Feedback**
   - Get feedback from testers
   - Fix bugs/issues
   - Improve UI/UX

3. **Grow**
   - Add more products
   - Setup payment gateway
   - Add email notifications
   - Expand features

4. **Scale**
   - Upgrade Azure resources as needed
   - Add more features
   - International support
   - Multiple payment methods

---

## 📞 Need Help?

1. **Check Documentation**
   - README.md - Overview
   - SETUP.md - Detailed setup
   - PROJECT_OVERVIEW.md - Full architecture
   - AZURE_DEPLOYMENT.md - Cloud deployment

2. **Check Logs**
   - Backend: Terminal output
   - Frontend: Browser console (F12)
   - Android: Logcat in Android Studio
   - Database: SQL Server logs

3. **Common Resources**
   - Django Docs: https://docs.djangoproject.com/
   - React Docs: https://react.dev/
   - Android Docs: https://developer.android.com/
   - Azure Docs: https://learn.microsoft.com/azure/

---

**Good luck! 🚜 Your family's harvester shop is about to go digital!** 🎉
