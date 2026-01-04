# UI Enhancement Agent

> **Autonomous React UI/UX Enhancement System**

An intelligent agent that automatically enhances React project UI/UX by analyzing project context, researching modern design patterns, and applying topic-appropriate improvements while preserving all business logic.

---

## ✨ Features

- **🎭 Topic-Aware Design** - Analyzes project topic and applies contextually relevant UI patterns
- **🔒 Logic Preservation** - Preserves all business logic, state, effects, and functionality
- **✨ Modern Animations** - Adds Framer Motion animations and smooth CSS transitions
- **🎨 Tailwind Styling** - Implements utility-first CSS with custom design tokens
- **📱 Responsive Design** - Ensures perfect display across all devices
- **🌙 Dark Mode Support** - Implements theming with CSS custom properties
- **⚡ Micro-interactions** - Hover effects, loading states, and visual feedback

---

## 🏗️ Architecture

```
ui_agent/
├── agent.py              # Main orchestration loop
├── md_parser.py          # Extract topic & description from markdown
├── project_reader.py     # Scan and read React project files
├── search.py             # UI/UX inspiration patterns
├── prompt.py             # System and user prompt construction
├── llm.py                # OpenAI API wrapper
├── output_validator.py   # Strict JSON validation
├── run.py                # CLI entry point
└── __init__.py          # Package exports
```

### Agent Pipeline

```
Markdown Input → Topic Extraction
              → Project File Scan
              → Inspiration Research
              → Topic-Aware Strategy
              → UI Enhancement (LLM)
              → JSON Validation
              → Enhanced Files Output
```

---

## 🚀 Quick Start

### Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Set OpenAI API key
export OPENAI_API_KEY="sk-..."
```

### Basic Usage

```bash
# Enhance a React project
python -m ui_agent.run \
  -m project.md \
  -p ./my-react-app \
  -o ./enhanced
```

### Python API

```python
from ui_agent import UIEnhancementAgent

agent = UIEnhancementAgent(api_key="sk-...")

result = agent.enhance_project(
    markdown_path="project.md",
    project_path="./my-react-app",
    output_path="./enhanced"
)

print(f"Enhanced {len(result['enhanced_files'])} files")
```

---

## 📖 Usage Examples

### Command Line Interface

```bash
# Basic enhancement
python -m ui_agent.run -m README.md -p ./src

# With output directory
python -m ui_agent.run -m project.md -p . -o ./enhanced

# With custom API key
python -m ui_agent.run -m docs/PROJECT.md -p ./app -k sk-...

# Dry run (preview without calling LLM)
python -m ui_agent.run -m project.md -p . --dry-run

# Verbose output
python -m ui_agent.run -m project.md -p . -v
```

### Project Markdown Format

The agent extracts project context from markdown:

```markdown
# E-Commerce Product Gallery

A modern product browsing experience with filtering and cart management.

## Features
- Product grid with infinite scroll
- Advanced filtering and sorting
- Shopping cart with animations
- Checkout flow
```

The agent will:
1. Extract topic: "E-Commerce Product Gallery"
2. Extract description: "A modern product browsing experience..."
3. Apply e-commerce UI patterns (product cards, cart animations, trust badges, etc.)

---

## 🎨 Topic-Specific Enhancements

The agent applies different UI patterns based on project topic:

### E-Commerce / Shopping
- Product card hover effects with zoom
- Add-to-cart animations
- Filtering with transitions
- Trust badges and social proof

### Dashboard / Analytics
- Chart animations with progressive reveal
- Stat cards with number counters
- Data tables with sorting/pagination
- Collapsible sidebar navigation

### Portfolio / Creative
- Masonry grid layouts
- Parallax scrolling
- Full-screen hero sections
- Rich media storytelling

### Blog / Content
- Typography-first design
- Reading progress indicator
- Smooth scroll navigation
- Related content cards

### Social / Community
- Infinite scroll with optimistic updates
- Real-time notification badges
- User avatars with status
- Nested comment threads

### Finance / Banking
- Card UI for accounts
- Animated balance displays
- Transaction history
- Security indicators

---

## 🔧 Configuration

### Environment Variables

```bash
# Required
OPENAI_API_KEY=sk-...

# Optional
OPENAI_MODEL=gpt-4o  # Default model
OPENAI_TEMPERATURE=0.3  # Creativity vs consistency
```

### Project Structure Requirements

The agent works with standard React projects:

```
my-react-app/
├── src/
│   ├── components/
│   │   ├── Button.jsx
│   │   └── Card.jsx
│   ├── App.jsx
│   └── index.js
├── package.json
└── README.md  (or project.md)
```

Supported file types:
- `.js`, `.jsx` - JavaScript/React
- `.ts`, `.tsx` - TypeScript/React
- `.css`, `.scss`, `.sass` - Stylesheets

---

## 📊 Output Format

The agent returns a **strict JSON array** of file objects:

```json
[
  {
    "type": "file",
    "path": "src/components/Button.jsx",
    "lang": "javascript-jsx",
    "content": "import React from 'react';\nimport { motion } from 'framer-motion';\n\nexport const Button = ({ children, onClick }) => {\n  return (\n    <motion.button\n      whileHover={{ scale: 1.05 }}\n      whileTap={{ scale: 0.95 }}\n      onClick={onClick}\n      className=\"px-6 py-3 bg-gradient-to-r from-indigo-500 to-purple-600 text-white rounded-lg shadow-lg hover:shadow-xl transition-shadow\"\n    >\n      {children}\n    </motion.button>\n  );\n};"
  }
]
```

---

## 🎯 Core Principles

### Preservation Rules

The agent **NEVER** modifies:
- ✅ `useState` hooks
- ✅ `useEffect` hooks
- ✅ Event handlers (`onClick`, `onChange`, etc.)
- ✅ API calls
- ✅ Props and prop drilling
- ✅ Context providers/consumers
- ✅ Business logic

### Enhancement Focus

The agent **ONLY** modifies:
- ✨ JSX structure and layout
- ✨ CSS classes and styling
- ✨ Animation layers
- ✨ Visual hierarchy
- ✨ Micro-interactions
- ✨ Responsive breakpoints

---

## 🛠️ Development

### Running Tests

```bash
# Test markdown parsing
python -c "from ui_agent import extract_topic_and_description; print(extract_topic_and_description('# Test\nDescription'))"

# Test file reading
python -c "from ui_agent import read_project_files; print(len(read_project_files('.')))"

# Test inspiration search
python -c "from ui_agent import search_inspiration; print(search_inspiration('dashboard'))"
```

### Extending the Agent

#### Add Custom UI Patterns

Edit `ui_agent/search.py`:

```python
def search_inspiration(topic: str) -> List[str]:
    # Add your custom patterns
    if "my-custom-topic" in topic.lower():
        topic_patterns.extend([
            "Custom pattern 1",
            "Custom pattern 2"
        ])
```

#### Integrate Real GitHub Search

```python
# In search.py
from github import Github

def search_github_repos(query: str):
    g = Github(token)
    repos = g.search_repositories(f"{query} react ui", sort="stars")
    return [repo.html_url for repo in repos[:5]]
```

#### Add AST Parsing

```bash
pip install @babel/parser
```

```python
# Use AST to ensure logic preservation
import esprima

def validate_logic_preservation(original, enhanced):
    original_ast = esprima.parseModule(original)
    enhanced_ast = esprima.parseModule(enhanced)
    # Compare AST nodes for state, effects, handlers
```

---

## 🌐 Web Interface

A beautiful web UI is included in `web/index.html`:

```bash
# Serve locally
python -m http.server 8000 --directory web

# Open http://localhost:8000
```

Features:
- Drag-and-drop file upload
- Real-time progress tracking
- Visual status updates
- Download enhanced files

---

## 📚 Advanced Usage

### Batch Processing

```python
from pathlib import Path
from ui_agent import UIEnhancementAgent

agent = UIEnhancementAgent()
projects = Path("./projects").glob("*/")

for project in projects:
    md_file = project / "README.md"
    if md_file.exists():
        result = agent.enhance_project(
            markdown_path=str(md_file),
            project_path=str(project),
            output_path=str(project / "enhanced")
        )
        print(f"✓ Enhanced {project.name}")
```

### Custom LLM Models

```python
from ui_agent import call_llm

response = call_llm(
    system_prompt=system_prompt,
    user_prompt=user_prompt,
    model="gpt-4-turbo",  # or "gpt-3.5-turbo"
    temperature=0.2,
    max_tokens=20000
)
```

### Validation Hooks

```python
from ui_agent.output_validator import validate_json_output

def custom_validator(output: str):
    files = validate_json_output(output)
    
    # Custom validation logic
    for file in files:
        if "useState" not in file['content']:
            print(f"Warning: {file['path']} missing state")
    
    return files
```

---

## 🚧 Roadmap

- [ ] **AST Parsing** - Deep logic validation via @babel/parser
- [ ] **Git Integration** - Auto-create branches for enhanced code
- [ ] **Live Preview** - Vite-powered preview server
- [ ] **Multi-Agent** - Split into Researcher / Designer / Builder
- [ ] **Vector DB** - Store and retrieve UI pattern library
- [ ] **CI Integration** - GitHub Actions workflow
- [ ] **Diff Validation** - Compare before/after diffs
- [ ] **Component Library** - Pre-built enhancement templates

---

## 📝 License

MIT License - See LICENSE file for details

---

## 🤝 Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Submit a pull request

---

## 💡 Tips

### Best Results

- ✅ Provide detailed project markdown with clear topic/description
- ✅ Use meaningful component names
- ✅ Organize files in logical directories
- ✅ Include package.json with dependencies

### Common Issues

**Issue**: "Invalid JSON output"
**Solution**: Check LLM response format, increase max_tokens

**Issue**: "API key not found"
**Solution**: Set OPENAI_API_KEY environment variable

**Issue**: "Logic was modified"
**Solution**: The agent has strict preservation rules - report as bug

---

## 📞 Support

- **Documentation**: See inline code comments
- **Issues**: GitHub Issues
- **Examples**: See `examples/` directory

---

**Built with ❤️ by the UI Agent Team**

*Transform your React UIs with autonomous intelligence*
