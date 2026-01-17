"""
Universal Tokenizer - Tokenizes code for any supported language

This tokenizer is language-agnostic and works by using configurable
rules for different language families (C-style, Python-style, etc.)
"""

import re
from typing import List, Optional, Dict, Any
from dataclasses import dataclass


@dataclass
class Token:
    """Represents a single token in the code."""
    type: str           # TOKEN type (KEYWORD, IDENTIFIER, etc.)
    value: str          # Actual text
    position: int       # Position in line
    line: int          # Line number
    
    def __repr__(self):
        return f"Token({self.type}, '{self.value}')"


class LanguageConfig:
    """Configuration for a specific language's syntax."""
    
    def __init__(self, 
                 keywords: set,
                 operators: list,
                 single_comment: Optional[str] = None,
                 multi_comment_start: Optional[str] = None,
                 multi_comment_end: Optional[str] = None,
                 string_delimiters: Optional[list] = None,
                 special_tokens: Optional[dict] = None):
        self.keywords = keywords
        self.operators = sorted(operators, key=len, reverse=True)  # Longest first
        self.single_comment = single_comment
        self.multi_comment_start = multi_comment_start
        self.multi_comment_end = multi_comment_end
        self.string_delimiters = string_delimiters or ['"', "'"]
        self.special_tokens = special_tokens or {}


# Pre-defined language configurations
LANGUAGE_CONFIGS = {
    'python': LanguageConfig(
        keywords={
            'False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await',
            'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except',
            'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is',
            'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try',
            'while', 'with', 'yield', 'print', 'input', 'range', 'len', 'str',
            'int', 'float', 'list', 'dict', 'set', 'tuple', 'open', 'self'
        },
        operators=['**=', '//=', '>>=', '<<=', '**', '//', '==', '!=', '>=', '<=',
                   '+=', '-=', '*=', '/=', '%=', '&=', '|=', '^=', '->', ':=',
                   '>>', '<<', '+', '-', '*', '/', '%', '=', '>', '<', '&', '|',
                   '^', '~', '@'],
        single_comment='#',
        multi_comment_start='"""',
        multi_comment_end='"""',
        string_delimiters=['"', "'", '"""', "'''"],
    ),
    
    'javascript': LanguageConfig(
        keywords={
            'break', 'case', 'catch', 'class', 'const', 'continue', 'debugger',
            'default', 'delete', 'do', 'else', 'export', 'extends', 'finally',
            'for', 'function', 'if', 'import', 'in', 'instanceof', 'let', 'new',
            'return', 'super', 'switch', 'this', 'throw', 'try', 'typeof', 'var',
            'void', 'while', 'with', 'yield', 'async', 'await', 'of', 'static',
            'true', 'false', 'null', 'undefined', 'console', 'log', 'require',
            'module', 'exports'
        },
        operators=['>>>=', '===', '!==', '>>>', '**=', '>>=', '<<=', '**', '==',
                   '!=', '>=', '<=', '+=', '-=', '*=', '/=', '%=', '&&', '||',
                   '??', '=>', '++', '--', '>>', '<<', '+', '-', '*', '/', '%',
                   '=', '>', '<', '&', '|', '^', '~', '!', '?', ':'],
        single_comment='//',
        multi_comment_start='/*',
        multi_comment_end='*/',
        string_delimiters=['"', "'", '`'],
    ),
    
    'typescript': LanguageConfig(
        keywords={
            'break', 'case', 'catch', 'class', 'const', 'continue', 'debugger',
            'default', 'delete', 'do', 'else', 'export', 'extends', 'finally',
            'for', 'function', 'if', 'import', 'in', 'instanceof', 'let', 'new',
            'return', 'super', 'switch', 'this', 'throw', 'try', 'typeof', 'var',
            'void', 'while', 'with', 'yield', 'async', 'await', 'of', 'static',
            'true', 'false', 'null', 'undefined', 'interface', 'type', 'enum',
            'implements', 'private', 'public', 'protected', 'readonly', 'abstract',
            'as', 'any', 'boolean', 'number', 'string', 'symbol', 'never', 'unknown'
        },
        operators=['>>>=', '===', '!==', '>>>', '**=', '>>=', '<<=', '**', '==',
                   '!=', '>=', '<=', '+=', '-=', '*=', '/=', '%=', '&&', '||',
                   '??', '=>', '++', '--', '>>', '<<', '+', '-', '*', '/', '%',
                   '=', '>', '<', '&', '|', '^', '~', '!', '?', ':'],
        single_comment='//',
        multi_comment_start='/*',
        multi_comment_end='*/',
        string_delimiters=['"', "'", '`'],
    ),
    
    'java': LanguageConfig(
        keywords={
            'abstract', 'assert', 'boolean', 'break', 'byte', 'case', 'catch',
            'char', 'class', 'const', 'continue', 'default', 'do', 'double',
            'else', 'enum', 'extends', 'final', 'finally', 'float', 'for',
            'goto', 'if', 'implements', 'import', 'instanceof', 'int', 'interface',
            'long', 'native', 'new', 'package', 'private', 'protected', 'public',
            'return', 'short', 'static', 'strictfp', 'super', 'switch', 'synchronized',
            'this', 'throw', 'throws', 'transient', 'try', 'void', 'volatile', 'while',
            'true', 'false', 'null', 'System', 'out', 'println', 'String'
        },
        operators=['>>>=', '>>>', '>>=', '<<=', '==', '!=', '>=', '<=', '+=',
                   '-=', '*=', '/=', '%=', '&=', '|=', '^=', '&&', '||', '++',
                   '--', '>>', '<<', '+', '-', '*', '/', '%', '=', '>', '<',
                   '&', '|', '^', '~', '!', '?', ':'],
        single_comment='//',
        multi_comment_start='/*',
        multi_comment_end='*/',
        string_delimiters=['"', "'"],
    ),
    
    'c': LanguageConfig(
        keywords={
            'auto', 'break', 'case', 'char', 'const', 'continue', 'default',
            'do', 'double', 'else', 'enum', 'extern', 'float', 'for', 'goto',
            'if', 'int', 'long', 'register', 'return', 'short', 'signed', 'sizeof',
            'static', 'struct', 'switch', 'typedef', 'union', 'unsigned', 'void',
            'volatile', 'while', 'printf', 'scanf', 'malloc', 'free', 'NULL',
            'include', 'define', 'ifdef', 'ifndef', 'endif', 'main'
        },
        operators=['>>=', '<<=', '==', '!=', '>=', '<=', '+=', '-=', '*=', '/=',
                   '%=', '&=', '|=', '^=', '&&', '||', '++', '--', '>>', '<<',
                   '->', '+', '-', '*', '/', '%', '=', '>', '<', '&', '|', '^',
                   '~', '!', '?', ':', '#'],
        single_comment='//',
        multi_comment_start='/*',
        multi_comment_end='*/',
        string_delimiters=['"', "'"],
    ),
    
    'cpp': LanguageConfig(
        keywords={
            'alignas', 'alignof', 'and', 'and_eq', 'asm', 'auto', 'bitand', 'bitor',
            'bool', 'break', 'case', 'catch', 'char', 'char16_t', 'char32_t', 'class',
            'compl', 'const', 'constexpr', 'const_cast', 'continue', 'decltype',
            'default', 'delete', 'do', 'double', 'dynamic_cast', 'else', 'enum',
            'explicit', 'export', 'extern', 'false', 'float', 'for', 'friend', 'goto',
            'if', 'inline', 'int', 'long', 'mutable', 'namespace', 'new', 'noexcept',
            'not', 'not_eq', 'nullptr', 'operator', 'or', 'or_eq', 'private',
            'protected', 'public', 'register', 'reinterpret_cast', 'return', 'short',
            'signed', 'sizeof', 'static', 'static_assert', 'static_cast', 'struct',
            'switch', 'template', 'this', 'thread_local', 'throw', 'true', 'try',
            'typedef', 'typeid', 'typename', 'union', 'unsigned', 'using', 'virtual',
            'void', 'volatile', 'wchar_t', 'while', 'xor', 'xor_eq', 'std', 'cout',
            'cin', 'endl', 'string', 'vector', 'include'
        },
        operators=['>>=', '<<=', '::', '==', '!=', '>=', '<=', '+=', '-=', '*=',
                   '/=', '%=', '&=', '|=', '^=', '&&', '||', '++', '--', '>>', '<<',
                   '->', '.*', '->*', '+', '-', '*', '/', '%', '=', '>', '<', '&',
                   '|', '^', '~', '!', '?', ':', '#'],
        single_comment='//',
        multi_comment_start='/*',
        multi_comment_end='*/',
        string_delimiters=['"', "'"],
    ),
    
    'csharp': LanguageConfig(
        keywords={
            'abstract', 'as', 'base', 'bool', 'break', 'byte', 'case', 'catch',
            'char', 'checked', 'class', 'const', 'continue', 'decimal', 'default',
            'delegate', 'do', 'double', 'else', 'enum', 'event', 'explicit', 'extern',
            'false', 'finally', 'fixed', 'float', 'for', 'foreach', 'goto', 'if',
            'implicit', 'in', 'int', 'interface', 'internal', 'is', 'lock', 'long',
            'namespace', 'new', 'null', 'object', 'operator', 'out', 'override',
            'params', 'private', 'protected', 'public', 'readonly', 'ref', 'return',
            'sbyte', 'sealed', 'short', 'sizeof', 'stackalloc', 'static', 'string',
            'struct', 'switch', 'this', 'throw', 'true', 'try', 'typeof', 'uint',
            'ulong', 'unchecked', 'unsafe', 'ushort', 'using', 'var', 'virtual',
            'void', 'volatile', 'while', 'async', 'await', 'Console', 'WriteLine'
        },
        operators=['??=', '=>', '??', '==', '!=', '>=', '<=', '+=', '-=', '*=',
                   '/=', '%=', '&=', '|=', '^=', '&&', '||', '++', '--', '>>', '<<',
                   '->', '+', '-', '*', '/', '%', '=', '>', '<', '&', '|', '^',
                   '~', '!', '?', ':', '.'],
        single_comment='//',
        multi_comment_start='/*',
        multi_comment_end='*/',
        string_delimiters=['"', "'", '@"'],
    ),
    
    'go': LanguageConfig(
        keywords={
            'break', 'case', 'chan', 'const', 'continue', 'default', 'defer',
            'else', 'fallthrough', 'for', 'func', 'go', 'goto', 'if', 'import',
            'interface', 'map', 'package', 'range', 'return', 'select', 'struct',
            'switch', 'type', 'var', 'true', 'false', 'nil', 'iota', 'int', 'int8',
            'int16', 'int32', 'int64', 'uint', 'uint8', 'uint16', 'uint32', 'uint64',
            'float32', 'float64', 'complex64', 'complex128', 'bool', 'byte', 'rune',
            'string', 'error', 'fmt', 'Println', 'Printf', 'main'
        },
        operators=[':=', '==', '!=', '>=', '<=', '+=', '-=', '*=', '/=', '%=',
                   '&=', '|=', '^=', '&&', '||', '++', '--', '>>', '<<', '<-',
                   '+', '-', '*', '/', '%', '=', '>', '<', '&', '|', '^', '!', ':'],
        single_comment='//',
        multi_comment_start='/*',
        multi_comment_end='*/',
        string_delimiters=['"', "'", '`'],
    ),
    
    'rust': LanguageConfig(
        keywords={
            'as', 'break', 'const', 'continue', 'crate', 'dyn', 'else', 'enum',
            'extern', 'false', 'fn', 'for', 'if', 'impl', 'in', 'let', 'loop',
            'match', 'mod', 'move', 'mut', 'pub', 'ref', 'return', 'self', 'Self',
            'static', 'struct', 'super', 'trait', 'true', 'type', 'unsafe', 'use',
            'where', 'while', 'async', 'await', 'try', 'macro_rules', 'println',
            'print', 'String', 'Vec', 'Option', 'Result', 'Some', 'None', 'Ok', 'Err',
            'i8', 'i16', 'i32', 'i64', 'i128', 'isize', 'u8', 'u16', 'u32', 'u64',
            'u128', 'usize', 'f32', 'f64', 'bool', 'char', 'str', 'main'
        },
        operators=['=>', '..=', '..', '==', '!=', '>=', '<=', '+=', '-=', '*=',
                   '/=', '%=', '&=', '|=', '^=', '&&', '||', '>>', '<<', '->', '::',
                   '+', '-', '*', '/', '%', '=', '>', '<', '&', '|', '^', '!', '?', '#'],
        single_comment='//',
        multi_comment_start='/*',
        multi_comment_end='*/',
        string_delimiters=['"', "'"],
    ),
    
    'ruby': LanguageConfig(
        keywords={
            'BEGIN', 'END', 'alias', 'and', 'begin', 'break', 'case', 'class',
            'def', 'defined?', 'do', 'else', 'elsif', 'end', 'ensure', 'false',
            'for', 'if', 'in', 'module', 'next', 'nil', 'not', 'or', 'redo',
            'rescue', 'retry', 'return', 'self', 'super', 'then', 'true', 'undef',
            'unless', 'until', 'when', 'while', 'yield', 'puts', 'print', 'gets',
            'attr_accessor', 'attr_reader', 'attr_writer', 'require', 'require_relative'
        },
        operators=['**=', '<=>', '===', '==', '!=', '>=', '<=', '+=', '-=', '*=',
                   '/=', '%=', '&&', '||', '..', '...', '<<', '>>', '+', '-', '*',
                   '/', '%', '=', '>', '<', '&', '|', '^', '~', '!', '?'],
        single_comment='#',
        multi_comment_start='=begin',
        multi_comment_end='=end',
        string_delimiters=['"', "'"],
    ),
    
    'php': LanguageConfig(
        keywords={
            'abstract', 'and', 'array', 'as', 'break', 'callable', 'case', 'catch',
            'class', 'clone', 'const', 'continue', 'declare', 'default', 'die', 'do',
            'echo', 'else', 'elseif', 'empty', 'enddeclare', 'endfor', 'endforeach',
            'endif', 'endswitch', 'endwhile', 'eval', 'exit', 'extends', 'final',
            'finally', 'fn', 'for', 'foreach', 'function', 'global', 'goto', 'if',
            'implements', 'include', 'include_once', 'instanceof', 'insteadof',
            'interface', 'isset', 'list', 'match', 'namespace', 'new', 'or', 'print',
            'private', 'protected', 'public', 'readonly', 'require', 'require_once',
            'return', 'static', 'switch', 'throw', 'trait', 'try', 'unset', 'use',
            'var', 'while', 'xor', 'yield', 'true', 'false', 'null', 'this'
        },
        operators=['=>', '===', '!==', '<=>', '??=', '??', '==', '!=', '>=', '<=',
                   '+=', '-=', '*=', '/=', '%=', '.=', '&&', '||', '++', '--',
                   '->', '::', '+', '-', '*', '/', '%', '=', '>', '<', '&', '|',
                   '^', '~', '!', '?', ':', '.', '$'],
        single_comment='//',
        multi_comment_start='/*',
        multi_comment_end='*/',
        string_delimiters=['"', "'"],
    ),
    
    'swift': LanguageConfig(
        keywords={
            'associatedtype', 'class', 'deinit', 'enum', 'extension', 'fileprivate',
            'func', 'import', 'init', 'inout', 'internal', 'let', 'open', 'operator',
            'private', 'protocol', 'public', 'rethrows', 'static', 'struct', 'subscript',
            'typealias', 'var', 'break', 'case', 'continue', 'default', 'defer', 'do',
            'else', 'fallthrough', 'for', 'guard', 'if', 'in', 'repeat', 'return',
            'switch', 'where', 'while', 'as', 'catch', 'false', 'is', 'nil', 'super',
            'self', 'Self', 'throw', 'throws', 'true', 'try', 'print', 'String', 'Int',
            'Double', 'Float', 'Bool', 'Array', 'Dictionary', 'Optional'
        },
        operators=['...', '..<', '===', '!==', '??', '==', '!=', '>=', '<=', '+=',
                   '-=', '*=', '/=', '%=', '&&', '||', '++', '--', '->', '+', '-',
                   '*', '/', '%', '=', '>', '<', '&', '|', '^', '~', '!', '?', ':'],
        single_comment='//',
        multi_comment_start='/*',
        multi_comment_end='*/',
        string_delimiters=['"'],
    ),
    
    'kotlin': LanguageConfig(
        keywords={
            'as', 'break', 'class', 'continue', 'do', 'else', 'false', 'for', 'fun',
            'if', 'in', 'interface', 'is', 'null', 'object', 'package', 'return',
            'super', 'this', 'throw', 'true', 'try', 'typealias', 'typeof', 'val',
            'var', 'when', 'while', 'by', 'catch', 'constructor', 'delegate', 'dynamic',
            'field', 'file', 'finally', 'get', 'import', 'init', 'param', 'property',
            'receiver', 'set', 'setparam', 'where', 'actual', 'abstract', 'annotation',
            'companion', 'const', 'crossinline', 'data', 'enum', 'expect', 'external',
            'final', 'infix', 'inline', 'inner', 'internal', 'lateinit', 'noinline',
            'open', 'operator', 'out', 'override', 'private', 'protected', 'public',
            'reified', 'sealed', 'suspend', 'tailrec', 'vararg', 'println', 'print'
        },
        operators=['===', '!==', '?:', '?.', '!!', '==', '!=', '>=', '<=', '+=',
                   '-=', '*=', '/=', '%=', '&&', '||', '++', '--', '->', '::', '+',
                   '-', '*', '/', '%', '=', '>', '<', '&', '|', '^', '!', '?', ':'],
        single_comment='//',
        multi_comment_start='/*',
        multi_comment_end='*/',
        string_delimiters=['"', "'"],
    ),
    
    'sql': LanguageConfig(
        keywords={
            'SELECT', 'FROM', 'WHERE', 'AND', 'OR', 'NOT', 'IN', 'LIKE', 'BETWEEN',
            'IS', 'NULL', 'AS', 'ORDER', 'BY', 'ASC', 'DESC', 'LIMIT', 'OFFSET',
            'GROUP', 'HAVING', 'JOIN', 'INNER', 'LEFT', 'RIGHT', 'OUTER', 'FULL',
            'CROSS', 'ON', 'UNION', 'ALL', 'DISTINCT', 'INSERT', 'INTO', 'VALUES',
            'UPDATE', 'SET', 'DELETE', 'CREATE', 'TABLE', 'DROP', 'ALTER', 'ADD',
            'COLUMN', 'INDEX', 'PRIMARY', 'KEY', 'FOREIGN', 'REFERENCES', 'CONSTRAINT',
            'DEFAULT', 'CHECK', 'UNIQUE', 'AUTO_INCREMENT', 'IF', 'EXISTS', 'DATABASE',
            'USE', 'SHOW', 'DESCRIBE', 'EXPLAIN', 'CASE', 'WHEN', 'THEN', 'ELSE',
            'END', 'COUNT', 'SUM', 'AVG', 'MIN', 'MAX', 'INT', 'VARCHAR', 'TEXT',
            'BOOLEAN', 'DATE', 'DATETIME', 'TIMESTAMP', 'TRUE', 'FALSE'
        },
        operators=['>=', '<=', '<>', '!=', '==', '||', '+', '-', '*', '/', '%',
                   '=', '>', '<', '(', ')', ',', ';'],
        single_comment='--',
        multi_comment_start='/*',
        multi_comment_end='*/',
        string_delimiters=['"', "'"],
    ),
    
    'bash': LanguageConfig(
        keywords={
            'if', 'then', 'else', 'elif', 'fi', 'case', 'esac', 'for', 'while',
            'until', 'do', 'done', 'in', 'function', 'select', 'time', 'coproc',
            'break', 'continue', 'return', 'exit', 'export', 'readonly', 'declare',
            'local', 'typeset', 'unset', 'shift', 'trap', 'source', 'alias', 'unalias',
            'echo', 'printf', 'read', 'cd', 'pwd', 'pushd', 'popd', 'dirs', 'let',
            'eval', 'set', 'test', 'true', 'false', 'exec', 'command', 'type', 'hash',
            'bind', 'builtin', 'caller', 'enable', 'help', 'logout', 'mapfile',
            'readarray', 'wait', 'disown', 'suspend', 'bg', 'fg', 'jobs', 'kill'
        },
        operators=['||', '&&', ';;', '>&', '<&', '>>', '<<', '|', '&', ';', '>',
                   '<', '=', '!', '-eq', '-ne', '-lt', '-le', '-gt', '-ge', '-z',
                   '-n', '-f', '-d', '-e', '-r', '-w', '-x'],
        single_comment='#',
        multi_comment_start=": '",
        multi_comment_end="'",
        string_delimiters=['"', "'", '`'],
    ),
    
    'html': LanguageConfig(
        keywords={
            'html', 'head', 'body', 'div', 'span', 'p', 'a', 'img', 'ul', 'ol', 'li',
            'table', 'tr', 'td', 'th', 'form', 'input', 'button', 'select', 'option',
            'textarea', 'label', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'header', 'footer',
            'nav', 'main', 'section', 'article', 'aside', 'script', 'style', 'link',
            'meta', 'title', 'br', 'hr', 'strong', 'em', 'code', 'pre', 'blockquote',
            'iframe', 'video', 'audio', 'canvas', 'svg', 'DOCTYPE', 'class', 'id',
            'href', 'src', 'alt', 'type', 'name', 'value', 'placeholder', 'required',
            'disabled', 'checked', 'selected', 'action', 'method', 'target', 'rel'
        },
        operators=['='],
        single_comment=None,
        multi_comment_start='<!--',
        multi_comment_end='-->',
        string_delimiters=['"', "'"],
    ),
    
    'css': LanguageConfig(
        keywords={
            'color', 'background', 'font', 'margin', 'padding', 'border', 'width',
            'height', 'display', 'position', 'top', 'left', 'right', 'bottom', 'flex',
            'grid', 'justify', 'align', 'text', 'transform', 'transition', 'animation',
            'opacity', 'visibility', 'overflow', 'z-index', 'box', 'content', 'cursor',
            'hover', 'active', 'focus', 'before', 'after', 'first', 'last', 'nth',
            'important', 'inherit', 'initial', 'auto', 'none', 'block', 'inline',
            'relative', 'absolute', 'fixed', 'sticky', 'center', 'space', 'between',
            'around', 'solid', 'dashed', 'dotted', 'px', 'em', 'rem', 'vh', 'vw',
            'rgb', 'rgba', 'hsl', 'hsla', 'url', 'var', 'calc', 'media', 'keyframes',
            'import', 'root'
        },
        operators=[':', ';', ',', '{', '}', '(', ')', '[', ']', '+', '>', '~', '*'],
        single_comment=None,
        multi_comment_start='/*',
        multi_comment_end='*/',
        string_delimiters=['"', "'"],
    ),
}

# Default config for unknown languages
DEFAULT_CONFIG = LanguageConfig(
    keywords=set(),
    operators=['==', '!=', '>=', '<=', '+=', '-=', '*=', '/=', '&&', '||',
               '++', '--', '+', '-', '*', '/', '%', '=', '>', '<', '!'],
    single_comment='//',
    multi_comment_start='/*',
    multi_comment_end='*/',
    string_delimiters=['"', "'"],
)

# Common delimiters for all languages
DELIMITERS = ['(', ')', '[', ']', '{', '}', ',', ';', '.']


class UniversalTokenizer:
    """Tokenizes code for any supported programming language."""
    
    def __init__(self, language: str = 'unknown'):
        self.language = language.lower()
        self.config = LANGUAGE_CONFIGS.get(self.language, DEFAULT_CONFIG)
    
    def tokenize(self, code: str) -> List[Token]:
        """Tokenize the given code."""
        tokens = []
        lines = code.split('\n')
        
        for line_num, line in enumerate(lines, 1):
            line_tokens = self._tokenize_line(line, line_num)
            tokens.extend(line_tokens)
        
        return tokens
    
    def tokenize_line(self, line: str, line_num: int = 1) -> List[Token]:
        """Tokenize a single line of code."""
        return self._tokenize_line(line, line_num)
    
    def _tokenize_line(self, line: str, line_num: int) -> List[Token]:
        """Internal method to tokenize a line."""
        tokens = []
        pos = 0
        
        while pos < len(line):
            # Skip whitespace
            if line[pos].isspace():
                pos += 1
                continue
            
            # Check for comment
            token, new_pos = self._try_comment(line, pos, line_num)
            if token:
                tokens.append(token)
                pos = new_pos
                continue
            
            # Check for string
            token, new_pos = self._try_string(line, pos, line_num)
            if token:
                tokens.append(token)
                pos = new_pos
                continue
            
            # Check for number
            token, new_pos = self._try_number(line, pos, line_num)
            if token:
                tokens.append(token)
                pos = new_pos
                continue
            
            # Check for operator
            token, new_pos = self._try_operator(line, pos, line_num)
            if token:
                tokens.append(token)
                pos = new_pos
                continue
            
            # Check for delimiter
            if line[pos] in DELIMITERS:
                tokens.append(Token('DELIMITER', line[pos], pos, line_num))
                pos += 1
                continue
            
            # Check for identifier/keyword
            token, new_pos = self._try_identifier(line, pos, line_num)
            if token:
                tokens.append(token)
                pos = new_pos
                continue
            
            # Unknown character
            tokens.append(Token('UNKNOWN', line[pos], pos, line_num))
            pos += 1
        
        return tokens
    
    def _try_comment(self, line: str, pos: int, line_num: int) -> tuple:
        """Try to match a comment."""
        # Single-line comment
        if self.config.single_comment:
            if line[pos:].startswith(self.config.single_comment):
                return Token('COMMENT', line[pos:], pos, line_num), len(line)
        
        # Multi-line comment start (on single line)
        if self.config.multi_comment_start and self.config.multi_comment_end:
            if line[pos:].startswith(self.config.multi_comment_start):
                end_marker = self.config.multi_comment_end
                end_pos = line.find(end_marker, pos + len(self.config.multi_comment_start))
                if end_pos != -1:
                    end_pos += len(end_marker)
                    return Token('COMMENT', line[pos:end_pos], pos, line_num), end_pos
                else:
                    return Token('COMMENT', line[pos:], pos, line_num), len(line)
        
        return None, pos
    
    def _try_string(self, line: str, pos: int, line_num: int) -> tuple:
        """Try to match a string literal."""
        for delim in sorted(self.config.string_delimiters, key=len, reverse=True):
            if line[pos:].startswith(delim):
                # Find the closing delimiter
                start = pos + len(delim)
                end = start
                
                while end < len(line):
                    if line[end] == '\\' and end + 1 < len(line):
                        end += 2  # Skip escaped character
                        continue
                    if line[end:].startswith(delim):
                        end += len(delim)
                        return Token('STRING', line[pos:end], pos, line_num), end
                    end += 1
                
                # Unclosed string - take the rest of the line
                return Token('STRING', line[pos:], pos, line_num), len(line)
        
        return None, pos
    
    def _try_number(self, line: str, pos: int, line_num: int) -> tuple:
        """Try to match a number."""
        if not line[pos].isdigit():
            return None, pos
        
        end = pos
        has_dot = False
        
        while end < len(line):
            char = line[end]
            if char.isdigit():
                end += 1
            elif char == '.' and not has_dot and end + 1 < len(line) and line[end + 1].isdigit():
                has_dot = True
                end += 1
            elif char in 'eE' and end + 1 < len(line):
                end += 1
                if end < len(line) and line[end] in '+-':
                    end += 1
            elif char in 'xXbBoO' and end == pos + 1 and line[pos] == '0':
                end += 1  # Hex, binary, octal
            elif char in 'abcdefABCDEF' and 'x' in line[pos:end].lower():
                end += 1  # Hex digits
            else:
                break
        
        return Token('NUMBER', line[pos:end], pos, line_num), end
    
    def _try_operator(self, line: str, pos: int, line_num: int) -> tuple:
        """Try to match an operator."""
        for op in self.config.operators:
            if line[pos:].startswith(op):
                return Token('OPERATOR', op, pos, line_num), pos + len(op)
        return None, pos
    
    def _try_identifier(self, line: str, pos: int, line_num: int) -> tuple:
        """Try to match an identifier or keyword."""
        if not (line[pos].isalpha() or line[pos] == '_' or 
                (self.language == 'php' and line[pos] == '$')):
            return None, pos
        
        end = pos
        # Handle PHP variables starting with $
        if self.language == 'php' and line[pos] == '$':
            end += 1
        
        while end < len(line) and (line[end].isalnum() or line[end] == '_'):
            end += 1
        
        value = line[pos:end]
        
        # Check if it's a keyword (case-sensitive for most, insensitive for SQL)
        if self.language == 'sql':
            is_keyword = value.upper() in self.config.keywords
        else:
            is_keyword = value in self.config.keywords
        
        token_type = 'KEYWORD' if is_keyword else 'IDENTIFIER'
        return Token(token_type, value, pos, line_num), end


def tokenize(code: str, language: str = 'unknown') -> List[Token]:
    """Convenience function to tokenize code."""
    tokenizer = UniversalTokenizer(language)
    return tokenizer.tokenize(code)


if __name__ == "__main__":
    # Test with different languages
    test_codes = {
        'python': 'for i in range(10):\n    print(i)',
        'javascript': 'const x = () => console.log("hello");',
        'java': 'public static void main(String[] args) {}',
        'go': 'func main() { fmt.Println("Hello") }',
        'rust': 'fn main() { println!("Hello"); }',
    }
    
    print("Universal Tokenizer Test")
    print("=" * 60)
    
    for lang, code in test_codes.items():
        print(f"\n{lang.upper()}: {code}")
        tokens = tokenize(code, lang)
        for t in tokens:
            print(f"  {t}")
