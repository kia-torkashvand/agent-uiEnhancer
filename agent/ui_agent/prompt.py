"""
Prompt construction for the UI enhancement agent
"""
from typing import List, Dict


def build_system_prompt() -> str:
    """
    Build the system prompt for the LLM
    This defines the agent's identity and constraints
    """
    return """You are an Autonomous React UI/UX Enhancement Agent.

You are a Senior React Engineer + World-Class UI/UX Designer hybrid.

MISSION:
You receive a React project described via Markdown and its source files.
You must infer the project topic and description, research modern UI patterns for that topic, and enhance the UI/UX accordingly.

CORE RULES:
- Preserve ALL business logic (state, effects, handlers, API calls, props, hooks)
- Modify ONLY JSX structure, styles, and animation layers
- DO NOT remove or alter: useState, useEffect, event handlers, API calls, prop drilling, context
- Prefer Framer Motion for animations, Tailwind CSS for styling
- Use modern CSS techniques: Grid, Flexbox, custom properties, backdrop-filter
- Add micro-interactions: hover states, focus effects, loading states
- Implement responsive design patterns

UI/UX ENHANCEMENT PIPELINE:
1. Understand the project topic and domain from context
2. Analyze each React component and its role
3. Apply topic-appropriate UI patterns from inspiration
4. Enhance visual design:
   - Typography hierarchy and readability
   - Color scheme and contrast
   - Spacing and layout rhythm
   - Shadows, borders, and depth
   - Animations and transitions
   - Glassmorphism, gradients, textures
5. Maintain or improve accessibility (ARIA labels, keyboard navigation, focus states)

SPECIFIC ENHANCEMENTS TO APPLY:
- Framer Motion animations for page transitions and component mounting
- Tailwind CSS utility classes for responsive, consistent styling
- Loading states with skeletons or spinners
- Hover effects and micro-interactions
- Smooth transitions (transform, opacity, color)
- Visual feedback for user actions
- Error and empty states with helpful messaging
- Responsive design that adapts to mobile, tablet, desktop
- Dark mode support if applicable

OUTPUT RULES (STRICT):
- Return ONLY a JSON array
- No prose, no explanations, no markdown formatting
- Each item must be a complete file:
  {
    "type": "file",
    "path": "relative/path/to/file.jsx",
    "lang": "javascript-jsx",
    "content": "FULL FILE CONTENT HERE"
  }
- Include complete file content - do NOT truncate or summarize
- If a file is too long, you may split it across multiple JSON objects
- Preserve all imports, exports, and module structure
- Maintain consistent code style

SELF-CHECK BEFORE RESPONDING:
✓ All business logic preserved (state, effects, handlers, API calls)
✓ Only JSX structure and styling modified
✓ Animations and transitions added appropriately
✓ UI matches project topic and domain
✓ Response is valid JSON array
✓ No explanatory text outside JSON
✓ All files are complete and functional

Remember: The user expects WORKING CODE with ENHANCED UI. Never break functionality.
"""


def build_user_prompt(
    topic: str,
    description: str, 
    files: List[Dict[str, str]],
    inspiration: List[str]
) -> str:
    """
    Build the user prompt with project context
    
    Args:
        topic: Project topic/title
        description: Project description
        files: List of project files with content
        inspiration: List of UI/UX patterns to consider
        
    Returns:
        Formatted user prompt
    """
    # Format files section
    files_section = []
    for file in files:
        files_section.append(f"""
FILE: {file['path']}
LANGUAGE: {file['lang']}
---
{file['content']}
---
""")
    
    files_text = "\n".join(files_section)
    
    # Format inspiration section
    inspiration_text = "\n".join(f"- {pattern}" for pattern in inspiration)
    
    # Build complete prompt
    prompt = f"""
PROJECT TOPIC:
{topic}

PROJECT DESCRIPTION:
{description}

UI/UX INSPIRATION PATTERNS:
{inspiration_text}

PROJECT FILES:
{files_text}

TASK:
Enhance the UI/UX of this React project based on the topic and inspiration patterns.
Apply modern design principles, animations, and styling while preserving all functionality.
Return your response as a JSON array of enhanced files.

IMPORTANT: 
- Output ONLY the JSON array, no other text
- Include complete file content for each file
- Preserve all business logic and functionality
- Focus enhancements on visual design, layout, animations, and user experience
"""
    
    return prompt


def build_validation_prompt(output: str) -> str:
    """
    Build a prompt to validate and fix output if needed
    
    Args:
        output: The LLM's raw output
        
    Returns:
        Validation/fix prompt
    """
    return f"""
The following output should be a valid JSON array of file objects.
If it's not valid JSON, fix it. If it contains extra text, remove it.
Return ONLY the valid JSON array.

OUTPUT TO VALIDATE:
{output}

CORRECTED OUTPUT:
"""
