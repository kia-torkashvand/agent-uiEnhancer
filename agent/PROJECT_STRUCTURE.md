# UI Enhancement Agent - Project Structure

```
ui-enhancement-agent/
│
├── ui_agent/                    # Core Python package
│   ├── __init__.py             # Package exports
│   ├── agent.py                # Main orchestration
│   ├── md_parser.py            # Markdown parsing
│   ├── project_reader.py       # File scanning
│   ├── search.py               # UI pattern research
│   ├── prompt.py               # Prompt construction
│   ├── llm.py                  # OpenAI integration
│   ├── output_validator.py     # JSON validation
│   └── run.py                  # CLI entry point
│
├── web/                        # Web interface
│   └── index.html              # Beautiful UI
│
├── examples/                   # Example files
│   ├── project.md              # Sample project description
│   ├── before/                 # Original components
│   │   └── TaskCard.jsx
│   └── after/                  # Enhanced components
│       └── TaskCard.jsx
│
├── docs/                       # Documentation
│   └── COMPARISON.md           # Before/after analysis
│
├── README.md                   # Main documentation
├── requirements.txt            # Python dependencies
├── LICENSE                     # MIT License
├── .env.example               # Environment template
└── .gitignore                 # Git ignore rules
```

## Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set API key
export OPENAI_API_KEY="sk-..."

# 3. Run the agent
python -m ui_agent.run -m examples/project.md -p ./my-react-app

# 4. View web interface
python -m http.server 8000 --directory web
```

## Architecture Overview

```
┌─────────────────────────────────────────────────────────┐
│                   UI Enhancement Agent                   │
└─────────────────────────────────────────────────────────┘
                           │
        ┌──────────────────┼──────────────────┐
        ▼                  ▼                  ▼
   Input Layer       Processing Layer    Output Layer
        │                  │                  │
   ┌────────┐         ┌─────────┐       ┌──────────┐
   │Markdown│────────▶│ Parser  │       │          │
   └────────┘         └─────────┘       │ Enhanced │
   ┌────────┐         ┌─────────┐       │  Files   │
   │ React  │────────▶│ Scanner │       │   JSON   │
   │ Files  │         └─────────┘       │          │
   └────────┘              │            └──────────┘
                     ┌─────────┐             │
                     │Research │             │
                     └─────────┘             │
                           │                 │
                     ┌─────────┐             │
                     │   LLM   │─────────────┘
                     └─────────┘
                           │
                     ┌─────────┐
                     │Validator│
                     └─────────┘
```

## Module Responsibilities

### agent.py
- Main orchestration loop
- Coordinates all modules
- Handles file I/O
- Progress reporting

### md_parser.py
- Extracts project topic
- Parses description
- Identifies features
- Detects tech stack

### project_reader.py
- Scans directory tree
- Filters relevant files
- Reads file content
- Generates file metadata

### search.py
- Topic analysis
- Pattern matching
- UI/UX recommendations
- Design system suggestions

### prompt.py
- System prompt construction
- User prompt formatting
- Context assembly
- Validation prompts

### llm.py
- OpenAI API calls
- Retry logic
- Token estimation
- Model configuration

### output_validator.py
- JSON parsing
- Schema validation
- Completeness checks
- Error reporting

## Usage Patterns

### CLI Mode
```bash
python -m ui_agent.run -m project.md -p ./app -o ./enhanced
```

### Python API
```python
from ui_agent import UIEnhancementAgent

agent = UIEnhancementAgent(api_key="sk-...")
result = agent.enhance_project("project.md", "./app")
```

### Web Interface
```html
Open web/index.html in browser
Upload project files
Click "Enhance UI/UX"
```

## Extension Points

1. **Custom UI Patterns** → Edit `search.py`
2. **Additional Validators** → Extend `output_validator.py`
3. **New File Types** → Update `project_reader.py`
4. **Alternative LLMs** → Modify `llm.py`
5. **Git Integration** → Add to `agent.py`
6. **Preview Server** → Create new module

## Configuration

All configuration via environment variables:
- `OPENAI_API_KEY` - Required
- `OPENAI_MODEL` - Optional (default: gpt-4o)
- `OPENAI_TEMPERATURE` - Optional (default: 0.3)

## Testing

```bash
# Test individual modules
python -c "from ui_agent import extract_topic_and_description; print(extract_topic_and_description('# Test'))"

# Dry run (no API call)
python -m ui_agent.run -m project.md -p . --dry-run

# Verbose mode
python -m ui_agent.run -m project.md -p . -v
```

## Production Deployment

1. Set up virtual environment
2. Install dependencies
3. Configure environment variables
4. Set up logging
5. Deploy as API or CLI tool
6. Monitor LLM usage and costs

## Success Criteria

✅ All business logic preserved
✅ UI significantly enhanced
✅ Valid JSON output
✅ No functionality broken
✅ Responsive design applied
✅ Animations smooth and purposeful
