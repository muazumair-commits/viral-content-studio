"""
24/7 Viral Content Studio - Streamlit Web Application
Beautiful, interactive web interface for the multi-agent content pipeline
"""

import streamlit as st
import os
import json
import time
from pathlib import Path
from datetime import datetime
import zipfile
import io

# Page configuration
st.set_page_config(
    page_title="24/7 Viral Content Studio",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for beautiful design
st.markdown("""
<style>
    /* Main theme colors */
    :root {
        --primary-color: #6366f1;
        --secondary-color: #8b5cf6;
        --accent-color: #ec4899;
    }
    
    /* Hero section */
    .hero-section {
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
        padding: 4rem 2rem;
        border-radius: 1.5rem;
        color: white;
        text-align: center;
        margin-bottom: 2.5rem;
        box-shadow: 0 20px 50px rgba(0,0,0,0.3);
        position: relative;
        overflow: hidden;
    }
    
    .hero-title {
        font-size: 4rem;
        font-weight: 900;
        margin-bottom: 0.5rem;
        letter-spacing: -1px;
        line-height: 1.1;
        background: none; /* Ensure no background bars */
    }
    
    .hero-subtitle {
        font-size: 1.5rem;
        font-weight: 500;
        opacity: 0.9;
        margin-top: 1rem;
        margin-bottom: 1rem;
        background: none; /* Ensure no background bars */
    }
    
    .hero-desc {
        font-size: 1.1rem;
        opacity: 0.8;
        max-width: 800px;
        margin: 0.5rem auto 0;
        line-height: 1.5;
        background: none; /* Ensure no background bars */
    }
    
    /* Feature cards */
    .feature-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 1.5rem;
        border-radius: 0.8rem;
        margin: 0.5rem 0;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        transition: transform 0.3s ease;
    }
    
    .feature-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 12px rgba(0,0,0,0.15);
        background: rgba(255, 255, 255, 0.08);
    }
    
    .feature-icon {
        font-size: 2rem;
        margin-bottom: 0.5rem;
    }
    
    .feature-title {
        font-size: 1.2rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }
    
    .feature-desc {
        opacity: 0.8;
        font-size: 0.95rem;
    }
    
    /* Agent activity */
    .agent-activity {
        background: rgba(99, 102, 241, 0.1);
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
        border-left: 4px solid #8b5cf6;
        border: 1px solid rgba(139, 92, 246, 0.2);
    }
    
    /* Success message */
    .success-box {
        background: linear-gradient(135deg, rgba(212, 252, 121, 0.2) 0%, rgba(150, 230, 161, 0.2) 100%);
        border: 1px solid rgba(150, 230, 161, 0.3);
        padding: 1.5rem;
        border-radius: 0.8rem;
        margin: 1rem 0;
        text-align: center;
        font-weight: 600;
    }
    
    /* Niche examples */
    .niche-examples {
        background: rgba(255, 255, 255, 0.03);
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    /* Download section */
    .download-section {
        background: rgba(99, 102, 241, 0.05);
        border: 1px solid rgba(99, 102, 241, 0.1);
        padding: 1.5rem;
        border-radius: 0.8rem;
        margin: 1rem 0;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Responsive adjustments */
    @media (max-width: 768px) {
        .hero-title {
            font-size: 2rem;
        }
        .hero-subtitle {
            font-size: 1rem;
        }
    }
</style>
""", unsafe_allow_html=True)


def show_landing_page():
    """Display the landing page with hero section and features"""
    
    # Hero Section
    st.markdown("""
    <div class="hero-section">
        <div class="hero-title">🚀 24/7 Viral Content Studio</div>
        <div class="hero-subtitle">
            AI-Powered Multi-Agent Pipeline for Social Media
        </div>
        <div class="hero-desc">
            Transform any niche into a complete TikTok, LinkedIn, and X (Twitter) campaign in seconds using high-thinking AI agents.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Features Grid
    st.markdown("### ✨ Powered by 4 Specialized AI Agents")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">📊</div>
            <div class="feature-title">TrendSpotter</div>
            <div class="feature-desc">Discovers top 3 trending topics using real-time search data</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🔍</div>
            <div class="feature-title">SEO Grounder</div>
            <div class="feature-desc">Identifies 5 low-competition keywords with Gemini AI</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">✍️</div>
            <div class="feature-title">Scriptwriter</div>
            <div class="feature-desc">Creates platform-optimized content for 3 social channels</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🎨</div>
            <div class="feature-title">Creative Director</div>
            <div class="feature-desc">Generates cinematic hero image concepts</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")


def create_zip_archive(output_dir: Path) -> bytes:
    """Create a ZIP archive of all campaign files"""
    zip_buffer = io.BytesIO()
    
    with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
        for file_path in output_dir.glob('*'):
            if file_path.is_file():
                zip_file.write(file_path, file_path.name)
    
    zip_buffer.seek(0)
    return zip_buffer.getvalue()


def run_pipeline_with_ui(niche: str):
    """Run the pipeline with real-time UI updates"""
    from orchestrator import ContentStudioOrchestrator
    
    # Initialize orchestrator
    with st.spinner("🔧 Initializing Content Studio..."):
        try:
            orchestrator = ContentStudioOrchestrator()
            st.success("✅ Connected to Bytez API and SerpAPI")
        except Exception as e:
            st.error(f"❌ Initialization failed: {str(e)}")
            st.info("💡 Make sure your API keys are configured in Streamlit secrets")
            return None
    
    # Store niche
    orchestrator.blackboard.set('niche', niche)
    
    # Create output directory
    output_dir = orchestrator.create_output_directory()
    
    # Progress tracking
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    try:
        # STAGE 1: Trend Discovery
        status_text.markdown("### 📊 Stage 1: Trend Discovery")
        with st.expander("🤖 Agent Activity", expanded=True):
            st.markdown(f'<div class="agent-activity">🔍 TrendSpotter is discovering trends in "{niche}"...</div>', unsafe_allow_html=True)
        
        trends = orchestrator.trend_spotter.discover_trends(niche)
        orchestrator.blackboard.set('trends', trends)
        orchestrator.save_json('trends.json', trends, output_dir)
        
        with st.expander("📊 Discovered Trends", expanded=False):
            for trend in trends:
                st.markdown(f"**{trend['rank']}. {trend['title']}**")
                st.caption(trend['snippet'])
        
        progress_bar.progress(25)
        time.sleep(0.5)
        
        # STAGE 2: SEO Keywords
        status_text.markdown("### 🔍 Stage 2: SEO Keyword Analysis")
        with st.expander("🤖 Agent Activity", expanded=True):
            st.markdown('<div class="agent-activity">🎯 SEOGrounder is analyzing trends for keywords...</div>', unsafe_allow_html=True)
        
        keywords = orchestrator.seo_grounder.find_keywords(trends, niche)
        orchestrator.blackboard.set('keywords', keywords)
        orchestrator.save_json('keywords.json', keywords, output_dir)
        
        with st.expander("🔍 SEO Keywords", expanded=False):
            for kw in keywords:
                st.markdown(f"**{kw['keyword']}** - {kw['competition']} competition (Relevance: {kw['relevance']}/10)")
                st.caption(kw['value_proposition'])
        
        progress_bar.progress(50)
        time.sleep(0.5)
        
        # STAGE 3: Content Creation
        status_text.markdown("### ✍️ Stage 3: Content Creation")
        with st.expander("🤖 Agent Activity", expanded=True):
            st.markdown('<div class="agent-activity">✨ Scriptwriter is crafting platform-specific content...</div>', unsafe_allow_html=True)
        
        scripts = orchestrator.scriptwriter.write_content(trends, keywords, niche)
        orchestrator.blackboard.set('scripts', scripts)
        
        if 'tiktok' in scripts:
            orchestrator.save_text('tiktok_script.txt', scripts['tiktok'], output_dir)
        if 'linkedin' in scripts:
            orchestrator.save_text('linkedin_post.txt', scripts['linkedin'], output_dir)
        if 'x_thread' in scripts:
            orchestrator.save_text('x_thread.txt', scripts['x_thread'], output_dir)
        
        progress_bar.progress(75)
        time.sleep(0.5)
        
        # STAGE 4: Visual Design
        status_text.markdown("### 🎨 Stage 4: Visual Design")
        with st.expander("🤖 Agent Activity", expanded=True):
            st.markdown('<div class="agent-activity">🖼️ CreativeDirector is designing hero image...</div>', unsafe_allow_html=True)
        
        hero_image_path = output_dir / "hero_image.png"
        orchestrator.creative_director.create_hero_image(trends, keywords, niche, str(hero_image_path))
        
        progress_bar.progress(90)
        time.sleep(0.5)
        
        # STAGE 5: Summary
        status_text.markdown("### 📋 Stage 5: Campaign Summary")
        summary = orchestrator.create_campaign_summary()
        orchestrator.save_json('campaign_summary.json', summary, output_dir)
        
        progress_bar.progress(100)
        status_text.markdown("### 🎉 Pipeline Completed Successfully!")
        
        return output_dir, scripts, trends, keywords, summary
        
    except Exception as e:
        st.error(f"❌ Error in pipeline: {str(e)}")
        return None


def main():
    """Main Streamlit application"""
    
    # Sidebar
    with st.sidebar:
        st.markdown("### 🎯 About This Project")
        st.markdown("""
        This multi-agent AI system autonomously creates viral social media campaigns using:
        
        - **Bytez API** for Gemini models
        - **SerpAPI** for trend discovery
        - **LangChain** for agent orchestration
        
        Built with Python, Streamlit, and advanced AI.
        """)
        
        st.markdown("---")
        st.markdown("### 🔗 Links")
        st.markdown("[![GitHub](https://img.shields.io/badge/GitHub-Repository-black?logo=github)](https://github.com)")
        st.markdown("[![Portfolio](https://img.shields.io/badge/Portfolio-Website-blue)](https://yourportfolio.com)")
        
        st.markdown("---")
        st.markdown("### ⚙️ Tech Stack")
        st.markdown("""
        - Python 3.12
        - Streamlit
        - Google Gemini (via Bytez)
        - SerpAPI
        - LangChain
        """)
    
    # Main content
    show_landing_page()
    
    # Niche Input Section
    st.markdown("### 🎯 Enter Your Niche")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        niche = st.text_input(
            "What niche do you want to create content for?",
            placeholder="e.g., AI productivity tools, sustainable fashion, crypto investing...",
            label_visibility="collapsed"
        )
    
    with col2:
        generate_button = st.button("🚀 Generate Campaign", type="primary", use_container_width=True)
    
    # Example niches
    st.markdown("""
    <div class="niche-examples">
        <strong>💡 Example Niches:</strong> AI productivity tools • Sustainable fashion • 
        Crypto investing • Fitness for busy professionals • Plant-based cooking • 
        Remote work tips • Mental health awareness • Digital marketing
    </div>
    """, unsafe_allow_html=True)
    
    # Generate campaign
    if generate_button:
        if not niche:
            st.warning("⚠️ Please enter a niche first!")
        else:
            st.markdown("---")
            st.markdown(f"## 🎬 Generating Campaign for: **{niche}**")
            
            result = run_pipeline_with_ui(niche)
            
            if result:
                output_dir, scripts, trends, keywords, summary = result
                
                # Success message
                st.markdown("""
                <div class="success-box">
                    ✨ Your viral content campaign is ready! ✨
                </div>
                """, unsafe_allow_html=True)
                
                # Results Display
                st.markdown("---")
                st.markdown("## 📊 Campaign Results")
                
                # Tabs for different content
                tab1, tab2, tab3, tab4, tab5 = st.tabs([
                    "📱 TikTok", "💼 LinkedIn", "🐦 X (Twitter)", "🎨 Visual", "📈 Analytics"
                ])
                
                with tab1:
                    st.markdown("### TikTok Video Script")
                    if 'tiktok' in scripts:
                        st.text_area("Script", scripts['tiktok'], height=400, label_visibility="collapsed")
                        st.download_button(
                            "📥 Download TikTok Script",
                            scripts['tiktok'],
                            file_name=f"tiktok_script_{datetime.now().strftime('%Y%m%d')}.txt",
                            mime="text/plain"
                        )
                
                with tab2:
                    st.markdown("### LinkedIn Post")
                    if 'linkedin' in scripts:
                        st.text_area("Post", scripts['linkedin'], height=400, label_visibility="collapsed")
                        st.download_button(
                            "📥 Download LinkedIn Post",
                            scripts['linkedin'],
                            file_name=f"linkedin_post_{datetime.now().strftime('%Y%m%d')}.txt",
                            mime="text/plain"
                        )
                
                with tab3:
                    st.markdown("### X (Twitter) Thread")
                    if 'x_thread' in scripts:
                        st.text_area("Thread", scripts['x_thread'], height=400, label_visibility="collapsed")
                        st.download_button(
                            "📥 Download X Thread",
                            scripts['x_thread'],
                            file_name=f"x_thread_{datetime.now().strftime('%Y%m%d')}.txt",
                            mime="text/plain"
                        )
                
                with tab4:
                    st.markdown("### Hero Image")
                    hero_image_path = output_dir / "hero_image.png"
                    if hero_image_path.exists():
                        st.image(str(hero_image_path), use_container_width=True)
                        
                        with open(hero_image_path, 'rb') as f:
                            st.download_button(
                                "📥 Download Hero Image",
                                f.read(),
                                file_name=f"hero_image_{datetime.now().strftime('%Y%m%d')}.png",
                                mime="image/png"
                            )
                    
                    # Show image prompt
                    prompt_path = output_dir / "hero_image_prompt.txt"
                    if prompt_path.exists():
                        with open(prompt_path, 'r', encoding='utf-8') as f:
                            st.markdown("#### Image Generation Prompt")
                            st.text_area("Prompt", f.read(), height=200, label_visibility="collapsed")
                
                with tab5:
                    st.markdown("### Campaign Analytics")
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Trending Topics", len(trends))
                    with col2:
                        st.metric("SEO Keywords", len(keywords))
                    with col3:
                        st.metric("Platforms", len(scripts))
                    
                    st.markdown("#### Top Keywords")
                    for kw in keywords[:3]:
                        st.markdown(f"- **{kw['keyword']}** ({kw['competition']} competition)")
                    
                    st.markdown("#### Trending Topics")
                    for trend in trends:
                        with st.expander(f"{trend['rank']}. {trend['title']}"):
                            st.write(trend['snippet'])
                            if trend.get('link'):
                                st.markdown(f"[Read more]({trend['link']})")
                
                # Download complete campaign
                st.markdown("---")
                st.markdown("""
                <div class="download-section">
                    <h3 style="margin-top: 0;">📦 Download Complete Campaign</h3>
                    <p>Get all files in a single ZIP archive</p>
                </div>
                """, unsafe_allow_html=True)
                
                zip_data = create_zip_archive(output_dir)
                st.download_button(
                    "📥 Download Complete Campaign (ZIP)",
                    zip_data,
                    file_name=f"viral_campaign_{niche.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d')}.zip",
                    mime="application/zip",
                    use_container_width=True
                )
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #6b7280; padding: 2rem 0;">
        <p>Built with ❤️ using Streamlit, Bytez API, and Google Gemini</p>
        <p style="font-size: 0.9rem;">© 2026 Viral Content Studio • All Rights Reserved</p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
