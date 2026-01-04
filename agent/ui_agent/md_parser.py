"""
Markdown parser for extracting project topic and description
"""
import re
from typing import Dict


def extract_topic_and_description(md_text: str) -> Dict[str, str]:
    """
    Extract project topic and description from markdown text
    
    Looks for:
    - First H1 heading as topic
    - Line immediately following H1 as description
    - Or first paragraph as description
    
    Args:
        md_text: Raw markdown content
        
    Returns:
        Dictionary with 'topic' and 'description' keys
    """
    lines = md_text.splitlines()
    topic = ""
    description = ""
    
    # Find first H1 heading
    for i, line in enumerate(lines):
        if line.startswith("# "):
            topic = line.replace("# ", "").strip()
            
            # Look for description in next non-empty line
            for j in range(i + 1, len(lines)):
                next_line = lines[j].strip()
                if next_line and not next_line.startswith("#"):
                    description = next_line
                    break
            break
    
    # Fallback: use filename or generic if no H1 found
    if not topic:
        # Try H2 or H3
        for line in lines:
            if line.startswith("## "):
                topic = line.replace("## ", "").strip()
                break
            elif line.startswith("### "):
                topic = line.replace("### ", "").strip()
                break
        
        if not topic:
            topic = "React Project"
    
    # If no description found, look for first substantial paragraph
    if not description:
        for line in lines:
            stripped = line.strip()
            if (stripped and 
                not stripped.startswith("#") and 
                not stripped.startswith("-") and
                not stripped.startswith("*") and
                len(stripped) > 20):
                description = stripped
                break
    
    if not description:
        description = "A React application requiring UI/UX enhancement"
    
    return {
        "topic": topic,
        "description": description
    }


def extract_additional_context(md_text: str) -> Dict[str, any]:
    """
    Extract additional context like features, tech stack, etc.
    
    Args:
        md_text: Raw markdown content
        
    Returns:
        Dictionary with extracted context
    """
    context = {
        "features": [],
        "tech_stack": [],
        "requirements": []
    }
    
    lines = md_text.splitlines()
    current_section = None
    
    for line in lines:
        lower_line = line.lower()
        
        # Detect sections
        if "feature" in lower_line and line.startswith("#"):
            current_section = "features"
        elif "tech" in lower_line or "stack" in lower_line and line.startswith("#"):
            current_section = "tech_stack"
        elif "requirement" in lower_line and line.startswith("#"):
            current_section = "requirements"
        
        # Extract bullet points
        if current_section and (line.strip().startswith("-") or line.strip().startswith("*")):
            item = re.sub(r'^[-*]\s*', '', line.strip())
            if item:
                context[current_section].append(item)
    
    return context
