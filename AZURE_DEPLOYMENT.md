# Azure DevOps & Deployment Guide

## Azure DevOps Setup

### 1. Create Azure DevOps Project

1. Go to https://dev.azure.com
2. Create new organization
3. Create new project: `harvester-shop`
4. Choose Git as version control

### 2. Push Code to Azure Repos

```bash
cd d:\APP\harvester-shop

# Initialize git
git init
git add .
git commit -m "Initial commit"

# Add Azure remote
git remote add origin https://dev.azure.com/[your-org]/harvester-shop/_git/harvester-shop
git push -u origin main
```

## CI/CD Pipeline

### Create azure-pipelines.yml

Backend pipeline:
```yaml
trigger:
  - main

pool:
  vmImage: 'windows-latest'

steps:
- task: UsePythonVersion@0
  inputs:
    versionSpec: '3.11'

- script: |
    python -m pip install --upgrade pip
    pip install -r backend/requirements.txt
  displayName: 'Install dependencies'

- script: |
    cd backend
    python manage.py test
  displayName: 'Run tests'

- task: PublishBuildArtifacts@1
  inputs:
    pathToPublish: 'backend'
    artifactName: 'django-app'
```

Frontend pipeline:
```yaml
- task: NodeTool@0
  inputs:
    versionSpec: '18.x'

- script: |
    cd frontend
    npm install
    npm run build
  displayName: 'Build React app'

- task: PublishBuildArtifacts@1
  inputs:
    pathToPublish: 'frontend/build'
    artifactName: 'react-build'
```

## Azure Resources Setup

### Free Tier Resources

1. **App Service Plan (F1 - Free)**
   ```bash
   az appservice plan create \
     --name harvester-plan \
     --resource-group harvester-rg \
     --sku F1 \
     --is-linux
   ```

2. **Web App for Django**
   ```bash
   az webapp create \
     --resource-group harvester-rg \
     --plan harvester-plan \
     --name harvester-api \
     --runtime "PYTHON|3.11"
   ```

3. **SQL Database (Free tier)**
   ```bash
   az sql server create \
     --name harvester-db-server \
     --resource-group harvester-rg \
     --admin-user sqladmin \
     --admin-password YourPassword123!

   az sql db create \
     --resource-group harvester-rg \
     --server harvester-db-server \
     --name harvester_shop \
     --edition Basic
   ```

4. **Static Web Apps for React (Free tier)**
   ```bash
   az staticwebapp create \
     --name harvester-web \
     --resource-group harvester-rg \
     --source https://dev.azure.com/[org]/harvester-shop \
     --branch main \
     --location "West US"
   ```

## Environment Variables in Azure

### Azure App Service - Django

Settings → Configuration → Add these app settings:
```
DEBUG                    = False
SECRET_KEY               = [generate-random-key]
ALLOWED_HOSTS            = harvester-api.azurewebsites.net
DB_ENGINE                = mssql
DB_NAME                  = harvester_shop
DB_USER                  = sqladmin
DB_PASSWORD              = YourPassword123!
DB_HOST                  = harvester-db-server.database.windows.net
DB_PORT                  = 1433
CORS_ALLOWED_ORIGINS     = https://harvester-web.azurestaticapps.net
```

## Monitoring & Logs

Check deployment logs:
```bash
# View Django logs
az webapp log tail --resource-group harvester-rg --name harvester-api

# View deployment status
az webapp deployment show --resource-group harvester-rg --name harvester-api
```

## Cost Estimation (Monthly)

- App Service (F1): **FREE** (12 months)
- SQL Database (Basic): **~$5-15**
- Static Web Apps: **FREE**
- **Total: ~$5-15/month after free tier**

## Scaling Plan

As your shop grows:
- Upgrade to B1 App Service (~$12/month)
- Standard SQL database (~$50-100/month)
- Add Azure CDN for images (~$0.20/GB)
- Add Azure Cosmos DB for analytics (optional)

## Backup & Disaster Recovery

### Database Backups
```bash
# Automated daily backups included in Basic tier
# Retention: 7 days

# Manual backup
az sql db op list --resource-group harvester-rg --server harvester-db-server
```

### Code Backups
- All code in Azure Repos (git)
- Local backups on your computer

## Domain & SSL

1. Add custom domain to Static Web Apps
2. Azure provides FREE SSL certificate
3. Point your DNS to Azure App Service

## Performance Optimization

- Enable caching in Django
- Use Azure CDN for static files
- Optimize database queries
- Compress images in Pillow

## Next Steps

1. Create/login to Azure account
2. Run setup commands above
3. Push code to Azure Repos
4. Create CI/CD pipeline
5. Monitor first deployment
6. Test all features in production
7. Setup alerts & monitoring

## Useful Azure Commands

```bash
# Create resource group
az group create --name harvester-rg --location westus

# List all resources
az resource list --resource-group harvester-rg

# Get connection string for App Service
az webapp config connection-string show --resource-group harvester-rg --name harvester-api

# Check deployment logs
az webapp deployment log show --resource-group harvester-rg --name harvester-api
```

## Support

- Azure DevOps: https://dev.azure.com
- Azure Portal: https://portal.azure.com
- Azure CLI Docs: https://learn.microsoft.com/en-us/cli/azure/
