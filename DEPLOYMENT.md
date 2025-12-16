# Deployment Guide - Social Network Mining App

## Overview
Deploy your CSV-based social network mining application to production with:
- **Frontend**: Vercel (free tier)
- **Backend**: Render (free tier)

## Step 1: Deploy Backend to Render

### 1.1 Prepare Backend
```bash
cd backend
```

### 1.2 Create `render.yaml` (optional, for infrastructure as code)
Already configured in your project.

### 1.3 Push to GitHub
```bash
# From project root
git add .
git commit -m "Ready for deployment"
git push origin main
```

### 1.4 Deploy on Render
1. Go to https://render.com
2. Sign up / Log in with GitHub
3. Click "New +" → "Web Service"
4. Connect your GitHub repository
5. Configure:
   - **Name**: `social-network-mining-api` (or your choice)
   - **Root Directory**: `backend`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn -w 4 -b 0.0.0.0:$PORT main:app`
   - **Instance Type**: Free

6. Add Environment Variables:
   ```
   SECRET_KEY=your-secret-key-here-make-it-random
   DEBUG=False
   CORS_ORIGINS=https://your-app.vercel.app
   ```

7. Click "Create Web Service"
8. Wait for deployment (5-10 minutes)
9. Copy your backend URL: `https://social-network-mining-api.onrender.com`

### 1.5 Add gunicorn to requirements
The requirements.txt already has this ready!

## Step 2: Deploy Frontend to Vercel

### 2.1 Install Vercel CLI (optional)
```bash
npm install -g vercel
```

### 2.2 Deploy via Vercel Dashboard (Recommended)
1. Go to https://vercel.com
2. Sign up / Log in with GitHub
3. Click "Add New..." → "Project"
4. Import your GitHub repository
5. Configure:
   - **Framework Preset**: Next.js
   - **Root Directory**: `frontend`
   - **Build Command**: `pnpm build` (auto-detected)
   - **Output Directory**: `.next` (auto-detected)

6. Add Environment Variables:
   ```
   NEXT_PUBLIC_API_URL=https://social-network-mining-api.onrender.com/api
   ```

7. Click "Deploy"
8. Wait for deployment (2-5 minutes)
9. Your app will be live at: `https://your-app.vercel.app`

### 2.3 Update Backend CORS
After getting your Vercel URL, go back to Render and update the `CORS_ORIGINS` environment variable:
```
CORS_ORIGINS=https://your-app.vercel.app
```

Then redeploy the backend service.

## Step 3: Test Deployment

1. Visit your Vercel URL
2. Go to "Upload Data"
3. Upload a CSV file
4. Navigate to Dashboard and Centrality Analysis
5. Verify everything works!

## Important Notes

### Session Storage Limitation
⚠️ **Important**: The current implementation uses in-memory storage for uploaded graphs. This means:
- Data is lost when the backend restarts
- Each backend instance has its own data
- Not suitable for multi-instance deployments

**For Production**: Consider:
1. **Redis** for session storage (Render has Redis add-on)
2. **PostgreSQL** to store graphs persistently
3. **S3/Cloud Storage** for uploaded CSV files

### Free Tier Limitations
- **Render Free**: Spins down after 15 min of inactivity (first request takes ~30 sec)
- **Vercel Free**: 100GB bandwidth/month, unlimited deployments

### Quick Fix for Render Spin-Down
Add this to your frontend to ping the backend every 10 minutes:
```typescript
// In layout.tsx or app.tsx
useEffect(() => {
  const interval = setInterval(() => {
    fetch(`${process.env.NEXT_PUBLIC_API_URL}/health`);
  }, 10 * 60 * 1000); // 10 minutes
  return () => clearInterval(interval);
}, []);
```

## Troubleshooting

### CORS Errors
- Verify `CORS_ORIGINS` in Render matches your Vercel URL exactly
- Include `https://` in the URL
- Redeploy backend after changes

### Backend Not Responding
- Check Render logs for errors
- Verify `gunicorn` is installed
- Check build logs

### Frontend Can't Connect
- Verify `NEXT_PUBLIC_API_URL` is correct
- Must include `/api` at the end
- Check browser console for errors

### Session Not Persisting
- Ensure `withCredentials: true` in axios (already configured)
- Check CORS is properly configured with `supports_credentials=True`

## Optional: Custom Domain

### Vercel
1. Go to Project Settings → Domains
2. Add your custom domain
3. Follow DNS configuration instructions

### Render
1. Go to Service Settings → Custom Domain
2. Add your domain
3. Configure DNS records

## Cost Estimate

**Free Tier (Current Setup)**:
- Render: $0/month (with limitations)
- Vercel: $0/month (with bandwidth limits)
- **Total: $0/month** ✅

**Paid Tier (Recommended for Prod)**:
- Render: $7/month (no spin-down, better performance)
- Vercel: $20/month (team features, better analytics)
- Redis (Render): $10/month (persistent sessions)
- **Total: ~$37/month**

## Next Steps After Deployment

1. ✅ Test with real data
2. ✅ Monitor Render logs for errors
3. ✅ Set up custom domain (optional)
4. ✅ Add Redis for session persistence (recommended)
5. ✅ Set up monitoring/alerts
6. ✅ Create backup strategy for data

---

**Your app is now ready for deployment!** 🚀

Just follow the steps above and you'll have a live application in about 20 minutes.
