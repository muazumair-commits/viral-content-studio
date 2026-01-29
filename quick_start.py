"""
Quick Start Guide for 24/7 Viral Content Studio
"""

print("""
╔════════════════════════════════════════════════════════════╗
║                                                            ║
║           24/7 VIRAL CONTENT STUDIO                        ║
║           Quick Start Guide                                ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝

📋 SETUP CHECKLIST:

1. ✅ Install dependencies:
   pip install -r requirements.txt

2. ✅ Configure API keys in .env:
   - BYTEZ_API_KEY (for Gemini models)
   - SERPAPI_API_KEY (for trend discovery)

3. ✅ Run the pipeline:
   python orchestrator.py

4. ✅ Enter your niche when prompted

5. ✅ Find your campaign in outputs/[timestamp]/

═══════════════════════════════════════════════════════════

📁 OUTPUT FILES:

Each campaign generates:
• trends.json          - Top 3 trending topics
• keywords.json        - 5 SEO keywords
• tiktok_script.txt    - TikTok video script
• linkedin_post.txt    - LinkedIn post
• x_thread.txt         - X (Twitter) thread
• hero_image.png       - Campaign visual
• campaign_summary.json - Complete metadata

═══════════════════════════════════════════════════════════

🎯 EXAMPLE NICHES TO TRY:

• "AI productivity tools"
• "sustainable fashion"
• "crypto investing"
• "fitness for busy professionals"
• "plant-based cooking"
• "remote work tips"
• "mental health awareness"

═══════════════════════════════════════════════════════════

🚀 READY TO START?

Run: python orchestrator.py

═══════════════════════════════════════════════════════════
""")
