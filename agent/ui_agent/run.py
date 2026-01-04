"""
UI Enhancement Agent - Main Entry Point
Run this script to enhance a React project's UI/UX
"""
import argparse
import sys
import os
import json
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from ui_agent.agent import UIEnhancementAgent


def main():
    """Main entry point for CLI"""
    parser = argparse.ArgumentParser(
        description="Autonomous React UI/UX Enhancement Agent",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python run.py -m project.md -p ./my-react-app
  python run.py -m README.md -p ./src -o ./enhanced
  python run.py -m docs/PROJECT.md -p . --api-key sk-xxx
        """
    )
    
    parser.add_argument(
        '-m', '--markdown',
        required=True,
        help='Path to project markdown file (e.g., project.md)'
    )
    
    parser.add_argument(
        '-p', '--project',
        required=True,
        help='Path to React project directory'
    )
    
    parser.add_argument(
        '-o', '--output',
        help='Output directory for enhanced files (optional)'
    )
    
    parser.add_argument(
        '-k', '--api-key',
        help='OpenAI API key (or set OPENAI_API_KEY env var)'
    )
    
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Enable verbose output'
    )
    
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Preview without calling LLM (shows prompt only)'
    )
    
    args = parser.parse_args()
    
    # Validate inputs
    if not os.path.exists(args.markdown):
        print(f"❌ Error: Markdown file not found: {args.markdown}")
        sys.exit(1)
    
    if not os.path.exists(args.project):
        print(f"❌ Error: Project directory not found: {args.project}")
        sys.exit(1)
    
    # Show banner
    print("╔" + "═" * 58 + "╗")
    print("║" + " " * 10 + "UI/UX Enhancement Agent" + " " * 25 + "║")
    print("║" + " " * 8 + "Autonomous React UI Enhancement" + " " * 19 + "║")
    print("╚" + "═" * 58 + "╝")
    print()
    
    # Dry run mode
    if args.dry_run:
        print("🔍 DRY RUN MODE - No LLM calls will be made\n")
        preview_prompt(args.markdown, args.project)
        return
    
    # Run agent
    try:
        agent = UIEnhancementAgent(api_key=args.api_key)
        
        result = agent.enhance_project(
            markdown_path=args.markdown,
            project_path=args.project,
            output_path=args.output
        )
        
        # Show summary
        print("\n" + "=" * 60)
        print("📊 Enhancement Summary")
        print("=" * 60)
        print(f"Topic: {result['metadata']['topic']}")
        print(f"Original files: {result['original_file_count']}")
        print(f"Enhanced files: {len(result['enhanced_files'])}")
        print(f"Inspiration sources: {len(result['inspiration_sources'])}")
        
        if args.verbose:
            print("\n📁 Enhanced files:")
            for f in result['enhanced_files']:
                size_kb = len(f['content']) / 1024
                print(f"  • {f['path']} ({size_kb:.1f} KB)")
        
        print("\n✅ Enhancement complete!")
        
        if not args.output:
            print("\n💡 Tip: Use -o flag to save enhanced files to disk")
            print("   Example: python run.py -m project.md -p . -o ./enhanced")
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)


def preview_prompt(markdown_path: str, project_path: str):
    """Preview the prompt that would be sent to LLM"""
    from ui_agent.md_parser import extract_topic_and_description
    from ui_agent.project_reader import read_project_files, get_file_summary
    from ui_agent.search import search_inspiration
    from ui_agent.prompt import build_system_prompt, build_user_prompt
    
    # Read markdown
    with open(markdown_path, 'r') as f:
        md_text = f.read()
    
    metadata = extract_topic_and_description(md_text)
    files = read_project_files(project_path)
    summary = get_file_summary(files)
    inspiration = search_inspiration(metadata['topic'])
    
    print("📄 Project Metadata:")
    print(f"  Topic: {metadata['topic']}")
    print(f"  Description: {metadata['description'][:100]}...")
    
    print("\n📂 Project Files:")
    print(f"  Total: {summary['total_files']}")
    print(f"  Components: {len(summary['components'])}")
    print("  By language:")
    for lang, count in summary['by_language'].items():
        print(f"    {lang}: {count}")
    
    print("\n🎨 Inspiration Patterns:")
    for i, pattern in enumerate(inspiration[:5], 1):
        print(f"  {i}. {pattern}")
    
    print("\n📝 System Prompt Preview:")
    system_prompt = build_system_prompt()
    print(system_prompt[:500] + "...")
    
    print("\n📝 User Prompt Preview:")
    user_prompt = build_user_prompt(
        metadata['topic'],
        metadata['description'],
        files[:2],  # Show first 2 files only
        inspiration
    )
    print(user_prompt[:1000] + "...")
    
    print(f"\n📊 Total prompt size: ~{len(system_prompt + user_prompt):,} characters")


if __name__ == '__main__':
    main()
