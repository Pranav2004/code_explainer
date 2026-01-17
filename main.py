#!/usr/bin/env python3
"""
Universal Code Explainer - CLI Tool

Explains code from ANY programming language in simple English.
Works with: Python, JavaScript, TypeScript, Java, C, C++, C#, Go, Rust,
            Ruby, PHP, Swift, Kotlin, SQL, Bash/Shell, HTML, CSS

Usage:
    python main.py                        # Interactive mode
    python main.py <file>                 # Explain a file
    python main.py -c "<code>"            # Explain a snippet
    python main.py -l python -c "x = 5"   # Specify language
    python main.py --help                 # Show help

No external dependencies - pure Python 3!
"""

import sys
import os
import argparse
import io

# Fix Windows console encoding for Unicode
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

from typing import Optional

# Add current directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from language_detector import detect_language, LanguageDetector
from explainer import explain, format_explanation, format_all_explanations


# =============================================================================
# ANSI Colors
# =============================================================================

class Colors:
    """ANSI color codes for terminal output."""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    MAGENTA = '\033[95m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    RESET = '\033[0m'
    
    @classmethod
    def disable(cls):
        """Disable colors (for non-terminal output)."""
        for attr in ['HEADER', 'BLUE', 'CYAN', 'GREEN', 'YELLOW', 
                     'RED', 'MAGENTA', 'BOLD', 'DIM', 'RESET']:
            setattr(cls, attr, '')


# =============================================================================
# CLI Functions
# =============================================================================

def print_banner():
    """Print the application banner."""
    banner = f"""
{Colors.CYAN}╔══════════════════════════════════════════════════════════════════════╗
║                                                                      ║
║   {Colors.BOLD}🌍 UNIVERSAL CODE EXPLAINER{Colors.RESET}{Colors.CYAN}                                      ║
║                                                                      ║
║   Explains code from ANY language in simple English                  ║
║   Tells you what each line does AND what happens next                ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝{Colors.RESET}
"""
    print(banner)


def print_help():
    """Print detailed help message."""
    languages = LanguageDetector.get_supported_languages()
    lang_list = ', '.join(languages[:10]) + ', ...'
    
    help_text = f"""
{Colors.BOLD}USAGE:{Colors.RESET}
    python main.py                           Interactive mode
    python main.py <file>                    Explain a code file
    python main.py -c "<code>"               Explain a code snippet
    python main.py -l <language> -c "<code>" Specify language explicitly

{Colors.BOLD}OPTIONS:{Colors.RESET}
    -c, --code <code>      Code snippet to explain
    -l, --language <lang>  Specify programming language (auto-detected if omitted)
    -f, --file <file>      File to explain (same as positional argument)
    -a, --analogy          Show helpful analogies for concepts
    --no-color             Disable colored output
    -h, --help             Show this help message

{Colors.BOLD}SUPPORTED LANGUAGES:{Colors.RESET}
    {lang_list}

{Colors.BOLD}EXAMPLES:{Colors.RESET}
    {Colors.DIM}# Explain a Python file{Colors.RESET}
    python main.py script.py
    
    {Colors.DIM}# Explain a JavaScript snippet{Colors.RESET}
    python main.py -c "const x = [1, 2, 3].map(n => n * 2);"
    
    {Colors.DIM}# Explain SQL with language hint{Colors.RESET}
    python main.py -l sql -c "SELECT * FROM users WHERE age > 18"
    
    {Colors.DIM}# Interactive mode - type code, get explanations{Colors.RESET}
    python main.py

{Colors.BOLD}INTERACTIVE MODE COMMANDS:{Colors.RESET}
    Type any code and press Enter to get an explanation.
    
    {Colors.YELLOW}help{Colors.RESET}      Show available commands
    {Colors.YELLOW}lang{Colors.RESET}      Show/change current language
    {Colors.YELLOW}clear{Colors.RESET}     Clear the screen
    {Colors.YELLOW}analogy{Colors.RESET}   Toggle analogy display
    {Colors.YELLOW}quit{Colors.RESET}      Exit the program

{Colors.BOLD}NO DEPENDENCIES!{Colors.RESET}
    This tool uses only Python's standard library.
    Just download and run - no pip install needed.
"""
    print(help_text)


def clear_screen():
    """Clear the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


def explain_file(filepath: str, language: Optional[str] = None, 
                show_analogy: bool = False, use_colors: bool = True):
    """Explain a code file."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            code = f.read()
        
        # Detect language from extension if not provided
        if not language:
            detected, confidence = detect_language(code, filepath)
            language = detected
            print(f"\n{Colors.DIM}Detected language: {language} ({confidence:.0%} confidence){Colors.RESET}")
        
        print(f"\n{Colors.BOLD}Explaining: {Colors.CYAN}{filepath}{Colors.RESET}\n")
        
        explanations = explain(code, language, filepath)
        output = format_all_explanations(explanations, show_analogy, use_colors)
        print(output)
        
    except FileNotFoundError:
        print(f"{Colors.RED}Error: File '{filepath}' not found.{Colors.RESET}")
        sys.exit(1)
    except Exception as e:
        print(f"{Colors.RED}Error reading file: {e}{Colors.RESET}")
        sys.exit(1)


def explain_snippet(code: str, language: Optional[str] = None,
                   show_analogy: bool = False, use_colors: bool = True):
    """Explain a code snippet."""
    # Detect language if not provided
    if not language:
        detected, confidence = detect_language(code)
        language = detected
        print(f"\n{Colors.DIM}Detected language: {language} ({confidence:.0%} confidence){Colors.RESET}")
    else:
        print(f"\n{Colors.DIM}Language: {language}{Colors.RESET}")
    
    print(f"\n{Colors.BOLD}Explaining code snippet:{Colors.RESET}\n")
    
    explanations = explain(code, language)
    output = format_all_explanations(explanations, show_analogy, use_colors)
    print(output)


def interactive_mode(use_colors: bool = True):
    """Run in interactive mode."""
    print_banner()
    
    print(f"{Colors.GREEN}Welcome! Type any code and press Enter to get an explanation.{Colors.RESET}")
    print(f"Type {Colors.YELLOW}'help'{Colors.RESET} for commands, {Colors.YELLOW}'quit'{Colors.RESET} to exit.\n")
    
    current_language = None  # Auto-detect by default
    show_analogy = True
    multi_line_mode = False
    multi_line_buffer = []
    
    while True:
        try:
            # Prompt
            if multi_line_mode:
                prompt = f"{Colors.DIM}...{Colors.RESET} "
            else:
                lang_hint = f"[{current_language}]" if current_language else "[auto]"
                prompt = f"{Colors.CYAN}{lang_hint}>{Colors.RESET} "
            
            line = input(prompt)
            
            # Handle multi-line input (lines ending with : { or \)
            if not multi_line_mode and (line.rstrip().endswith(':') or 
                                         line.rstrip().endswith('{') or
                                         line.rstrip().endswith('\\')):
                multi_line_mode = True
                multi_line_buffer = [line.rstrip('\\')]
                continue
            
            if multi_line_mode:
                if line.strip() == '':
                    # Empty line ends multi-line mode
                    multi_line_mode = False
                    code = '\n'.join(multi_line_buffer)
                    multi_line_buffer = []
                else:
                    multi_line_buffer.append(line.rstrip('\\'))
                    continue
            else:
                code = line
            
            # Handle commands
            cmd = code.lower().strip()
            
            if cmd in ('quit', 'exit', 'q'):
                print(f"\n{Colors.GREEN}Happy coding! 👋{Colors.RESET}\n")
                break
            
            if cmd == 'help':
                print_interactive_help()
                continue
            
            if cmd == 'clear':
                clear_screen()
                print_banner()
                continue
            
            if cmd == 'analogy':
                show_analogy = not show_analogy
                status = "ON" if show_analogy else "OFF"
                print(f"{Colors.YELLOW}Analogies: {status}{Colors.RESET}\n")
                continue
            
            if cmd == 'lang':
                print(f"\n{Colors.BOLD}Current language:{Colors.RESET} {current_language or 'auto-detect'}")
                print(f"\n{Colors.BOLD}Supported languages:{Colors.RESET}")
                languages = LanguageDetector.get_supported_languages()
                print(', '.join(languages))
                print(f"\nTo set: type {Colors.YELLOW}lang <name>{Colors.RESET} (e.g., 'lang python')")
                print(f"To auto-detect: type {Colors.YELLOW}lang auto{Colors.RESET}\n")
                continue
            
            if cmd.startswith('lang '):
                new_lang = cmd[5:].strip()
                if new_lang == 'auto':
                    current_language = None
                    print(f"{Colors.GREEN}Language set to: auto-detect{Colors.RESET}\n")
                elif new_lang in LanguageDetector.get_supported_languages():
                    current_language = new_lang
                    print(f"{Colors.GREEN}Language set to: {new_lang}{Colors.RESET}\n")
                else:
                    print(f"{Colors.RED}Unknown language: {new_lang}{Colors.RESET}")
                    print(f"Supported: {', '.join(LanguageDetector.get_supported_languages())}\n")
                continue
            
            if not code.strip():
                continue
            
            # Explain the code
            try:
                explanations = explain(code, current_language)
                
                if not current_language:
                    detected, _ = detect_language(code)
                    print(f"{Colors.DIM}(detected: {detected}){Colors.RESET}")
                
                output = format_all_explanations(explanations, show_analogy, use_colors)
                print(output)
                print()
                
            except Exception as e:
                print(f"{Colors.RED}Error explaining code: {e}{Colors.RESET}\n")
            
        except KeyboardInterrupt:
            print(f"\n\n{Colors.GREEN}Goodbye! 👋{Colors.RESET}\n")
            break
        except EOFError:
            print(f"\n{Colors.GREEN}Goodbye! 👋{Colors.RESET}\n")
            break


def print_interactive_help():
    """Print help for interactive mode."""
    help_text = f"""
{Colors.BOLD}INTERACTIVE COMMANDS:{Colors.RESET}
    {Colors.YELLOW}help{Colors.RESET}           Show this help
    {Colors.YELLOW}quit{Colors.RESET}           Exit (also: exit, q)
    {Colors.YELLOW}clear{Colors.RESET}          Clear the screen
    {Colors.YELLOW}lang{Colors.RESET}           Show/change language setting
    {Colors.YELLOW}lang <name>{Colors.RESET}    Set language (e.g., 'lang python')
    {Colors.YELLOW}lang auto{Colors.RESET}      Enable auto-detection
    {Colors.YELLOW}analogy{Colors.RESET}        Toggle analogy display

{Colors.BOLD}MULTI-LINE INPUT:{Colors.RESET}
    Lines ending with {Colors.CYAN}:{Colors.RESET} {Colors.CYAN}{{{Colors.CYAN}}}{Colors.RESET} or {Colors.CYAN}\\{Colors.RESET} start multi-line mode.
    Press Enter on an empty line to finish and explain.

{Colors.BOLD}TIPS:{Colors.RESET}
    • Auto-detection works for most code
    • Set language manually for short snippets
    • Analogies help understand programming concepts
"""
    print(help_text)


# =============================================================================
# Main Entry Point
# =============================================================================

def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='Universal Code Explainer - Explains code from any language',
        add_help=False
    )
    
    parser.add_argument('file', nargs='?', help='File to explain')
    parser.add_argument('-c', '--code', help='Code snippet to explain')
    parser.add_argument('-l', '--language', help='Programming language')
    parser.add_argument('-f', '--file-arg', dest='file_arg', help='File to explain')
    parser.add_argument('-a', '--analogy', action='store_true', help='Show analogies')
    parser.add_argument('--no-color', action='store_true', help='Disable colors')
    parser.add_argument('-h', '--help', action='store_true', help='Show help')
    
    args = parser.parse_args()
    
    # Check if output is not a terminal
    use_colors = sys.stdout.isatty() and not args.no_color
    if not use_colors:
        Colors.disable()
    
    # Help
    if args.help:
        print_banner()
        print_help()
        return
    
    # File mode (from -f or positional)
    filepath = args.file_arg or args.file
    if filepath:
        explain_file(filepath, args.language, args.analogy, use_colors)
        return
    
    # Code snippet mode
    if args.code:
        explain_snippet(args.code, args.language, args.analogy, use_colors)
        return
    
    # Interactive mode (default)
    interactive_mode(use_colors)


if __name__ == "__main__":
    main()
