# Dental Cavity Detection - Deployment Guide

## Quick Deploy Options

### Option 1: Render (Recommended - Free Tier Available)

1. Push your code to GitHub (already done!)
2. Go to [Render](https://render.com) and sign up/login
3. Click "New +" → "Web Service"
4. Connect your GitHub repository: `Sinchanaps03/PREDICTION_OF_DENTAL_CAVITY`
5. Configure:
   - **Name**: dental-cavity-detection
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements-deploy.txt`
   - **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT --timeout 120 --workers 1`
   - **Instance Type**: Free (or paid for better performance)
6. Click "Create Web Service"
7. Wait 5-10 minutes for deployment

**Note**: The model file (~48MB) will be included in the deployment.

### Option 2: Railway

1. Go to [Railway](https://railway.app) and sign up/login
2. Click "New Project" → "Deploy from GitHub repo"
3. Select `Sinchanaps03/PREDICTION_OF_DENTAL_CAVITY`
4. Railway will auto-detect Python and deploy
5. Add environment variable if needed: `PORT=5000`
6. Get your deployment URL from the dashboard

### Option 3: Docker (Self-hosted or any container platform)

Build and run locally:
```bash
docker build -t cavity-detector .
docker run -p 5000:5000 cavity-detector
```

Deploy to cloud:
- **Google Cloud Run**: `gcloud run deploy`
- **AWS ECS/Fargate**: Push to ECR and deploy
- **Azure Container Instances**: `az container create`

### Option 4: Heroku (Paid plans only as of Nov 2022)

```bash
heroku login
heroku create dental-cavity-detection
git push heroku main
heroku open
```

## Important Notes

### Memory Requirements
- The YOLO model requires ~200-500MB RAM
- Free tiers (Render/Railway) provide 512MB-1GB which should work
- For production with multiple users, consider paid tiers (2GB+ RAM)

### Model File Size
- `models/best.pt` is ~48MB
- Included in deployment automatically
- May slow down first deployment (one-time)

### Performance Expectations
- **CPU inference**: 500ms - 2000ms per image (free tier)
- **GPU inference**: 50ms - 200ms (requires paid GPU tier)
- Free tiers use CPU only

### Cost Estimates
- **Render Free**: $0/month (sleeps after inactivity, cold starts)
- **Render Starter**: $7/month (always on, better performance)
- **Railway Free**: 500 hours/month free, then ~$5/month
- **Docker self-hosted**: Your server costs

## Troubleshooting

### Deployment fails with memory error
- Use `requirements-deploy.txt` (uses `opencv-python-headless` - lighter)
- Reduce worker count to 1 in Procfile
- Upgrade to paid tier with more RAM

### Model not loading
- Check deployment logs: model file must be included
- Verify `models/best.pt` is in repository (not in .gitignore)
- Ensure sufficient disk space (need ~100MB)

### Slow response times
- Normal on free tiers with CPU
- Add loading spinner in UI
- Consider upgrading to GPU instance
- Use smaller YOLO model (yolov8n vs yolov8m)

### App sleeping/cold starts
- Free tiers sleep after 15-30 min inactivity
- First request after sleep takes 30-60s to wake up
- Solution: upgrade to paid tier or use uptime monitoring ping

## Post-Deployment

After deployment, test your endpoints:

```bash
# Replace YOUR_URL with your deployment URL
curl https://YOUR_URL.onrender.com/
curl https://YOUR_URL.onrender.com/api/classes
```

Upload test via UI at: `https://YOUR_URL.onrender.com/`

## Monitoring

- Check deployment logs on platform dashboard
- Monitor inference times in logs
- Set up uptime monitoring (e.g., UptimeRobot)
- Track error rates

## Next Steps for Production

1. Add authentication if needed
2. Set up custom domain
3. Configure HTTPS (usually automatic on Render/Railway)
4. Add rate limiting
5. Set up database for logging predictions
6. Add health check endpoint monitoring
7. Configure auto-scaling if traffic grows

## Support

For issues, check:
- Platform status pages
- Deployment logs
- GitHub issues in your repo
- This README troubleshooting section
