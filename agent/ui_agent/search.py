"""
UI/UX inspiration search module
Finds modern design patterns and references
"""
from typing import List, Dict


def search_inspiration(topic: str) -> List[str]:
    """
    Search for UI/UX inspiration based on project topic
    
    In MVP, returns curated patterns. Can be extended with:
    - GitHub API for real repo search
    - Google Custom Search API
    - Dribbble/Behance API
    - Internal pattern library
    
    Args:
        topic: Project topic/domain
        
    Returns:
        List of inspiration references/patterns
    """
    # Base patterns for modern React UIs
    base_patterns = [
        "Framer Motion animations for smooth page transitions",
        "Tailwind CSS utility-first approach with custom design tokens",
        "Glassmorphism effects with backdrop-blur and transparency",
        "Micro-interactions on hover, focus, and click states",
        "Responsive grid layouts with CSS Grid and Flexbox",
        "Dark mode support with CSS custom properties",
        "Skeleton loaders for better perceived performance",
        "Gradient backgrounds and subtle texture overlays"
    ]
    
    # Topic-specific enhancements
    topic_lower = topic.lower()
    topic_patterns = []
    
    # E-commerce/Shopping
    if any(word in topic_lower for word in ["shop", "store", "commerce", "product", "cart"]):
        topic_patterns.extend([
            "Product card hover effects with image zoom and quick-view",
            "Smooth add-to-cart animations with cart icon updates",
            "Filtering and sorting with animated transitions",
            "Product gallery with lightbox and thumbnail navigation",
            "Trust badges and social proof elements"
        ])
    
    # Dashboard/Analytics
    elif any(word in topic_lower for word in ["dashboard", "analytics", "data", "metrics", "admin"]):
        topic_patterns.extend([
            "Chart animations with progressive data reveal",
            "Card-based layout with subtle shadows and borders",
            "Stat cards with animated number counters",
            "Data table with sorting, filtering, and pagination",
            "Sidebar navigation with collapse/expand animations"
        ])
    
    # Portfolio/Creative
    elif any(word in topic_lower for word in ["portfolio", "creative", "gallery", "showcase"]):
        topic_patterns.extend([
            "Masonry grid layout for visual content",
            "Parallax scrolling effects for depth",
            "Full-screen hero sections with video or animated backgrounds",
            "Project case studies with rich media and storytelling",
            "Smooth scrolling and section transitions"
        ])
    
    # Blog/Content
    elif any(word in topic_lower for word in ["blog", "article", "content", "news", "post"]):
        topic_patterns.extend([
            "Typography-first design with clear hierarchy",
            "Reading progress indicator",
            "Table of contents with smooth scroll-to-section",
            "Related content cards with hover effects",
            "Author bio cards with social links"
        ])
    
    # Social/Community
    elif any(word in topic_lower for word in ["social", "chat", "community", "forum", "feed"]):
        topic_patterns.extend([
            "Infinite scroll with optimistic UI updates",
            "Real-time notifications with badge animations",
            "User avatars with status indicators",
            "Comment threads with nested replies",
            "Like/reaction animations with particle effects"
        ])
    
    # Landing Page
    elif any(word in topic_lower for word in ["landing", "marketing", "saas", "website"]):
        topic_patterns.extend([
            "Hero section with compelling headline and CTA",
            "Feature sections with icon illustrations",
            "Social proof: testimonials, logos, ratings",
            "Pricing tables with comparison highlighting",
            "FAQ accordion with smooth expand/collapse"
        ])
    
    # Finance/Banking
    elif any(word in topic_lower for word in ["finance", "banking", "payment", "wallet", "crypto"]):
        topic_patterns.extend([
            "Card UI for accounts and transactions",
            "Balance displays with animated number transitions",
            "Transaction history with icons and categories",
            "Security badges and trust indicators",
            "Charts for spending analytics"
        ])
    
    # Health/Fitness
    elif any(word in topic_lower for word in ["health", "fitness", "workout", "wellness"]):
        topic_patterns.extend([
            "Progress rings and circular progress bars",
            "Calendar view for activity tracking",
            "Goal cards with motivational design",
            "Exercise cards with illustrations or videos",
            "Achievement badges and streak tracking"
        ])
    
    # Combine base and topic-specific patterns
    all_patterns = base_patterns + topic_patterns
    
    return all_patterns[:12]  # Return top 12 patterns


def get_design_system_recommendations(topic: str) -> Dict[str, any]:
    """
    Get design system recommendations for the topic
    
    Returns:
        Dictionary with color schemes, fonts, spacing, etc.
    """
    recommendations = {
        "color_approach": "Use CSS custom properties for consistent theming",
        "typography": "Pair a distinctive display font with a readable body font",
        "spacing": "Use 8px base unit for consistent spacing scale",
        "animations": "Prefer Framer Motion for React; CSS animations for simple effects",
        "responsive": "Mobile-first approach with Tailwind breakpoints"
    }
    
    topic_lower = topic.lower()
    
    # Topic-specific color palettes
    if "finance" in topic_lower or "banking" in topic_lower:
        recommendations["color_palette"] = "Professional blues and greens with high contrast"
    elif "health" in topic_lower or "fitness" in topic_lower:
        recommendations["color_palette"] = "Energetic colors: greens, oranges, vibrant accents"
    elif "creative" in topic_lower or "portfolio" in topic_lower:
        recommendations["color_palette"] = "Bold, expressive palette with unique accent colors"
    elif "e-commerce" in topic_lower or "shop" in topic_lower:
        recommendations["color_palette"] = "Clean, trustworthy palette with clear CTAs"
    else:
        recommendations["color_palette"] = "Balanced palette with clear visual hierarchy"
    
    return recommendations


def search_github_repos(query: str, max_results: int = 5) -> List[Dict]:
    """
    Search GitHub for relevant UI repositories
    
    This is a placeholder for GitHub API integration
    In production, implement with PyGithub or requests
    
    Args:
        query: Search query
        max_results: Maximum number of results
        
    Returns:
        List of repository information
    """
    # Placeholder implementation
    # In production, use GitHub API:
    # from github import Github
    # g = Github(token)
    # repos = g.search_repositories(f"{query} react ui")
    
    return [
        {
            "name": f"{query.title()} UI Examples",
            "description": "Modern React UI patterns and components",
            "stars": 0,
            "url": f"https://github.com/search?q={query}+react+ui"
        }
    ]
