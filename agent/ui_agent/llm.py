"""
LLM interface for calling OpenAI API
"""
import os
import json
from typing import Optional


def call_llm(
    system_prompt: str,
    user_prompt: str,
    api_key: Optional[str] = None,
    model: str = "gpt-4o",
    temperature: float = 0.3,
    max_tokens: int = 16000
) -> str:
    """
    Call OpenAI API to generate UI enhancements
    
    Args:
        system_prompt: System prompt defining agent behavior
        user_prompt: User prompt with project context
        api_key: OpenAI API key (uses OPENAI_API_KEY env var if not provided)
        model: Model to use
        temperature: Sampling temperature (lower = more focused)
        max_tokens: Maximum tokens to generate
        
    Returns:
        Raw LLM response text
    """
    try:
        from openai import OpenAI
    except ImportError:
        raise ImportError(
            "OpenAI package not installed. "
            "Install with: pip install openai"
        )
    
    # Get API key
    if api_key is None:
        api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key:
        raise ValueError(
            "OpenAI API key not provided. "
            "Set OPENAI_API_KEY environment variable or pass api_key parameter"
        )
    
    # Initialize client
    client = OpenAI(api_key=api_key)
    
    # Make API call
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=temperature,
            max_tokens=max_tokens,
            response_format={"type": "json_object"} if model.startswith("gpt-4") else None
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        raise RuntimeError(f"LLM API call failed: {str(e)}")


def call_llm_with_retry(
    system_prompt: str,
    user_prompt: str,
    api_key: Optional[str] = None,
    max_retries: int = 3,
    **kwargs
) -> str:
    """
    Call LLM with automatic retry on failure
    
    Args:
        system_prompt: System prompt
        user_prompt: User prompt
        api_key: API key
        max_retries: Maximum number of retries
        **kwargs: Additional arguments for call_llm
        
    Returns:
        LLM response
    """
    import time
    
    last_error = None
    
    for attempt in range(max_retries):
        try:
            return call_llm(system_prompt, user_prompt, api_key, **kwargs)
        except Exception as e:
            last_error = e
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt  # Exponential backoff
                print(f"Retry {attempt + 1}/{max_retries} after {wait_time}s...")
                time.sleep(wait_time)
            else:
                raise RuntimeError(
                    f"LLM call failed after {max_retries} attempts: {last_error}"
                )


def estimate_token_count(text: str) -> int:
    """
    Rough estimation of token count
    (Actual tokenization depends on model)
    
    Args:
        text: Input text
        
    Returns:
        Estimated token count
    """
    # Rough estimate: ~4 characters per token
    return len(text) // 4


def split_large_prompt(
    files: list,
    max_tokens: int = 100000
) -> list:
    """
    Split large prompts into chunks if needed
    
    Args:
        files: List of file dictionaries
        max_tokens: Maximum tokens per chunk
        
    Returns:
        List of file chunks
    """
    chunks = []
    current_chunk = []
    current_size = 0
    
    for file in files:
        file_size = estimate_token_count(file["content"])
        
        if current_size + file_size > max_tokens and current_chunk:
            chunks.append(current_chunk)
            current_chunk = [file]
            current_size = file_size
        else:
            current_chunk.append(file)
            current_size += file_size
    
    if current_chunk:
        chunks.append(current_chunk)
    
    return chunks
