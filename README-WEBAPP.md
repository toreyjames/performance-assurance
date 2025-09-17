# OT Performance Assurance - Webapp Deployment

## 🚀 Quick Start (Local)

### Option 1: One-Click Start
```bash
# Windows
start-share.bat

# The webapp will be available at http://localhost:8000
```

### Option 2: Development Mode
```bash
# Windows
start-both.bat

# Frontend: http://localhost:5174 (hot reload)
# Backend: http://localhost:8000
```

## 🐳 Docker Deployment

### Build and Run
```bash
# Build the Docker image
docker build -t ot-performance-assurance .

# Run the container
docker run -p 8000:8000 ot-performance-assurance

# Or use docker-compose
docker-compose up -d
```

### Access the Webapp
- **URL**: http://localhost:8000
- **Health Check**: http://localhost:8000/health
- **API Docs**: http://localhost:8000/docs

## ☁️ Cloud Deployment

### Heroku
1. Create a `Procfile`:
   ```
   web: python -m uvicorn backend.app.main:app --host 0.0.0.0 --port $PORT
   ```

2. Deploy:
   ```bash
   git add .
   git commit -m "Deploy OT Performance Assurance"
   git push heroku main
   ```

### Railway
1. Connect your GitHub repository
2. Railway will auto-detect the Dockerfile
3. Deploy automatically

### DigitalOcean App Platform
1. Create new app from GitHub
2. Select Dockerfile
3. Set port to 8000
4. Deploy

## 📦 What's Included

- **Frontend**: Built with Vite, Tailwind CSS, dark mode
- **Backend**: FastAPI with SQLite database
- **Features**:
  - Plant visibility dashboard
  - OT data discovery and canonicalization
  - Multi-source data integration
  - Audit ledger with blockchain-style hashing
  - Interactive plant mapping

## 🔧 Configuration

### Environment Variables
- `PORT`: Server port (default: 8000)
- `PYTHONPATH`: Python path (default: /app)

### Data Persistence
- SQLite database: `backend/app/data/`
- Plant data: `backend/app/data/plant_visibility_data.json`
- Audit ledger: Stored in memory (add Redis for production)

## 🎯 Demo Features

1. **Plant Coverage Analysis**: Shows 20% current visibility
2. **Equipment Discovery**: Mock discovery of missing equipment
3. **Data Canonicalization**: Multi-source data integration
4. **Plant Mapping**: 4D visualization with process flows
5. **Audit Trail**: Immutable ledger for compliance

## 🚨 Production Considerations

- Add Redis for audit ledger persistence
- Use PostgreSQL instead of SQLite
- Add authentication/authorization
- Implement rate limiting
- Add monitoring and logging
- Use HTTPS in production
- Set up CI/CD pipeline

## 📱 Mobile Responsive

The webapp is fully responsive and works on:
- Desktop browsers
- Tablets
- Mobile phones
- Dark mode support

## 🎨 Customization

- Colors: Edit `frontend/tailwind.config.js`
- Branding: Update `frontend/public/index.html`
- Data: Modify `backend/app/data/*.json` files
- API: Extend `backend/app/routers/`


