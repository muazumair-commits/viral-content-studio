# Deployment Guide - 24/7 Viral Content Studio

Complete guide to deploying your Viral Content Studio to Streamlit Cloud.

## 📋 Prerequisites

- GitHub account
- Streamlit Cloud account (free at [share.streamlit.io](https://share.streamlit.io))
- Bytez API key
- SerpAPI key

## 🚀 Deployment Steps

### Step 1: Prepare Your Repository

1. **Initialize Git** (if not already done)
   ```bash
   cd "c:\Viral Content Studio"
   git init
   ```

2. **Add all files**
   ```bash
   git add .
   ```

3. **Commit your code**
   ```bash
   git commit -m "Initial commit: Viral Content Studio"
   ```

### Step 2: Create GitHub Repository

1. Go to [github.com](https://github.com) and create a new repository
   - Name: `viral-content-studio` (or your preferred name)
   - Description: "AI-Powered Multi-Agent Pipeline for Viral Social Media Campaigns"
   - Visibility: Public (for portfolio showcase)
   - Don't initialize with README (you already have one)

2. **Push to GitHub**
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/viral-content-studio.git
   git branch -M main
   git push -u origin main
   ```

### Step 3: Deploy to Streamlit Cloud

1. **Go to Streamlit Cloud**
   - Visit [share.streamlit.io](https://share.streamlit.io)
   - Sign in with GitHub

2. **Create New App**
   - Click "New app"
   - Select your repository: `viral-content-studio`
   - Main file path: `app.py`
   - App URL: Choose a custom URL (e.g., `viral-content-studio`)

3. **Configure Secrets**
   - Before deploying, click "Advanced settings"
   - In the "Secrets" section, paste:
   
   ```toml
   BYTEZ_API_KEY = "your_actual_bytez_api_key"
   SERPAPI_API_KEY = "your_actual_serpapi_key"
   ```
   
   - Replace with your actual API keys

4. **Deploy**
   - Click "Deploy!"
   - Wait 2-3 minutes for deployment
   - Your app will be live at: `https://your-app-name.streamlit.app`

## 🔧 Post-Deployment

### Update Your README

Add your live demo link to README.md:

```markdown
## 🌐 Live Demo

**[Try it now on Streamlit Cloud →](https://your-app-name.streamlit.app)**
```

Commit and push:
```bash
git add README.md
git commit -m "Add live demo link"
git push
```

### Add to Portfolio

Include in your portfolio:
- **Live Demo**: Link to Streamlit app
- **Source Code**: Link to GitHub repo
- **Tech Stack**: Python, Streamlit, Gemini AI, SerpAPI
- **Description**: Multi-agent AI system for viral content generation

## 🔄 Updating Your App

When you make changes:

```bash
git add .
git commit -m "Description of changes"
git push
```

Streamlit Cloud will automatically redeploy (takes 1-2 minutes).

## 🐛 Troubleshooting

### App Won't Start

**Check logs in Streamlit Cloud:**
- Click on your app
- View "Manage app" → "Logs"
- Look for error messages

**Common issues:**
1. **Missing secrets**: Ensure API keys are in Streamlit secrets
2. **Import errors**: Check `requirements.txt` includes all dependencies
3. **File paths**: Use relative paths, not absolute

### API Errors

**"Model does not exist":**
- Bytez may not have the specific model yet
- The app uses fallback mechanisms
- Content will still be generated

**"Rate limit exceeded":**
- SerpAPI free tier has limits
- Wait a few minutes and try again
- Consider upgrading SerpAPI plan

### Slow Performance

**First load is slow:**
- Streamlit Cloud cold starts take 30-60 seconds
- Subsequent loads are faster

**Generation is slow:**
- AI generation takes 30-60 seconds
- This is normal for quality content
- Progress bars show real-time status

## 📊 Monitoring

### Streamlit Cloud Analytics

View in your app dashboard:
- Number of visitors
- Usage patterns
- Error rates
- Resource consumption

### API Usage

Monitor your API usage:
- **Bytez**: Check dashboard at bytez.com
- **SerpAPI**: View usage at serpapi.com

## 🔒 Security Best Practices

### Never Commit Secrets

Ensure these are in `.gitignore`:
- `.env`
- `.streamlit/secrets.toml`

### Rotate Keys Regularly

If you suspect key exposure:
1. Generate new API keys
2. Update Streamlit secrets
3. Restart app

## 🎨 Customization for Portfolio

### Add Your Branding

Update `app.py`:
```python
st.markdown("### 🔗 Links")
st.markdown("[![GitHub](https://img.shields.io/badge/GitHub-Repository-black?logo=github)](https://github.com/yourusername/viral-content-studio)")
st.markdown("[![Portfolio](https://img.shields.io/badge/Portfolio-Website-blue)](https://yourportfolio.com)")
```

### Custom Domain (Optional)

Streamlit Cloud doesn't support custom domains on free tier, but you can:
- Use the provided `.streamlit.app` URL
- Add CNAME redirect from your domain
- Upgrade to Streamlit Teams for custom domains

## 📱 Mobile Optimization

The app is responsive and works on:
- Desktop browsers
- Tablets
- Mobile phones

Test on multiple devices before sharing.

## 🚀 Going Live Checklist

- [ ] Code pushed to GitHub
- [ ] App deployed on Streamlit Cloud
- [ ] Secrets configured correctly
- [ ] App tested and working
- [ ] README updated with live demo link
- [ ] Tested on mobile devices
- [ ] Added to portfolio website
- [ ] Shared on LinkedIn/social media

## 📈 Next Steps

After deployment:

1. **Share Your Work**
   - Post on LinkedIn with demo video
   - Add to GitHub profile README
   - Include in resume/CV

2. **Gather Feedback**
   - Ask colleagues to test
   - Collect user feedback
   - Iterate based on responses

3. **Enhance Features**
   - Add more platforms (Instagram, Facebook)
   - Implement content scheduling
   - Add analytics dashboard

## 🆘 Getting Help

If you encounter issues:

1. **Check Streamlit Docs**: [docs.streamlit.io](https://docs.streamlit.io)
2. **Streamlit Forum**: [discuss.streamlit.io](https://discuss.streamlit.io)
3. **GitHub Issues**: Create issue in your repo

## 🎉 Success!

Your Viral Content Studio is now live and ready to showcase in your portfolio!

**Share your app URL:**
`https://your-app-name.streamlit.app`

---

**Built with ❤️ for your portfolio success!**
