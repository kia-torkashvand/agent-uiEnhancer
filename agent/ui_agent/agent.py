"""
Autonomous React UI/UX Enhancement Agent
Main orchestration module
"""
import json
from typing import Dict, List, Any
from .md_parser import extract_topic_and_description
from .project_reader import read_project_files
from .search import search_inspiration
from .prompt import build_system_prompt, build_user_prompt
from .llm import call_llm
from .output_validator import validate_json_output


class UIEnhancementAgent:
    """Main agent that orchestrates the UI enhancement pipeline"""
    
    def __init__(self, api_key: str = None):
        """
        Initialize the agent
        
        Args:
            api_key: OpenAI API key (uses env var OPENAI_API_KEY if not provided)
        """
        self.api_key = api_key
        self.system_prompt = build_system_prompt()
    
    def enhance_project(
        self, 
        markdown_path: str, 
        project_path: str,
        output_path: str = None
    ) -> Dict[str, Any]:
        """
        Main pipeline: enhance a React project's UI/UX
        
        Args:
            markdown_path: Path to project.md file
            project_path: Path to React project directory
            output_path: Optional path to write enhanced files
            
        Returns:
            Dictionary containing enhanced files and metadata
        """
        print("🚀 Starting UI Enhancement Agent...")
        
        # Step 1: Extract project metadata
        print("📄 Parsing project markdown...")
        with open(markdown_path, 'r', encoding='utf-8') as f:
            md_text = f.read()
        
        metadata = extract_topic_and_description(md_text)
        print(f"   Topic: {metadata['topic']}")
        print(f"   Description: {metadata['description'][:100]}...")
        
        # Step 2: Scan project files
        print("📂 Scanning React project files...")
        files = read_project_files(project_path)
        print(f"   Found {len(files)} files")
        
        # Step 3: Research UI inspiration
        print("🔍 Researching UI/UX inspiration...")
        inspiration = search_inspiration(metadata['topic'])
        print(f"   Found {len(inspiration)} inspiration sources")
        
        # Step 4: Build prompt
        print("✍️  Building enhancement prompt...")
        user_prompt = build_user_prompt(
            topic=metadata['topic'],
            description=metadata['description'],
            files=files,
            inspiration=inspiration
        )
        
        # Step 5: Call LLM
        print("🤖 Calling LLM for UI enhancement...")
        raw_output = call_llm(
            system_prompt=self.system_prompt,
            user_prompt=user_prompt,
            api_key=self.api_key
        )
        
        # Step 6: Validate and parse output
        print("✅ Validating output...")
        enhanced_files = validate_json_output(raw_output)
        print(f"   Generated {len(enhanced_files)} enhanced files")
        
        # Step 7: Write output if path provided
        if output_path:
            print(f"💾 Writing enhanced files to {output_path}...")
            self._write_output_files(enhanced_files, output_path)
        
        print("✨ Enhancement complete!")
        
        return {
            'metadata': metadata,
            'original_file_count': len(files),
            'enhanced_files': enhanced_files,
            'inspiration_sources': inspiration
        }
    
    def _write_output_files(self, files: List[Dict], output_path: str):
        """Write enhanced files to disk"""
        import os
        
        for file_info in files:
            full_path = os.path.join(output_path, file_info['path'])
            os.makedirs(os.path.dirname(full_path), exist_ok=True)
            
            with open(full_path, 'w', encoding='utf-8') as f:
                f.write(file_info['content'])
            
            print(f"   ✓ {file_info['path']}")


def run_agent(markdown_path: str, project_path: str, api_key: str = None):
    """
    Convenience function to run the agent
    
    Args:
        markdown_path: Path to project.md
        project_path: Path to React project
        api_key: Optional OpenAI API key
        
    Returns:
        Enhancement results
    """
    agent = UIEnhancementAgent(api_key=api_key)
    return agent.enhance_project(markdown_path, project_path)
