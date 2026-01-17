"""
Universal Code Explainer

A tool that explains code from ANY programming language in simple English.

Supported Languages:
- Python
- JavaScript / TypeScript
- Java
- C / C++
- C#
- Go
- Rust
- Ruby
- PHP
- Swift
- Kotlin
- SQL
- Bash / Shell
- HTML / CSS

Usage:
    from code_explainer import explain
    
    code = '''
    for i in range(5):
        print(i)
    '''
    
    explanations = explain(code)
    for exp in explanations:
        print(exp.what_it_does)
"""

from .language_detector import detect_language, LanguageDetector
from .tokenizer import UniversalTokenizer, Token
from .knowledge_base import get_patterns_for_language, get_concept_info
from .explainer import (
    explain, 
    UniversalExplainer, 
    LineExplanation,
    format_explanation,
    format_all_explanations
)

__version__ = "1.0.0"
__author__ = "Code Explainer"
__all__ = [
    'explain',
    'UniversalExplainer',
    'LineExplanation',
    'detect_language',
    'LanguageDetector',
    'UniversalTokenizer',
    'Token',
    'format_explanation',
    'format_all_explanations',
]
