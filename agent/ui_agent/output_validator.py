"""
Output validation for ensuring strict JSON compliance
"""
import json
import re
from typing import List, Dict, Any


def validate_json_output(output: str) -> List[Dict[str, Any]]:
    """
    Validate and parse JSON output from LLM
    
    Ensures output is:
    - Valid JSON
    - An array of objects
    - Each object has required fields: type, path, lang, content
    
    Args:
        output: Raw output from LLM
        
    Returns:
        Parsed and validated list of file objects
        
    Raises:
        ValueError: If output is invalid
    """
    # Clean output - remove markdown code blocks if present
    cleaned = _clean_output(output)
    
    # Try to parse JSON
    try:
        parsed = json.loads(cleaned)
    except json.JSONDecodeError as e:
        # Try to fix common issues
        fixed = _attempt_json_fix(cleaned)
        try:
            parsed = json.loads(fixed)
        except json.JSONDecodeError:
            raise ValueError(
                f"Invalid JSON output. Parse error: {str(e)}\n"
                f"Output preview: {cleaned[:500]}..."
            )
    
    # Validate structure
    if not isinstance(parsed, list):
        raise ValueError(
            "Output must be a JSON array. "
            f"Got: {type(parsed).__name__}"
        )
    
    if len(parsed) == 0:
        raise ValueError("Output array is empty")
    
    # Validate each file object
    validated_files = []
    for i, item in enumerate(parsed):
        validated = _validate_file_object(item, i)
        validated_files.append(validated)
    
    return validated_files


def _clean_output(output: str) -> str:
    """
    Clean LLM output to extract JSON
    
    Removes:
    - Markdown code blocks
    - Explanatory text before/after JSON
    - Extra whitespace
    """
    # Remove markdown code blocks
    output = re.sub(r'^```json\s*', '', output, flags=re.MULTILINE)
    output = re.sub(r'^```\s*', '', output, flags=re.MULTILINE)
    output = output.strip()
    
    # Try to find JSON array boundaries
    # Look for outermost [ ... ]
    start_idx = output.find('[')
    end_idx = output.rfind(']')
    
    if start_idx != -1 and end_idx != -1 and end_idx > start_idx:
        output = output[start_idx:end_idx + 1]
    
    return output


def _attempt_json_fix(text: str) -> str:
    """
    Attempt to fix common JSON errors
    
    - Add missing commas
    - Fix trailing commas
    - Escape unescaped quotes in strings
    """
    # Remove trailing commas before ] or }
    text = re.sub(r',(\s*[}\]])', r'\1', text)
    
    # Try to balance braces
    open_braces = text.count('{')
    close_braces = text.count('}')
    if open_braces > close_braces:
        text += '}' * (open_braces - close_braces)
    
    open_brackets = text.count('[')
    close_brackets = text.count(']')
    if open_brackets > close_brackets:
        text += ']' * (open_brackets - close_brackets)
    
    return text


def _validate_file_object(obj: Any, index: int) -> Dict[str, str]:
    """
    Validate a single file object
    
    Required fields:
    - type: "file"
    - path: relative file path
    - lang: language/syntax
    - content: file content
    """
    if not isinstance(obj, dict):
        raise ValueError(
            f"File object at index {index} is not a dictionary. "
            f"Got: {type(obj).__name__}"
        )
    
    # Check required fields
    required_fields = ['type', 'path', 'lang', 'content']
    missing = [f for f in required_fields if f not in obj]
    
    if missing:
        raise ValueError(
            f"File object at index {index} missing required fields: {missing}\n"
            f"Object keys: {list(obj.keys())}"
        )
    
    # Validate type
    if obj['type'] != 'file':
        raise ValueError(
            f"File object at index {index} has invalid type: {obj['type']}. "
            "Expected: 'file'"
        )
    
    # Validate path
    if not obj['path'] or not isinstance(obj['path'], str):
        raise ValueError(
            f"File object at index {index} has invalid path: {obj['path']}"
        )
    
    # Validate lang
    if not obj['lang'] or not isinstance(obj['lang'], str):
        raise ValueError(
            f"File object at index {index} has invalid lang: {obj['lang']}"
        )
    
    # Validate content
    if not isinstance(obj['content'], str):
        raise ValueError(
            f"File object at index {index} has invalid content type: "
            f"{type(obj['content']).__name__}. Expected: str"
        )
    
    if len(obj['content']) == 0:
        raise ValueError(
            f"File object at index {index} has empty content"
        )
    
    return {
        'type': obj['type'],
        'path': obj['path'],
        'lang': obj['lang'],
        'content': obj['content']
    }


def validate_file_completeness(file_obj: Dict) -> bool:
    """
    Check if file content appears complete (not truncated)
    
    Args:
        file_obj: File object to check
        
    Returns:
        True if file appears complete
    """
    content = file_obj['content']
    
    # Check for truncation markers
    truncation_markers = [
        '// CONTINUED IN NEXT SEGMENT',
        '/* TRUNCATED */',
        '...',
    ]
    
    for marker in truncation_markers:
        if marker in content:
            return False
    
    # Check if JSX/React files have proper closing
    if file_obj['lang'] in ['javascript-jsx', 'typescript-jsx']:
        # Should have export statement
        has_export = 'export' in content
        
        # Should have balanced braces (rough check)
        open_braces = content.count('{')
        close_braces = content.count('}')
        balanced = abs(open_braces - close_braces) <= 1
        
        return has_export and balanced
    
    return True


def summarize_output(files: List[Dict]) -> Dict[str, Any]:
    """
    Generate summary of validated output
    
    Args:
        files: List of validated file objects
        
    Returns:
        Summary statistics
    """
    return {
        'total_files': len(files),
        'by_language': _count_by_language(files),
        'total_size': sum(len(f['content']) for f in files),
        'files': [f['path'] for f in files]
    }


def _count_by_language(files: List[Dict]) -> Dict[str, int]:
    """Count files by language"""
    counts = {}
    for f in files:
        lang = f['lang']
        counts[lang] = counts.get(lang, 0) + 1
    return counts
