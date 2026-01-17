"""
Universal Code Explainer - Explains code from ANY programming language

This module ties together:
- Language detection
- Pattern matching
- Explanation generation

Provides clear, simple English explanations of what code does
and what will happen next.
"""

import re
import sys
import os
from typing import List, Optional, Tuple, Dict, Any
from dataclasses import dataclass

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from language_detector import detect_language
from tokenizer import UniversalTokenizer, Token
from knowledge_base import (
    LANGUAGE_PATTERNS, 
    UNIVERSAL_CONCEPTS, 
    PatternDef,
    get_patterns_for_language,
    get_concept_info
)


@dataclass
class LineExplanation:
    """Explanation for a single line of code."""
    line_number: int
    original_line: str
    language: str
    pattern_name: Optional[str]
    concept: Optional[str]
    what_it_does: str
    what_happens_next: str
    analogy: Optional[str]
    indent_level: int
    
    def __str__(self):
        return f"Line {self.line_number}: {self.what_it_does}"


class UniversalExplainer:
    """Explains code from any supported programming language."""
    
    def __init__(self, language: Optional[str] = None):
        self.language = language
        self.patterns: List[PatternDef] = []
        
        if language:
            self._load_patterns(language)
    
    def _load_patterns(self, language: str):
        """Load patterns for a specific language."""
        self.language = language.lower()
        self.patterns = get_patterns_for_language(self.language)
    
    def explain_code(self, code: str, language: Optional[str] = None, 
                    filename: Optional[str] = None) -> List[LineExplanation]:
        """
        Explain multiple lines of code.
        
        Args:
            code: The source code to explain
            language: Optional language hint (auto-detected if not provided)
            filename: Optional filename for better language detection
        
        Returns:
            List of LineExplanation objects
        """
        # Detect or use provided language
        if language:
            detected_lang = language.lower()
            confidence = 1.0
        else:
            detected_lang, confidence = detect_language(code, filename)
        
        # Load patterns for this language
        self._load_patterns(detected_lang)
        
        # Explain each line
        explanations = []
        lines = code.split('\n')
        
        for i, line in enumerate(lines, 1):
            if line.strip():  # Skip empty lines
                exp = self.explain_line(line, i, detected_lang)
                explanations.append(exp)
        
        return explanations
    
    def explain_line(self, line: str, line_number: int = 1, 
                    language: Optional[str] = None) -> LineExplanation:
        """
        Explain a single line of code.
        
        Args:
            line: The line of code
            line_number: Line number for display
            language: The programming language
        
        Returns:
            LineExplanation object
        """
        if language and language != self.language:
            self._load_patterns(language)
        
        lang = language or self.language or 'unknown'
        indent_level = self._get_indent_level(line)
        stripped = line.strip()
        
        # Try to match against known patterns
        for pattern in self.patterns:
            match = re.match(pattern.regex, stripped, re.IGNORECASE if lang == 'sql' else 0)
            if match:
                # Extract matched groups
                extracted = self._extract_groups(match, pattern.extract_groups)
                
                # Process extracted data
                extracted = self._process_extracted(extracted, pattern.name)
                
                # Generate explanations
                what_it_does = self._format_template(pattern.explanation_template, extracted)
                what_happens_next = self._format_template(pattern.next_template, extracted)
                
                # Get concept info for analogy
                concept_info = get_concept_info(pattern.concept)
                
                return LineExplanation(
                    line_number=line_number,
                    original_line=line,
                    language=lang,
                    pattern_name=pattern.name,
                    concept=pattern.concept,
                    what_it_does=what_it_does,
                    what_happens_next=what_happens_next,
                    analogy=concept_info.get('analogy'),
                    indent_level=indent_level
                )
        
        # No pattern matched - provide generic explanation based on tokens
        return self._fallback_explanation(line, line_number, lang, indent_level)
    
    def _extract_groups(self, match: re.Match, group_names: List[str]) -> Dict[str, str]:
        """Extract named groups from regex match."""
        extracted = {}
        for i, name in enumerate(group_names, 1):
            try:
                value = match.group(i)
                extracted[name] = value if value else ''
            except IndexError:
                extracted[name] = ''
        return extracted
    
    def _process_extracted(self, extracted: Dict[str, Any], pattern_name: str) -> Dict[str, Any]:
        """Process extracted data to add computed values."""
        # Handle range counts
        if 'count' in extracted and extracted['count']:
            try:
                count = int(extracted['count'])
                extracted['count_minus_1'] = count - 1
                # Generate sequence preview
                if count <= 5:
                    extracted['sequence'] = ', '.join(str(i) for i in range(count))
                else:
                    extracted['sequence'] = '0, 1, 2, 3, 4, ...'
            except ValueError:
                pass
        
        # Handle start/end ranges
        if 'start' in extracted and 'end' in extracted:
            try:
                start = int(extracted.get('start', 0))
                end = int(extracted.get('end', 0))
                extracted['end_minus_1'] = end - 1
                if end - start <= 5:
                    extracted['sequence'] = ', '.join(str(i) for i in range(start, end))
                else:
                    extracted['sequence'] = f"{start}, {start+1}, {start+2}, ..., {end-1}"
            except ValueError:
                pass
        
        # Handle empty params
        if 'params' in extracted and not extracted['params']:
            extracted['params'] = 'none'
        
        # Handle error types
        if 'error_type' in extracted and not extracted['error_type']:
            extracted['error_type'] = 'any'
        
        return extracted
    
    def _format_template(self, template: str, data: Dict[str, Any]) -> str:
        """Format a template string with extracted data."""
        result = template
        
        # Replace all {key} placeholders
        for key, value in data.items():
            result = result.replace('{' + key + '}', str(value) if value else '')
        
        # Clean up any remaining empty placeholders
        result = re.sub(r'\{[\w_]+\}', '', result)
        result = re.sub(r'\s+', ' ', result).strip()
        
        return result
    
    def _fallback_explanation(self, line: str, line_number: int, 
                             language: str, indent_level: int) -> LineExplanation:
        """Generate a fallback explanation when no pattern matches."""
        stripped = line.strip()
        
        # Try to give a meaningful explanation based on tokens
        tokenizer = UniversalTokenizer(language)
        tokens = tokenizer.tokenize_line(stripped, line_number)
        
        # Analyze tokens to generate explanation
        what_it_does = self._analyze_tokens(tokens, stripped, language)
        what_happens_next = "Execution continues to the next line"
        
        return LineExplanation(
            line_number=line_number,
            original_line=line,
            language=language,
            pattern_name=None,
            concept=None,
            what_it_does=what_it_does,
            what_happens_next=what_happens_next,
            analogy=None,
            indent_level=indent_level
        )
    
    def _analyze_tokens(self, tokens: List[Token], line: str, language: str) -> str:
        """Analyze tokens to generate a basic explanation."""
        if not tokens:
            return "Empty or unrecognized code"
        
        # Look for common patterns in tokens
        token_types = [t.type for t in tokens]
        token_values = [t.value.lower() for t in tokens]
        
        # Check for assignment
        if 'OPERATOR' in token_types:
            operators = [t for t in tokens if t.type == 'OPERATOR']
            for op in operators:
                if op.value == '=' and '==' not in [t.value for t in operators]:
                    return f"This assigns a value to a variable"
        
        # Check for function call
        if 'IDENTIFIER' in token_types and '(' in line:
            for t in tokens:
                if t.type == 'IDENTIFIER' and not t.value.lower() in ['if', 'for', 'while']:
                    return f"This calls the function or method '{t.value}'"
        
        # Check for keywords
        keywords = [t for t in tokens if t.type == 'KEYWORD']
        if keywords:
            kw = keywords[0].value
            keyword_explanations = {
                'return': 'Returns a value from the function',
                'break': 'Exits the current loop',
                'continue': 'Skips to the next loop iteration',
                'pass': 'Does nothing (placeholder)',
                'import': 'Imports a module or library',
                'from': 'Imports specific items from a module',
                'class': 'Defines a new class',
                'def': 'Defines a new function',
                'function': 'Defines a new function',
                'const': 'Declares a constant',
                'let': 'Declares a variable',
                'var': 'Declares a variable',
            }
            if kw.lower() in keyword_explanations:
                return keyword_explanations[kw.lower()]
            return f"This uses the '{kw}' keyword"
        
        # Generic fallback
        return f"Code statement in {language}"
    
    def _get_indent_level(self, line: str) -> int:
        """Calculate indentation level."""
        if not line:
            return 0
        spaces = len(line) - len(line.lstrip())
        # Assume 4 spaces or 1 tab = 1 level
        return spaces // 4 if spaces else 0


def explain(code: str, language: Optional[str] = None, 
           filename: Optional[str] = None) -> List[LineExplanation]:
    """
    Convenience function to explain code.
    
    Args:
        code: Source code to explain
        language: Optional language hint
        filename: Optional filename for language detection
    
    Returns:
        List of LineExplanation objects
    """
    explainer = UniversalExplainer()
    return explainer.explain_code(code, language, filename)


def format_explanation(exp: LineExplanation, show_analogy: bool = False,
                       use_colors: bool = True) -> str:
    """
    Format a LineExplanation for terminal display.
    
    Args:
        exp: The explanation to format
        show_analogy: Whether to show the analogy
        use_colors: Whether to use ANSI colors
    
    Returns:
        Formatted string
    """
    # ANSI colors
    if use_colors:
        CYAN = '\033[96m'
        GREEN = '\033[92m'
        YELLOW = '\033[93m'
        MAGENTA = '\033[95m'
        DIM = '\033[2m'
        BOLD = '\033[1m'
        RESET = '\033[0m'
    else:
        CYAN = GREEN = YELLOW = MAGENTA = DIM = BOLD = RESET = ''
    
    indent = "  " * exp.indent_level
    lines = []
    
    lines.append(f"{DIM}{'─' * 70}{RESET}")
    lines.append(f"{BOLD}Line {exp.line_number}:{RESET} {DIM}[{exp.language}]{RESET}")
    lines.append(f"{CYAN}{indent}{exp.original_line.strip()}{RESET}")
    lines.append("")
    lines.append(f"{GREEN}📖 What this does:{RESET}")
    lines.append(f"   {exp.what_it_does}")
    lines.append("")
    lines.append(f"{YELLOW}⏭️  What happens next:{RESET}")
    lines.append(f"   {exp.what_happens_next}")
    
    if show_analogy and exp.analogy:
        lines.append("")
        lines.append(f"{MAGENTA}💡 Think of it like:{RESET}")
        lines.append(f"   {exp.analogy}")
    
    return '\n'.join(lines)


def format_all_explanations(explanations: List[LineExplanation], 
                           show_analogy: bool = False,
                           use_colors: bool = True) -> str:
    """Format all explanations for display."""
    parts = []
    for exp in explanations:
        parts.append(format_explanation(exp, show_analogy, use_colors))
    return '\n\n'.join(parts)


# =============================================================================
# Quick test if run directly
# =============================================================================

if __name__ == "__main__":
    test_codes = {
        'Python': '''
for i in range(5):
    print(i)
x = 10
''',
        'JavaScript': '''
const greet = (name) => {
    console.log("Hello " + name);
};
for (let i = 0; i < 5; i++) {
    greet("World");
}
''',
        'Java': '''
public class Hello {
    public static void main(String[] args) {
        System.out.println("Hello!");
    }
}
''',
        'Go': '''
package main

func main() {
    x := 10
    fmt.Println(x)
}
''',
        'Rust': '''
fn main() {
    let mut x = 5;
    println!("Value: {}", x);
}
''',
        'SQL': '''
SELECT name, age FROM users WHERE age > 18 ORDER BY name;
''',
    }
    
    print("=" * 70)
    print("   UNIVERSAL CODE EXPLAINER - Multi-Language Test")
    print("=" * 70)
    
    for lang, code in test_codes.items():
        print(f"\n{'=' * 70}")
        print(f"   Testing: {lang}")
        print("=" * 70)
        
        explanations = explain(code)
        print(format_all_explanations(explanations, show_analogy=True))
