"""
Language Detector - Automatically detects programming language from code

Supports: Python, JavaScript, TypeScript, Java, C, C++, C#, Go, Rust, 
          Ruby, PHP, Swift, Kotlin, SQL, Bash/Shell, HTML, CSS
"""

import re
from typing import Optional, Tuple, List


class LanguageDetector:
    """Detects programming language from code content or file extension."""
    
    # File extension mappings
    EXTENSIONS = {
        # Python
        '.py': 'python',
        '.pyw': 'python',
        '.pyi': 'python',
        
        # JavaScript/TypeScript
        '.js': 'javascript',
        '.mjs': 'javascript',
        '.jsx': 'javascript',
        '.ts': 'typescript',
        '.tsx': 'typescript',
        
        # Java
        '.java': 'java',
        
        # C family
        '.c': 'c',
        '.h': 'c',
        '.cpp': 'cpp',
        '.cc': 'cpp',
        '.cxx': 'cpp',
        '.hpp': 'cpp',
        '.hxx': 'cpp',
        '.cs': 'csharp',
        
        # Go
        '.go': 'go',
        
        # Rust
        '.rs': 'rust',
        
        # Ruby
        '.rb': 'ruby',
        '.rake': 'ruby',
        
        # PHP
        '.php': 'php',
        
        # Swift
        '.swift': 'swift',
        
        # Kotlin
        '.kt': 'kotlin',
        '.kts': 'kotlin',
        
        # SQL
        '.sql': 'sql',
        
        # Shell
        '.sh': 'bash',
        '.bash': 'bash',
        '.zsh': 'bash',
        
        # Web
        '.html': 'html',
        '.htm': 'html',
        '.css': 'css',
        '.scss': 'css',
        '.sass': 'css',
    }
    
    # Language detection patterns (unique identifiers)
    PATTERNS = {
        'python': [
            (r'^\s*def\s+\w+\s*\([^)]*\)\s*:', 10),  # def function():
            (r'^\s*class\s+\w+.*:', 8),              # class Name:
            (r'^\s*import\s+\w+', 5),                # import module
            (r'^\s*from\s+\w+\s+import', 8),         # from x import y
            (r'^\s*if\s+.+:', 3),                    # if condition:
            (r'^\s*elif\s+.+:', 10),                 # elif (Python-specific)
            (r'^\s*print\s*\(', 5),                  # print()
            (r'^\s*#.*$', 2),                        # # comment
            (r'self\.', 5),                          # self.
            (r'__init__', 10),                       # __init__
            (r'^\s*@\w+', 5),                        # @decorator
        ],
        
        'javascript': [
            (r'^\s*function\s+\w+\s*\(', 8),         # function name()
            (r'^\s*const\s+\w+\s*=', 8),             # const x =
            (r'^\s*let\s+\w+\s*=', 8),               # let x =
            (r'^\s*var\s+\w+\s*=', 5),               # var x =
            (r'=>', 8),                              # arrow function
            (r'console\.log\s*\(', 10),              # console.log()
            (r'document\.\w+', 8),                   # document.
            (r'window\.\w+', 5),                     # window.
            (r'require\s*\(', 8),                    # require()
            (r'module\.exports', 10),                # module.exports
            (r'===|!==', 8),                         # strict equality
        ],
        
        'typescript': [
            (r':\s*(string|number|boolean|any|void)\s*[=;,)]', 15),  # type annotations
            (r'interface\s+\w+', 15),                # interface
            (r'type\s+\w+\s*=', 10),                 # type alias
            (r'<\w+>', 5),                           # generics
            (r'as\s+(string|number|any)', 10),       # type assertion
        ],
        
        'java': [
            (r'^\s*public\s+class\s+\w+', 15),       # public class
            (r'^\s*private\s+\w+', 10),              # private
            (r'^\s*protected\s+\w+', 10),            # protected
            (r'System\.out\.print', 15),             # System.out.print
            (r'public\s+static\s+void\s+main', 20),  # main method
            (r'new\s+\w+\s*\(', 5),                  # new Object()
            (r'@Override', 15),                      # annotation
            (r'throws\s+\w+', 10),                   # throws
            (r'implements\s+\w+', 10),               # implements
            (r'extends\s+\w+', 5),                   # extends
        ],
        
        'c': [
            (r'#include\s*<\w+\.h>', 15),            # #include <stdio.h>
            (r'^\s*int\s+main\s*\(', 10),            # int main()
            (r'printf\s*\(', 15),                    # printf()
            (r'scanf\s*\(', 10),                     # scanf()
            (r'malloc\s*\(', 10),                    # malloc()
            (r'sizeof\s*\(', 5),                     # sizeof()
            (r'\*\w+\s*=', 5),                       # pointer
            (r'NULL', 5),                            # NULL
        ],
        
        'cpp': [
            (r'#include\s*<iostream>', 20),          # #include <iostream>
            (r'std::', 15),                          # std::
            (r'cout\s*<<', 15),                      # cout <<
            (r'cin\s*>>', 15),                       # cin >>
            (r'^\s*class\s+\w+\s*\{', 10),           # class Name {
            (r'public:', 10),                        # public:
            (r'private:', 10),                       # private:
            (r'nullptr', 10),                        # nullptr (C++11)
            (r'virtual\s+', 10),                     # virtual
            (r'template\s*<', 15),                   # template
        ],
        
        'csharp': [
            (r'^\s*using\s+System', 15),             # using System
            (r'^\s*namespace\s+\w+', 15),            # namespace
            (r'Console\.Write', 15),                 # Console.Write
            (r'^\s*public\s+class\s+\w+', 10),       # public class
            (r'^\s*static\s+void\s+Main', 15),       # Main method
            (r'get\s*;\s*set\s*;', 15),              # properties
            (r'\basync\s+Task', 10),                 # async Task
            (r'var\s+\w+\s*=', 5),                   # var
        ],
        
        'go': [
            (r'^\s*package\s+\w+', 20),              # package main
            (r'^\s*func\s+\w+\s*\(', 15),            # func name()
            (r'fmt\.Print', 15),                     # fmt.Print
            (r':=', 15),                             # short declaration
            (r'^\s*import\s+\(', 10),                # import (
            (r'go\s+\w+\(', 10),                     # goroutine
            (r'chan\s+\w+', 10),                     # channel
            (r'defer\s+', 10),                       # defer
        ],
        
        'rust': [
            (r'^\s*fn\s+\w+\s*\(', 15),              # fn name()
            (r'^\s*let\s+mut\s+', 15),               # let mut
            (r'^\s*let\s+\w+', 10),                  # let x
            (r'println!\s*\(', 20),                  # println!()
            (r'->\s*\w+', 10),                       # return type
            (r'&mut\s+', 10),                        # mutable reference
            (r'Option<', 10),                        # Option
            (r'Result<', 10),                        # Result
            (r'impl\s+\w+', 15),                     # impl
            (r'pub\s+fn', 10),                       # pub fn
        ],
        
        'ruby': [
            (r'^\s*def\s+\w+', 10),                  # def method
            (r'^\s*end\s*$', 5),                     # end
            (r'puts\s+', 15),                        # puts
            (r'\.each\s+do', 15),                    # .each do
            (r'\|[\w,\s]+\|', 10),                   # block params |x|
            (r'^\s*class\s+\w+\s*$', 10),            # class Name
            (r'attr_accessor', 15),                  # attr_accessor
            (r'require\s+[\'"]', 10),                # require
            (r'@\w+', 5),                            # instance variable
        ],
        
        'php': [
            (r'<\?php', 20),                         # <?php
            (r'\$\w+', 10),                          # $variable
            (r'echo\s+', 10),                        # echo
            (r'function\s+\w+\s*\(', 5),             # function
            (r'->\w+', 5),                           # ->method
            (r'public\s+function', 10),              # public function
            (r'\$this->', 15),                       # $this->
        ],
        
        'swift': [
            (r'^\s*func\s+\w+\s*\(', 10),            # func name()
            (r'^\s*var\s+\w+\s*:', 10),              # var x:
            (r'^\s*let\s+\w+\s*:', 10),              # let x:
            (r'print\s*\(', 5),                      # print()
            (r'guard\s+let', 15),                    # guard let
            (r'if\s+let', 10),                       # if let
            (r'@IBOutlet', 20),                      # @IBOutlet
            (r'@IBAction', 20),                      # @IBAction
            (r'struct\s+\w+', 10),                   # struct
        ],
        
        'kotlin': [
            (r'^\s*fun\s+\w+\s*\(', 15),             # fun name()
            (r'^\s*val\s+\w+', 10),                  # val x
            (r'^\s*var\s+\w+', 5),                   # var x
            (r'println\s*\(', 15),                   # println()
            (r'when\s*\(', 10),                      # when()
            (r'data\s+class', 15),                   # data class
            (r'::\w+', 10),                          # ::reference
            (r'\?\.\w+', 10),                        # safe call ?.
        ],
        
        'sql': [
            (r'^\s*SELECT\s+', 15),                  # SELECT
            (r'^\s*INSERT\s+INTO', 15),              # INSERT INTO
            (r'^\s*UPDATE\s+\w+\s+SET', 15),         # UPDATE SET
            (r'^\s*DELETE\s+FROM', 15),              # DELETE FROM
            (r'^\s*CREATE\s+TABLE', 15),             # CREATE TABLE
            (r'^\s*DROP\s+TABLE', 10),               # DROP TABLE
            (r'\bWHERE\b', 10),                      # WHERE
            (r'\bJOIN\b', 10),                       # JOIN
            (r'\bGROUP\s+BY\b', 10),                 # GROUP BY
        ],
        
        'bash': [
            (r'^#!/bin/(ba)?sh', 20),                # shebang
            (r'^\s*echo\s+', 10),                    # echo
            (r'\$\{\w+\}', 10),                      # ${var}
            (r'\$\w+', 5),                           # $var
            (r'^\s*if\s+\[\s*', 15),                 # if [
            (r'^\s*fi\s*$', 15),                     # fi
            (r'^\s*done\s*$', 10),                   # done
            (r'^\s*for\s+\w+\s+in\s+', 10),          # for x in
        ],
        
        'html': [
            (r'<!DOCTYPE\s+html', 20),               # DOCTYPE
            (r'<html', 15),                          # <html
            (r'<head>', 10),                         # <head>
            (r'<body>', 10),                         # <body>
            (r'<div', 5),                            # <div
            (r'<script', 5),                         # <script
            (r'</\w+>', 5),                          # closing tag
        ],
        
        'css': [
            (r'\{[^}]*:[^}]*\}', 10),                # property: value
            (r'^\s*\.\w+\s*\{', 15),                 # .class {
            (r'^\s*#\w+\s*\{', 15),                  # #id {
            (r'@media\s+', 15),                      # @media
            (r'@import\s+', 10),                     # @import
            (r'^\s*\w+\s*\{', 5),                    # element {
        ],
    }
    
    @classmethod
    def detect_from_extension(cls, filename: str) -> Optional[str]:
        """Detect language from file extension."""
        for ext, lang in cls.EXTENSIONS.items():
            if filename.lower().endswith(ext):
                return lang
        return None
    
    @classmethod
    def detect_from_content(cls, code: str) -> Tuple[str, float]:
        """
        Detect language from code content.
        Returns: (language, confidence_score)
        """
        scores = {}
        
        for lang, patterns in cls.PATTERNS.items():
            score = 0
            for pattern, weight in patterns:
                matches = re.findall(pattern, code, re.MULTILINE | re.IGNORECASE)
                score += len(matches) * weight
            scores[lang] = score
        
        if not scores or max(scores.values()) == 0:
            return ('unknown', 0.0)
        
        # Get language with highest score
        best_lang = max(scores, key=lambda k: scores[k])
        best_score = scores[best_lang]
        
        # Calculate confidence (0-1)
        total_score = sum(scores.values())
        confidence = best_score / total_score if total_score > 0 else 0
        
        return (best_lang, confidence)
    
    @classmethod
    def detect(cls, code: str, filename: Optional[str] = None) -> Tuple[str, float]:
        """
        Detect language from code and optionally filename.
        Returns: (language, confidence)
        """
        # If filename provided, try extension first
        if filename:
            lang = cls.detect_from_extension(filename)
            if lang:
                return (lang, 1.0)
        
        # Fall back to content analysis
        return cls.detect_from_content(code)
    
    @classmethod
    def get_supported_languages(cls) -> List[str]:
        """Get list of all supported languages."""
        return sorted(set(cls.PATTERNS.keys()))


# Convenience function
def detect_language(code: str, filename: Optional[str] = None) -> Tuple[str, float]:
    """Detect the programming language of code."""
    return LanguageDetector.detect(code, filename)


if __name__ == "__main__":
    # Test detection
    test_codes = {
        "Python": '''
def hello(name):
    print(f"Hello, {name}!")
    
for i in range(5):
    hello("World")
''',
        "JavaScript": '''
const greet = (name) => {
    console.log(`Hello, ${name}!`);
};

let numbers = [1, 2, 3];
numbers.forEach(n => console.log(n));
''',
        "Java": '''
public class Hello {
    public static void main(String[] args) {
        System.out.println("Hello, World!");
    }
}
''',
        "C": '''
#include <stdio.h>

int main() {
    printf("Hello, World!\\n");
    return 0;
}
''',
        "Go": '''
package main

import "fmt"

func main() {
    fmt.Println("Hello, World!")
}
''',
        "Rust": '''
fn main() {
    println!("Hello, World!");
    let x = 5;
    let mut y = 10;
}
''',
    }
    
    print("Language Detection Test")
    print("=" * 50)
    
    for expected, code in test_codes.items():
        detected, confidence = detect_language(code)
        status = "✓" if detected == expected.lower() else "✗"
        print(f"{status} {expected}: detected as '{detected}' (confidence: {confidence:.1%})")
