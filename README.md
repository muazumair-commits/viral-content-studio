# 🚀 24/7 Viral Content Studio

[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.30+-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> **AI-Powered Multi-Agent Pipeline for Viral Social Media Campaigns**

Transform any niche into a complete TikTok, LinkedIn, and X (Twitter) campaign in seconds using advanced AI agents.

## 🌐 Live Demo

**[Try it now on Streamlit Cloud →](https://your-app-url.streamlit.app)**

## ✨ Features

- **🤖 4 Specialized AI Agents**
  - **TrendSpotter**: Discovers top 3 trending topics using SerpAPI
  - **SEO Grounder**: Identifies 5 low-competition keywords with Gemini AI
  - **Scriptwriter**: Creates platform-optimized content for 3 social channels
  - **Creative Director**: Generates cinematic hero image concepts

- **⚡ Real-time Pipeline**
  - Live agent activity tracking
  - Progress visualization
  - Instant content generation

- **📊 Complete Campaign Output**
  - TikTok video script with hook/pacing
  - LinkedIn post with value-add content
  - 5-post X (Twitter) thread
  - Hero image with generation prompt
  - SEO keyword analysis
  - Trend reports

## 🎯 Use Cases

Perfect for:
- Content creators looking for viral ideas
- Social media managers planning campaigns
- Marketing teams exploring niches
- Entrepreneurs validating content strategies
- Anyone wanting to understand trending topics

## 🛠️ Tech Stack

- **Frontend**: Streamlit (Python web framework)
- **AI Models**: Google Gemini via Bytez API
- **Search**: SerpAPI for real-time trend discovery
- **Orchestration**: LangChain for agent coordination
- **Architecture**: Blackboard pattern for state management

## 🚀 Quick Start

### Local Development

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/viral-content-studio.git
   cd viral-content-studio
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API keys**
   
   Create `.streamlit/secrets.toml`:
   ```toml
   BYTEZ_API_KEY = "your_bytez_api_key"
   SERPAPI_API_KEY = "your_serpapi_key"
   ```

4. **Run the app**
   ```bash
   streamlit run app.py
   ```

5. **Open in browser**
   
   Navigate to `http://localhost:8501`

### CLI Version

For command-line usage:
```bash
python orchestrator.py
```

## 📦 Project Structure

```
viral-content-studio/
├── app.py                 # Streamlit web application
├── orchestrator.py        # Pipeline orchestrator
├── agents.py              # AI agent implementations
├── requirements.txt       # Python dependencies
├── .streamlit/
│   ├── config.toml       # Streamlit configuration
│   └── secrets.toml      # API keys (not committed)
├── outputs/              # Generated campaigns
└── README.md             # This file
```

## 🎨 How It Works

### Multi-Agent Architecture

The system uses a **Blackboard Pattern** for state management:

```
User Input (Niche)
    ↓
TrendSpotter → Discovers trending topics
    ↓
SEOGrounder → Analyzes keywords
    ↓
Scriptwriter → Creates content
    ↓
CreativeDirector → Designs visuals
    ↓
Complete Campaign Output
```

### Agent Details

1. **TrendSpotter**
   - Uses SerpAPI to fetch real-time news
   - Returns top 3 trending topics with sources
   - Provides context for content creation

2. **SEOGrounder**
   - Powered by Gemini 2.0 Flash
   - Analyzes trends for keyword opportunities
   - Identifies low-competition, high-value keywords

3. **Scriptwriter**
   - Uses Gemini with extended token limits
   - Creates platform-specific content:
     - TikTok: Hook-driven scripts with pacing
     - LinkedIn: Professional value-add posts
     - X: Engaging 5-post threads

4. **CreativeDirector**
   - Generates detailed image prompts
   - Creates placeholder visuals
   - Provides AI image generation instructions

## 📊 Example Output

For niche: **"AI productivity tools"**

**Generated Files:**
- `trends.json` - 3 trending AI tool stories
- `keywords.json` - 5 SEO keywords like "AI productivity tips"
- `tiktok_script.txt` - 60-second video script
- `linkedin_post.txt` - Professional thought leadership post
- `x_thread.txt` - 5-tweet thread with engagement hooks
- `hero_image.png` - Campaign visual
- `campaign_summary.json` - Complete metadata

## 🔧 Configuration

### API Keys Required

1. **Bytez API Key**
   - Sign up at [Bytez.com](https://bytez.com)
   - Provides access to Gemini models
   - Used for SEO analysis, content generation, and image concepts

2. **SerpAPI Key**
   - Get key at [SerpAPI.com](https://serpapi.com)
   - Enables real-time trend discovery
   - Free tier available

### Customization

**Modify Agent Behavior** (`agents.py`):
```python
# Change model
model_id="google/gemini-pro"

# Adjust token limits
params={"max_new_tokens": 8192}

# Scale compute
capacity={"min": 2, "max": 5}
```

**Update UI Theme** (`.streamlit/config.toml`):
```toml
[theme]
primaryColor="#your-color"
backgroundColor="#your-bg"
```

## 🌐 Deployment

### Streamlit Cloud (Recommended)

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/yourusername/viral-content-studio.git
   git push -u origin main
   ```

2. **Deploy on Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Connect your GitHub repository
   - Add secrets in app settings:
     ```toml
     BYTEZ_API_KEY = "your_key"
     SERPAPI_API_KEY = "your_key"
     ```
   - Click "Deploy"

3. **Share your app**
   - Get public URL: `https://your-app.streamlit.app`
   - Add to portfolio

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions.

## 📈 Performance

- **Average generation time**: 30-60 seconds
- **Content quality**: Production-ready
- **Scalability**: Handles multiple concurrent users
- **Cost**: ~$0.01-0.05 per campaign (API costs)

## 🤝 Contributing

This is a portfolio project, but suggestions are welcome!

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📝 License

MIT License - feel free to use this project for your portfolio or learning.

## 🙏 Acknowledgments

- **Bytez API** - Multi-model AI infrastructure
- **Google Gemini** - Advanced language models
- **SerpAPI** - Real-time search data
- **Streamlit** - Rapid web app development
- **LangChain** - Agent framework

## 📧 Contact

**Your Name**
- Portfolio: [yourportfolio.com](https://yourportfolio.com)
- LinkedIn: [linkedin.com/in/yourprofile](https://linkedin.com/in/yourprofile)
- GitHub: [@yourusername](https://github.com/yourusername)

---

<div align="center">

**Built with ❤️ using Streamlit, Bytez API, and Google Gemini**

⭐ Star this repo if you found it helpful!

</div>
