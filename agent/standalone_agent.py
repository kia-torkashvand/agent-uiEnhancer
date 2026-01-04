"""
UI Enhancement Agent - Standalone Version
All-in-one file - no dependencies on other files needed!

USAGE:
1. Put your OpenAI API key in the API_KEY variable below
2. Put your project markdown in the MARKDOWN variable below
3. Run: python standalone_agent.py
4. Get output.json with enhanced React components!
"""

import os
import json
import re

# ========================================
# CONFIGURATION - CHANGE THESE!
# ========================================

API_KEY = "sk-your-openai-api-key-here"  # ← PUT YOUR API KEY HERE!

MARKDOWN = """
# My React App

A description of my React application.

## Features
- Feature 1
- Feature 2
- Feature 3
"""

# ========================================
# CODE BELOW - DON'T MODIFY
# ========================================

def extract_topic(md_text):
    """Extract project topic from markdown"""
    lines = md_text.strip().split('\n')
    for line in lines:
        if line.startswith('# '):
            return line.replace('# ', '').strip()
    return "React Project"

def get_inspiration_patterns(topic):
    """Get UI patterns based on topic"""
    base_patterns = [
        "Framer Motion animations for smooth transitions",
        "Tailwind CSS utility-first styling",
        "Glassmorphism effects with backdrop-blur",
        "Micro-interactions on hover and focus",
        "Responsive grid layouts",
        "Dark mode support",
        "Gradient backgrounds"
    ]
    
    topic_lower = topic.lower()
    
    if any(word in topic_lower for word in ["shop", "store", "commerce", "product"]):
        return base_patterns + [
            "Product card hover effects with zoom",
            "Add-to-cart animations",
            "Trust badges and social proof"
        ]
    elif any(word in topic_lower for word in ["dashboard", "analytics", "data"]):
        return base_patterns + [
            "Chart animations with progressive reveal",
            "Stat cards with number counters",
            "Data tables with sorting"
        ]
    elif any(word in topic_lower for word in ["portfolio", "creative", "gallery"]):
        return base_patterns + [
            "Masonry grid layout",
            "Parallax scrolling effects",
            "Full-screen hero sections"
        ]
    else:
        return base_patterns

def build_system_prompt():
    """Build system prompt for LLM"""
    return """You are an Autonomous React UI/UX Enhancement Agent.

MISSION:
Enhance React UI/UX based on project topic while preserving ALL business logic.

CORE RULES:
- Preserve ALL: useState, useEffect, event handlers, API calls, props, context
- Modify ONLY: JSX structure, styles, animations
- Use: Framer Motion, Tailwind CSS, modern CSS

OUTPUT FORMAT (STRICT):
Return ONLY a valid JSON array. No explanations, no markdown.

[
  {
    "type": "file",
    "path": "src/components/Example.jsx",
    "lang": "javascript-jsx",
    "content": "FULL FILE CONTENT HERE"
  }
]

ENHANCEMENTS TO APPLY:
- Framer Motion animations (page transitions, hover effects)
- Tailwind CSS utility classes
- Responsive design (mobile, tablet, desktop)
- Loading states and skeletons
- Smooth transitions
- Visual feedback for interactions
- Dark mode support
- Micro-interactions

REMEMBER: Return ONLY valid JSON array, nothing else."""

def build_user_prompt(topic, markdown, patterns):
    """Build user prompt"""
    patterns_text = "\n".join(f"- {p}" for p in patterns)
    
    return f"""PROJECT TOPIC: {topic}

PROJECT DESCRIPTION:
{markdown}

UI/UX PATTERNS TO APPLY:
{patterns_text}

TASK:
Create enhanced React components for this project.
Apply modern UI/UX patterns appropriate for the topic.
Use Framer Motion for animations and Tailwind CSS for styling.

Return ONLY a JSON array of enhanced file objects.
Each file must have: type, path, lang, content"""

def clean_json_output(output):
    """Clean and parse JSON from LLM output"""
    # Remove markdown code blocks
    output = re.sub(r'^```json\s*', '', output, flags=re.MULTILINE)
    output = re.sub(r'^```\s*', '', output, flags=re.MULTILINE)
    output = output.strip()
    
    # Find JSON array
    start = output.find('[')
    end = output.rfind(']')
    if start != -1 and end != -1:
        output = output[start:end + 1]
    
    return output

def call_openai(system_prompt, user_prompt, api_key):
    """Call OpenAI API"""
    try:
        from openai import OpenAI
    except ImportError:
        print("\n❌ ERROR: OpenAI package not installed!")
        print("Run: pip install openai")
        print("\nOr install with: pip install openai requests")
        exit(1)
    
    if not api_key or api_key == "sk-your-openai-api-key-here":
        print("\n❌ ERROR: Please set your OpenAI API key!")
        print("Edit this file and change the API_KEY variable at the top")
        exit(1)
    
    print("🤖 Calling OpenAI API...")
    print("⏳ This may take 30-90 seconds...\n")
    
    client = OpenAI(api_key=api_key)
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.3,
            max_tokens=16000
        )
        
        return response.choices[0].message.content
    
    except Exception as e:
        print(f"\n❌ OpenAI API Error: {str(e)}")
        print("\nPossible issues:")
        print("- Invalid API key")
        print("- No credits/quota remaining")
        print("- Network connection problem")
        exit(1)

def main():
    """Main function"""
    print("╔" + "═" * 58 + "╗")
    print("║" + " " * 10 + "UI Enhancement Agent" + " " * 29 + "║")
    print("║" + " " * 12 + "Standalone Version" + " " * 29 + "║")
    print("╚" + "═" * 58 + "╝\n")
    
    # Extract topic
    topic = extract_topic(MARKDOWN)
    print(f"📄 Project Topic: {topic}")
    
    # Get inspiration patterns
    patterns = get_inspiration_patterns(topic)
    print(f"🎨 Found {len(patterns)} UI patterns")
    
    # Build prompts
    system_prompt = build_system_prompt()
    user_prompt = build_user_prompt(topic, MARKDOWN, patterns)
    
    print(f"📝 Prompt size: ~{len(system_prompt + user_prompt):,} characters\n")
    
    # Call OpenAI
    raw_output = call_openai(system_prompt, user_prompt, API_KEY)
    
    print("✅ Received response from OpenAI")
    print("🔍 Parsing JSON...\n")
    
    # Clean and parse JSON
    try:
        cleaned = clean_json_output(raw_output)
        enhanced_files = json.loads(cleaned)
        
        if not isinstance(enhanced_files, list):
            raise ValueError("Output is not a JSON array")
        
        print(f"✨ Successfully parsed {len(enhanced_files)} enhanced files!\n")
        
        # Save to file
        output_data = {
            "topic": topic,
            "file_count": len(enhanced_files),
            "files": enhanced_files
        }
        
        with open('output.json', 'w', encoding='utf-8') as f:
            json.dump(output_data, f, indent=2, ensure_ascii=False)
        
        print("=" * 60)
        print("✅ SUCCESS!")
        print("=" * 60)
        print(f"📁 Output saved to: output.json")
        print(f"📊 Files generated: {len(enhanced_files)}")
        print("\nGenerated files:")
        for file in enhanced_files:
            size_kb = len(file.get('content', '')) / 1024
            print(f"  • {file.get('path', 'unknown')} ({size_kb:.1f} KB)")
        
        print("\n💡 Next steps:")
        print("1. Open output.json")
        print("2. Extract the 'content' from each file")
        print("3. Create those files in your React project")
        print("4. Install: npm install framer-motion")
        print("5. Enjoy your enhanced UI!\n")
        
    except json.JSONDecodeError as e:
        print(f"❌ JSON Parse Error: {str(e)}")
        print("\nRaw output saved to: raw_output.txt")
        with open('raw_output.txt', 'w', encoding='utf-8') as f:
            f.write(raw_output)
        print("Please check the raw output and try again")
        exit(1)
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        exit(1)

if __name__ == '__main__':
    main()
