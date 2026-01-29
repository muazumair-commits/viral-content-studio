"""
24/7 Viral Content Studio - Multi-Agent System
Agent implementations using Bytez API for Gemini models
"""

import os
import json
from typing import Dict, List, Any
from serpapi import GoogleSearch
from langchain.schema import HumanMessage, SystemMessage
from langchain_bytez import BytezChatModel


class BaseAgent:
    """Base class for all agents with common functionality"""
    
    def __init__(self, name: str, bytez_api_key: str = None):
        self.name = name
        self.bytez_api_key = bytez_api_key or os.getenv("BYTEZ_API_KEY")
        
    def log(self, action: str):
        """Log agent activity"""
        print(f"🤖 Agent [{self.name}] is {action}...")


class TrendSpotter(BaseAgent):
    """Agent that discovers trending topics using SerpAPI"""
    
    def __init__(self, serpapi_key: str = None, bytez_api_key: str = None):
        super().__init__("TrendSpotter", bytez_api_key)
        self.serpapi_key = serpapi_key or os.getenv("SERPAPI_API_KEY")
        
    def discover_trends(self, niche: str) -> List[Dict[str, str]]:
        """Fetch top 3 trending news items in the given niche"""
        self.log(f"discovering trends in '{niche}'")
        
        try:
            # Search for trending news in the niche
            params = {
                "q": f"{niche} trending news",
                "api_key": self.serpapi_key,
                "num": 3,
                "tbm": "nws"  # News search
            }
            
            search = GoogleSearch(params)
            results = search.get_dict()
            
            trends = []
            news_results = results.get("news_results", [])[:3]
            
            for idx, item in enumerate(news_results, 1):
                trend = {
                    "rank": idx,
                    "title": item.get("title", ""),
                    "snippet": item.get("snippet", ""),
                    "source": item.get("source", ""),
                    "link": item.get("link", "")
                }
                trends.append(trend)
                
            self.log(f"found {len(trends)} trending topics")
            return trends
            
        except Exception as e:
            self.log(f"encountered error: {str(e)}")
            # Return fallback trends
            return [{
                "rank": 1,
                "title": f"Latest developments in {niche}",
                "snippet": f"Exploring the newest trends and innovations in {niche}",
                "source": "Industry News",
                "link": ""
            }]


class SEOGrounder(BaseAgent):
    """Agent that identifies low-competition keywords using Gemini via Bytez"""
    
    def __init__(self, bytez_api_key: str = None):
        super().__init__("SEOGrounder", bytez_api_key)
        
        # Initialize Bytez chat model for Gemini
        self.model = BytezChatModel(
            model_id="gemini-3-flash-preview",
            api_key=self.bytez_api_key,
            capacity={"min": 1, "max": 1},
            params={"max_new_tokens": 1024},
            timeout=10
        )
        
    def find_keywords(self, trends: List[Dict[str, str]], niche: str) -> List[Dict[str, Any]]:
        """Analyze trends and identify 5 low-competition keywords"""
        self.log("analyzing trends for SEO keywords")
        
        # Prepare trend summary
        trend_summary = "\n".join([
            f"{t['rank']}. {t['title']}: {t['snippet']}"
            for t in trends
        ])
        
        system_message = SystemMessage(
            content="You are an expert SEO strategist specializing in identifying low-competition, high-value keywords for social media content."
        )
        
        human_message = HumanMessage(
            content=f"""Based on these trending topics in the {niche} niche:

{trend_summary}

Identify exactly 5 low-competition keywords that would be perfect for viral social media content.
For each keyword, provide:
1. The keyword phrase
2. Competition level (Low/Medium)
3. Relevance score (1-10)
4. Why it's valuable

Format your response as a JSON array with this structure:
[
  {{
    "keyword": "keyword phrase",
    "competition": "Low",
    "relevance": 9,
    "value_proposition": "why this keyword is valuable"
  }}
]

Return ONLY the JSON array, no other text."""
        )
        
        try:
            response = self.model.invoke([system_message, human_message])
            
            # Extract JSON from response
            content = response.content if hasattr(response, 'content') else str(response)
            
            # Try to parse JSON
            import re
            json_match = re.search(r'\[.*\]', content, re.DOTALL)
            if json_match:
                keywords = json.loads(json_match.group())
                self.log(f"identified {len(keywords)} keywords")
                return keywords
            else:
                raise ValueError("No JSON found in response")
                
        except Exception as e:
            self.log(f"error parsing keywords, using fallback: {str(e)}")
            # Fallback keywords
            return [
                {
                    "keyword": f"{niche} tips",
                    "competition": "Low",
                    "relevance": 8,
                    "value_proposition": "Evergreen content opportunity"
                },
                {
                    "keyword": f"how to {niche}",
                    "competition": "Low",
                    "relevance": 9,
                    "value_proposition": "High search intent"
                },
                {
                    "keyword": f"{niche} trends 2026",
                    "competition": "Low",
                    "relevance": 10,
                    "value_proposition": "Timely and relevant"
                },
                {
                    "keyword": f"best {niche} strategies",
                    "competition": "Medium",
                    "relevance": 8,
                    "value_proposition": "Authority building"
                },
                {
                    "keyword": f"{niche} for beginners",
                    "competition": "Low",
                    "relevance": 9,
                    "value_proposition": "Large audience potential"
                }
            ]


class Scriptwriter(BaseAgent):
    """Agent that creates platform-specific content using Gemini via Bytez"""
    
    def __init__(self, bytez_api_key: str = None):
        super().__init__("Scriptwriter", bytez_api_key)
        
        # Initialize Bytez chat model with higher token limit
        self.model = BytezChatModel(
            model_id="gemini-3-flash-preview",
            api_key=self.bytez_api_key,
            capacity={"min": 1, "max": 1},
            params={"max_new_tokens": 4096},
            timeout=10
        )
        
    def write_content(self, trends: List[Dict], keywords: List[Dict], niche: str) -> Dict[str, str]:
        """Generate TikTok script, LinkedIn post, and X thread"""
        self.log("crafting platform-specific content")
        
        # Prepare context
        trend_context = "\n".join([f"- {t['title']}" for t in trends])
        keyword_context = ", ".join([k['keyword'] for k in keywords[:3]])
        
        system_message = SystemMessage(
            content="""You are a viral content creator with expertise in TikTok, LinkedIn, and X (Twitter).
You create engaging, platform-optimized content that drives engagement and builds authority."""
        )
        
        human_message = HumanMessage(
            content=f"""Create a complete social media campaign for the {niche} niche.

TRENDING TOPICS:
{trend_context}

TARGET KEYWORDS: {keyword_context}

Create three pieces of content:

1. TIKTOK SCRIPT (60 seconds)
   - Start with a powerful hook (first 3 seconds)
   - Include pacing notes and visual cues
   - End with a strong CTA
   
2. LINKEDIN POST
   - Professional tone with value-add insights
   - Include relevant hashtags
   - Encourage meaningful discussion
   
3. X (TWITTER) THREAD (5 posts)
   - Tweet 1: Hook that stops the scroll
   - Tweets 2-4: Value-packed insights
   - Tweet 5: CTA and engagement prompt

Format your response EXACTLY like this:

=== TIKTOK SCRIPT ===
[Your TikTok script here]

=== LINKEDIN POST ===
[Your LinkedIn post here]

=== X THREAD ===
Tweet 1: [First tweet]

Tweet 2: [Second tweet]

Tweet 3: [Third tweet]

Tweet 4: [Fourth tweet]

Tweet 5: [Fifth tweet]"""
        )
        
        try:
            response = self.model.invoke([system_message, human_message])
            content = response.content if hasattr(response, 'content') else str(response)
            
            # Parse the structured response
            scripts = self._parse_content(content)
            self.log("completed content creation")
            return scripts
            
        except Exception as e:
            self.log(f"error generating content: {str(e)}")
            return self._fallback_content(niche)
    
    def _parse_content(self, content: str) -> Dict[str, str]:
        """Parse the structured content response"""
        scripts = {}
        
        # Extract TikTok script
        tiktok_match = content.split("=== TIKTOK SCRIPT ===")
        if len(tiktok_match) > 1:
            tiktok_content = tiktok_match[1].split("=== LINKEDIN POST ===")[0].strip()
            scripts['tiktok'] = tiktok_content
        
        # Extract LinkedIn post
        linkedin_match = content.split("=== LINKEDIN POST ===")
        if len(linkedin_match) > 1:
            linkedin_content = linkedin_match[1].split("=== X THREAD ===")[0].strip()
            scripts['linkedin'] = linkedin_content
        
        # Extract X thread
        x_match = content.split("=== X THREAD ===")
        if len(x_match) > 1:
            x_content = x_match[1].strip()
            scripts['x_thread'] = x_content
        
        return scripts
    
    def _fallback_content(self, niche: str) -> Dict[str, str]:
        """Fallback content if generation fails"""
        return {
            'tiktok': f"[HOOK] Stop scrolling! Here's what you need to know about {niche}...\n[Content about {niche}]\n[CTA] Follow for more!",
            'linkedin': f"Insights on {niche} that every professional should know.\n\n#Industry #{niche}",
            'x_thread': f"Tweet 1: 🧵 Thread on {niche}\n\nTweet 2-5: [Content about {niche}]"
        }


class CreativeDirector(BaseAgent):
    """Agent that generates campaign visuals using Gemini vision models via Bytez"""
    
    def __init__(self, bytez_api_key: str = None):
        super().__init__("CreativeDirector", bytez_api_key)
        
        # Initialize Bytez chat model for image generation
        # Note: Using the pro-image model specified
        self.model = BytezChatModel(
            model_id="gemini-3-pro-image-preview",
            api_key=self.bytez_api_key,
            capacity={"min": 1, "max": 1},
            params={"max_new_tokens": 2048},
            timeout=10
        )
        
    def create_hero_image(self, trends: List[Dict], keywords: List[Dict], niche: str, output_path: str) -> str:
        """Generate a cinematic hero image for the campaign"""
        self.log("designing hero image concept")
        
        # Prepare context
        trend_titles = ", ".join([t['title'] for t in trends[:2]])
        top_keywords = ", ".join([k['keyword'] for k in keywords[:3]])
        
        system_message = SystemMessage(
            content="You are a creative director specializing in social media visual design. Create detailed image prompts for AI image generation."
        )
        
        human_message = HumanMessage(
            content=f"""Create a detailed image generation prompt for a hero image for a {niche} social media campaign.

CONTEXT:
- Trending topics: {trend_titles}
- Key themes: {top_keywords}

The image should be:
- Cinematic and eye-catching
- Professional yet engaging
- Suitable for social media (16:9 aspect ratio)
- Modern and on-trend

Provide a detailed prompt for an AI image generator (like DALL-E or Midjourney).
Include: composition, style, colors, mood, and specific visual elements.

Return ONLY the image prompt, nothing else."""
        )
        
        try:
            response = self.model.invoke([system_message, human_message])
            image_prompt = response.content if hasattr(response, 'content') else str(response)
            
            self.log("generated image concept")
            
            # Save the prompt as a text file (actual image generation would require image model)
            prompt_path = output_path.replace('.png', '_prompt.txt')
            with open(prompt_path, 'w', encoding='utf-8') as f:
                f.write(f"IMAGE GENERATION PROMPT:\n\n{image_prompt}\n\n")
                f.write(f"CAMPAIGN CONTEXT:\n")
                f.write(f"Niche: {niche}\n")
                f.write(f"Trends: {trend_titles}\n")
                f.write(f"Keywords: {top_keywords}\n")
            
            self.log(f"saved image prompt to {prompt_path}")
            
            # Create a placeholder image with campaign info
            self._create_placeholder_image(output_path, niche, image_prompt[:100])
            
            return prompt_path
            
        except Exception as e:
            self.log(f"error generating image concept: {str(e)}")
            self._create_placeholder_image(output_path, niche, "Campaign Hero Image")
            return output_path
    
    def _create_placeholder_image(self, output_path: str, niche: str, description: str):
        """Create a placeholder image with campaign information"""
        try:
            from PIL import Image, ImageDraw, ImageFont
            
            # Create a 1920x1080 image (16:9)
            img = Image.new('RGB', (1920, 1080), color=(30, 30, 50))
            draw = ImageDraw.Draw(img)
            
            # Add text
            try:
                font_large = ImageFont.truetype("arial.ttf", 80)
                font_small = ImageFont.truetype("arial.ttf", 40)
            except:
                font_large = ImageFont.load_default()
                font_small = ImageFont.load_default()
            
            # Title
            title = f"{niche.upper()}"
            draw.text((960, 400), title, fill=(255, 255, 255), font=font_large, anchor="mm")
            
            # Subtitle
            subtitle = "VIRAL CONTENT CAMPAIGN"
            draw.text((960, 540), subtitle, fill=(200, 200, 200), font=font_small, anchor="mm")
            
            # Description
            desc_text = description[:50] + "..." if len(description) > 50 else description
            draw.text((960, 640), desc_text, fill=(150, 150, 150), font=font_small, anchor="mm")
            
            # Save
            img.save(output_path)
            self.log(f"created placeholder image at {output_path}")
            
        except Exception as e:
            self.log(f"error creating placeholder image: {str(e)}")
