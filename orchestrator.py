"""
24/7 Viral Content Studio - Orchestrator
Central pipeline manager with Blackboard pattern for state management
"""

import os
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, Any
from dotenv import load_dotenv

from agents import TrendSpotter, SEOGrounder, Scriptwriter, CreativeDirector


class Blackboard:
    """Shared state management for multi-agent communication"""
    
    def __init__(self):
        self.state: Dict[str, Any] = {
            'niche': None,
            'trends': [],
            'keywords': [],
            'scripts': {},
            'hero_image_path': None,
            'timestamp': None,
            'output_dir': None
        }
    
    def set(self, key: str, value: Any):
        """Set a value in the blackboard"""
        self.state[key] = value
    
    def get(self, key: str, default=None) -> Any:
        """Get a value from the blackboard"""
        return self.state.get(key, default)
    
    def get_all(self) -> Dict[str, Any]:
        """Get the entire state"""
        return self.state.copy()


class ContentStudioOrchestrator:
    """Central manager for the multi-agent pipeline"""
    
    def __init__(self):
        # Load environment variables
        load_dotenv()
        
        # Try to get API keys from Streamlit secrets first, then fall back to .env
        try:
            import streamlit as st
            self.bytez_api_key = st.secrets.get("BYTEZ_API_KEY") or os.getenv("BYTEZ_API_KEY")
            self.serpapi_key = st.secrets.get("SERPAPI_API_KEY") or os.getenv("SERPAPI_API_KEY")
        except:
            # Not running in Streamlit, use environment variables
            self.bytez_api_key = os.getenv("BYTEZ_API_KEY")
            self.serpapi_key = os.getenv("SERPAPI_API_KEY")
        
        # Validate API keys
        if not self.bytez_api_key:
            raise ValueError("BYTEZ_API_KEY not found in environment variables or Streamlit secrets")
        if not self.serpapi_key:
            raise ValueError("SERPAPI_API_KEY not found in environment variables or Streamlit secrets")
        
        # Initialize blackboard
        self.blackboard = Blackboard()
        
        # Initialize agents
        self.trend_spotter = TrendSpotter(
            serpapi_key=self.serpapi_key,
            bytez_api_key=self.bytez_api_key
        )
        self.seo_grounder = SEOGrounder(bytez_api_key=self.bytez_api_key)
        self.scriptwriter = Scriptwriter(bytez_api_key=self.bytez_api_key)
        self.creative_director = CreativeDirector(bytez_api_key=self.bytez_api_key)
        
        print("✅ Content Studio initialized successfully!")
        print(f"📡 Connected to Bytez API")
        print(f"🔍 Connected to SerpAPI")
        print()
    
    def create_output_directory(self) -> Path:
        """Create timestamped output directory"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_dir = Path("outputs") / timestamp
        output_dir.mkdir(parents=True, exist_ok=True)
        
        self.blackboard.set('timestamp', timestamp)
        self.blackboard.set('output_dir', str(output_dir))
        
        print(f"📁 Created output directory: {output_dir}")
        print()
        return output_dir
    
    def save_json(self, filename: str, data: Any, output_dir: Path):
        """Save data as JSON file"""
        filepath = output_dir / filename
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"💾 Saved: {filename}")
    
    def save_text(self, filename: str, content: str, output_dir: Path):
        """Save content as text file"""
        filepath = output_dir / filename
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"💾 Saved: {filename}")
    
    def run_pipeline(self, niche: str):
        """Execute the complete multi-agent pipeline"""
        print("="*60)
        print(f"🚀 STARTING VIRAL CONTENT STUDIO PIPELINE")
        print(f"🎯 Niche: {niche}")
        print("="*60)
        print()
        
        # Store niche in blackboard
        self.blackboard.set('niche', niche)
        
        # Create output directory
        output_dir = self.create_output_directory()
        
        try:
            # STAGE 1: Trend Discovery
            print("📊 STAGE 1: TREND DISCOVERY")
            print("-" * 60)
            trends = self.trend_spotter.discover_trends(niche)
            self.blackboard.set('trends', trends)
            self.save_json('trends.json', trends, output_dir)
            print(f"✅ Discovered {len(trends)} trending topics")
            print()
            
            # STAGE 2: SEO Keyword Analysis
            print("🔍 STAGE 2: SEO KEYWORD ANALYSIS")
            print("-" * 60)
            keywords = self.seo_grounder.find_keywords(trends, niche)
            self.blackboard.set('keywords', keywords)
            self.save_json('keywords.json', keywords, output_dir)
            print(f"✅ Identified {len(keywords)} keywords")
            print()
            
            # STAGE 3: Content Creation
            print("✍️ STAGE 3: CONTENT CREATION")
            print("-" * 60)
            scripts = self.scriptwriter.write_content(trends, keywords, niche)
            self.blackboard.set('scripts', scripts)
            
            # Save individual scripts
            if 'tiktok' in scripts:
                self.save_text('tiktok_script.txt', scripts['tiktok'], output_dir)
            if 'linkedin' in scripts:
                self.save_text('linkedin_post.txt', scripts['linkedin'], output_dir)
            if 'x_thread' in scripts:
                self.save_text('x_thread.txt', scripts['x_thread'], output_dir)
            
            print(f"✅ Created content for {len(scripts)} platforms")
            print()
            
            # STAGE 4: Visual Design
            print("🎨 STAGE 4: VISUAL DESIGN")
            print("-" * 60)
            hero_image_path = output_dir / "hero_image.png"
            image_prompt_path = self.creative_director.create_hero_image(
                trends, keywords, niche, str(hero_image_path)
            )
            self.blackboard.set('hero_image_path', str(hero_image_path))
            print(f"✅ Generated hero image concept")
            print()
            
            # STAGE 5: Campaign Summary
            print("📋 STAGE 5: CAMPAIGN SUMMARY")
            print("-" * 60)
            summary = self.create_campaign_summary()
            self.save_json('campaign_summary.json', summary, output_dir)
            print(f"✅ Created campaign summary")
            print()
            
            # Final report
            print("="*60)
            print("🎉 PIPELINE COMPLETED SUCCESSFULLY!")
            print("="*60)
            print()
            print(f"📂 All files saved to: {output_dir}")
            print()
            print("📄 Generated Files:")
            print(f"   • trends.json - {len(trends)} trending topics")
            print(f"   • keywords.json - {len(keywords)} SEO keywords")
            print(f"   • tiktok_script.txt - TikTok video script")
            print(f"   • linkedin_post.txt - LinkedIn post")
            print(f"   • x_thread.txt - X (Twitter) thread")
            print(f"   • hero_image.png - Campaign visual")
            print(f"   • hero_image_prompt.txt - Image generation prompt")
            print(f"   • campaign_summary.json - Complete campaign data")
            print()
            print("✨ Your viral content campaign is ready!")
            print()
            
            return output_dir
            
        except Exception as e:
            print()
            print("❌ ERROR in pipeline execution:")
            print(f"   {str(e)}")
            print()
            raise
    
    def create_campaign_summary(self) -> Dict[str, Any]:
        """Create a comprehensive campaign summary"""
        state = self.blackboard.get_all()
        
        summary = {
            'campaign_info': {
                'niche': state['niche'],
                'timestamp': state['timestamp'],
                'output_directory': state['output_dir']
            },
            'trends': {
                'count': len(state['trends']),
                'topics': [t['title'] for t in state['trends']]
            },
            'keywords': {
                'count': len(state['keywords']),
                'list': [k['keyword'] for k in state['keywords']],
                'top_keyword': state['keywords'][0]['keyword'] if state['keywords'] else None
            },
            'content': {
                'platforms': list(state['scripts'].keys()),
                'tiktok_ready': 'tiktok' in state['scripts'],
                'linkedin_ready': 'linkedin' in state['scripts'],
                'x_ready': 'x_thread' in state['scripts']
            },
            'visuals': {
                'hero_image': state['hero_image_path']
            }
        }
        
        return summary


def main():
    """Main entry point for the Content Studio"""
    print()
    print("╔════════════════════════════════════════════════════════════╗")
    print("║                                                            ║")
    print("║           24/7 VIRAL CONTENT STUDIO                        ║")
    print("║           Multi-Agent Content Pipeline                     ║")
    print("║                                                            ║")
    print("╚════════════════════════════════════════════════════════════╝")
    print()
    
    try:
        # Initialize orchestrator
        orchestrator = ContentStudioOrchestrator()
        
        # Get niche from user
        niche = input("🎯 Enter your niche (e.g., 'AI productivity tools'): ").strip()
        
        if not niche:
            print("❌ Niche cannot be empty!")
            return
        
        print()
        
        # Run the pipeline
        output_dir = orchestrator.run_pipeline(niche)
        
        print(f"🎊 Campaign files are ready in: {output_dir.absolute()}")
        print()
        
    except KeyboardInterrupt:
        print()
        print("⚠️ Pipeline interrupted by user")
        print()
    except Exception as e:
        print()
        print(f"💥 Fatal error: {str(e)}")
        print()
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
