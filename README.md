# 🏭 OT Performance Assurance

A comprehensive industrial plant visibility dashboard that demonstrates multi-source OT data integration, equipment canonicalization, and plant mapping capabilities.

## 🚀 Quick Deploy

[![Deploy to Netlify](https://www.netlify.com/img/deploy/button.svg)](https://app.netlify.com/start/deploy?repository=https://github.com/Deloitte-US-Consulting/performance-assurance)

**Ready to Deploy:** Click the button above to deploy directly to Netlify!

## ✨ Features

- **📊 Plant Visibility Dashboard** - Shows current plant coverage (20% mapped)
- **🔍 Equipment Discovery** - Mock discovery workflow for missing equipment
- **🔄 Data Canonicalization** - Multi-source OT data integration
- **🗺️ Plant Mapping** - 4D visualization with process flows
- **📋 Audit Ledger** - Blockchain-style immutable audit trail
- **🌙 Dark Mode** - Toggle with localStorage persistence
- **📱 Responsive Design** - Works on desktop, tablet, and mobile

## 🎯 Demo Scenarios

### Plant Coverage Analysis
- **Current State**: 20% overall coverage (19/95 equipment mapped)
- **Critical Equipment**: 32% coverage (8/25 critical equipment)
- **Safety Systems**: 12% coverage (1/8 safety systems)
- **Data Points**: 35 total across all sources

### Equipment Discovery
- Network discovery simulation
- File upload workflow
- API integration mock
- Equipment canonicalization

### Plant Mapping
- Process flow diagrams
- Control loop visualization
- Safety system mapping
- Crown jewel path analysis

## 🛠️ Local Development

### Prerequisites
- Node.js 18+
- Python 3.11+
- Git

### Setup
```bash
# Clone the repository
git clone https://github.com/Deloitte-US-Consulting/performance-assurance.git
cd ot-performance-assurance

# Install frontend dependencies
cd frontend
npm install

# Install backend dependencies
cd ..
pip install -r backend/requirements.txt
```

### Run Locally
```bash
# Development mode (hot reload)
start-both.bat

# Production mode (single port)
start-share.bat
```

## 📦 Deployment Options

### Netlify (Recommended)
1. **One-Click**: Use the deploy button above
2. **Manual**: Connect GitHub repo to Netlify
3. **Drag & Drop**: Build and drag `frontend/dist` to Netlify Drop

### Docker
```bash
docker-compose up -d
```

### Other Platforms
- **Vercel**: Connect GitHub repo
- **Railway**: Auto-detects Dockerfile
- **Heroku**: Use Procfile

## 🏗️ Architecture

### Frontend
- **Vite** - Build tool and dev server
- **Tailwind CSS** - Styling framework
- **Vanilla JavaScript** - No framework dependencies
- **Mock API** - Static deployment support

### Backend
- **FastAPI** - Python web framework
- **SQLite** - Lightweight database
- **Pydantic** - Data validation
- **NetworkX** - Graph processing

### Data Sources
- **Historian** - OSIsoft PI data
- **PLC** - Siemens/Allen-Bradley I/O
- **P&ID** - AutoCAD/SmartPlant drawings
- **CMMS** - SAP PM/Maximo maintenance
- **DCS** - Honeywell/Emerson control loops

## 📊 Plant Data

The demo uses realistic plant data for a 500,000 tons/year ethylene production facility:

- **Unit 100**: Furnace Area (32% coverage)
- **Unit 200**: Separation Area (17% coverage)
- **Unit 300**: Utilities (20% coverage)
- **Unit 400**: Storage (7% coverage)

## 🔧 Configuration

### Environment Variables
- `PORT` - Server port (default: 8000)
- `PYTHONPATH` - Python path

### Customization
- **Colors**: Edit `frontend/tailwind.config.js`
- **Content**: Modify `frontend/public/index.html`
- **Data**: Update `backend/app/data/*.json`
- **API**: Extend `backend/app/routers/`

## 📈 Business Value

### Current Demo State
- **20% plant visibility** with 35 data points
- **Critical gaps** in furnace and safety systems
- **Process flow breaks** due to missing equipment

### Full Implementation Potential
- **80%+ visibility** with 200+ data points
- **Complete safety coverage** for compliance
- **Optimized operations** through full visibility
- **ROI**: Complete visibility enables optimization, safety, compliance

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

- **Issues**: GitHub Issues
- **Documentation**: See `DEPLOY-NETLIFY.md` for deployment
- **Demo Guide**: See `PLANT_VISIBILITY_DEMO.md` for demo scenarios

---

Built with ❤️ for industrial plant visibility and performance assurance