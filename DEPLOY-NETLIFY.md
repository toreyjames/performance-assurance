# 🚀 Deploy to Netlify - One-Click Webapp

## Option 1: Deploy Button (Easiest)

[![Deploy to Netlify](https://www.netlify.com/img/deploy/button.svg)](https://app.netlify.com/start/deploy?repository=https://github.com/yourusername/ot-performance-assurance)

## Option 2: Manual Deploy

1. **Fork this repository** to your GitHub account
2. **Go to [Netlify](https://netlify.com)**
3. **Click "New site from Git"**
4. **Connect GitHub** and select your forked repository
5. **Build settings**:
   - Build command: `npm run build:netlify`
   - Publish directory: `frontend/dist`
6. **Click "Deploy site"**

## Option 3: Drag & Drop

1. **Build locally**:
   ```bash
   cd frontend
   npm install
   npm run build:netlify
   ```

2. **Go to [Netlify Drop](https://app.netlify.com/drop)**
3. **Drag the `frontend/dist` folder** to the drop zone
4. **Your webapp is live!**

## ✨ What You Get

- **Live URL**: `https://your-app-name.netlify.app`
- **Custom Domain**: Add your own domain in Netlify settings
- **HTTPS**: Automatic SSL certificate
- **CDN**: Global content delivery
- **Form Handling**: Built-in form processing
- **Analytics**: Optional usage analytics

## 🔧 Features Included

- ✅ **Static Webapp** - No server required
- ✅ **Mock API** - Full functionality without backend
- ✅ **Responsive Design** - Works on all devices
- ✅ **Dark Mode** - Toggle with persistence
- ✅ **Plant Dashboard** - Interactive visibility analysis
- ✅ **Equipment Discovery** - Mock discovery workflow
- ✅ **Data Canonicalization** - Multi-source integration demo
- ✅ **Audit Ledger** - Blockchain-style audit trail

## 📱 Demo Features

1. **Plant Coverage Analysis** - Shows 20% current visibility
2. **Equipment Discovery** - Mock discovery of missing equipment
3. **Data Canonicalization** - Multi-source data integration
4. **Plant Mapping** - 4D visualization with process flows
5. **Audit Trail** - Immutable ledger for compliance

## 🎨 Customization

- **Colors**: Edit `frontend/tailwind.config.js`
- **Content**: Modify `frontend/public/index.html`
- **Data**: Update `frontend/dist/data/*.json` files
- **Branding**: Change title, favicon, etc.

## 🔄 Updates

- **Auto-deploy**: Push to GitHub → Netlify rebuilds automatically
- **Manual rebuild**: Go to Netlify dashboard → Deploys → Trigger deploy
- **Preview**: Every PR gets a preview URL

## 📊 Analytics

- **Netlify Analytics**: Built-in visitor tracking
- **Google Analytics**: Add your GA tracking ID
- **Performance**: Core Web Vitals monitoring

## 🚨 Production Ready

- **CDN**: Global edge locations
- **HTTPS**: Automatic SSL
- **Compression**: Gzip/Brotli compression
- **Caching**: Optimized asset caching
- **Security**: Security headers included

Your OT Performance Assurance webapp will be live in under 2 minutes! 🎉


