"""
Universal Knowledge Base - Patterns and explanations for all supported languages

This module contains:
1. Universal programming concepts that apply across languages
2. Language-specific pattern definitions
3. Explanation templates with "what it does" and "what happens next"
"""

import re
from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass


@dataclass
class PatternDef:
    """Definition of a code pattern to match."""
    name: str                    # Pattern identifier
    regex: str                   # Regex pattern
    concept: str                 # Programming concept (loop, conditional, etc.)
    explanation_template: str    # Template for "what this does"
    next_template: str          # Template for "what happens next"
    extract_groups: List[str]   # Named groups to extract from regex


# =============================================================================
# UNIVERSAL CONCEPTS - Apply to all or most languages
# =============================================================================

UNIVERSAL_CONCEPTS = {
    # Variable & Assignment
    'assignment': {
        'what': "This stores a value in a variable (a named container for data).",
        'analogy': "Think of it like putting a label on a box - you can find it later by name.",
    },
    
    # Loops
    'for_loop': {
        'what': "This is a FOR loop - it repeats code a specific number of times.",
        'analogy': "Like saying 'do this 10 times' - it counts automatically.",
    },
    'while_loop': {
        'what': "This is a WHILE loop - it keeps repeating as long as a condition is true.",
        'analogy': "Like saying 'keep doing this until I say stop'.",
    },
    'loop_break': {
        'what': "This immediately exits the current loop.",
        'analogy': "Like an emergency exit - you leave right now, don't finish the loop.",
    },
    'loop_continue': {
        'what': "This skips the rest of the current iteration and goes to the next one.",
        'analogy': "Like saying 'skip this one, move to the next'.",
    },
    
    # Conditionals
    'if_statement': {
        'what': "This checks if a condition is true, and only runs the code if it is.",
        'analogy': "Like a fork in the road - go this way IF the condition is true.",
    },
    'else_statement': {
        'what': "This runs if all previous conditions were false.",
        'analogy': "The 'otherwise' path - what to do if nothing else matched.",
    },
    'else_if': {
        'what': "This checks another condition if the previous one was false.",
        'analogy': "Another fork in the road - try this path instead.",
    },
    
    # Functions
    'function_def': {
        'what': "This creates a function - a reusable block of code you can call by name.",
        'analogy': "Like writing a recipe - define it once, cook it whenever you want.",
    },
    'function_call': {
        'what': "This runs (calls/invokes) a function that was defined earlier.",
        'analogy': "Like saying 'now execute that recipe I wrote earlier'.",
    },
    'return_statement': {
        'what': "This sends a value back from a function and exits immediately.",
        'analogy': "Like returning an answer - 'the result is X, I'm done'.",
    },
    
    # Output/Input
    'print_output': {
        'what': "This displays text or values on the screen.",
        'analogy': "Like posting a message on a bulletin board for you to read.",
    },
    'user_input': {
        'what': "This waits for the user to type something and captures it.",
        'analogy': "Like asking a question and waiting for an answer.",
    },
    
    # Data Structures
    'array_list': {
        'what': "This creates a list/array - a collection of items in order.",
        'analogy': "Like a shopping list - items stored in sequence, accessible by position.",
    },
    'dictionary_map': {
        'what': "This creates a dictionary/map - pairs of keys and values.",
        'analogy': "Like a real dictionary - look up a word (key) to find its definition (value).",
    },
    
    # Classes/Objects
    'class_def': {
        'what': "This creates a class - a blueprint for creating objects.",
        'analogy': "Like a cookie cutter - define the shape once, make many cookies.",
    },
    'object_creation': {
        'what': "This creates a new object from a class.",
        'analogy': "Like using the cookie cutter to make an actual cookie.",
    },
    
    # Error Handling
    'try_block': {
        'what': "This attempts to run code that might fail.",
        'analogy': "Like saying 'try this, but have a backup plan if it fails'.",
    },
    'catch_except': {
        'what': "This catches and handles errors that occurred in the try block.",
        'analogy': "The backup plan - what to do if something went wrong.",
    },
    
    # Comments
    'comment': {
        'what': "This is a comment - a note for humans that the computer ignores.",
        'analogy': "Like a sticky note on your code - just for documentation.",
    },
    
    # Imports/Includes
    'import_statement': {
        'what': "This brings in code from another file or library.",
        'analogy': "Like borrowing a tool from a neighbor - use their code in your program.",
    },
}


# =============================================================================
# LANGUAGE-SPECIFIC PATTERNS
# =============================================================================

LANGUAGE_PATTERNS: Dict[str, List[PatternDef]] = {
    'python': [
        PatternDef(
            name='for_range',
            regex=r'^(\s*)for\s+(\w+)\s+in\s+range\s*\(\s*(\d+)\s*\)\s*:',
            concept='for_loop',
            explanation_template="Loop {count} times with '{var}' going from 0 to {count_minus_1}",
            next_template="Runs the indented code below {count} times",
            extract_groups=['indent', 'var', 'count']
        ),
        PatternDef(
            name='for_range_start_end',
            regex=r'^(\s*)for\s+(\w+)\s+in\s+range\s*\(\s*(\d+)\s*,\s*(\d+)\s*\)\s*:',
            concept='for_loop',
            explanation_template="Loop from {start} to {end_minus_1} with '{var}'",
            next_template="Runs the indented code for each value",
            extract_groups=['indent', 'var', 'start', 'end']
        ),
        PatternDef(
            name='for_in_collection',
            regex=r'^(\s*)for\s+(\w+)\s+in\s+(\w+)\s*:',
            concept='for_loop',
            explanation_template="Loop through each item in '{collection}', calling each one '{var}'",
            next_template="Runs the indented code for each item in {collection}",
            extract_groups=['indent', 'var', 'collection']
        ),
        PatternDef(
            name='while_loop',
            regex=r'^(\s*)while\s+(.+)\s*:',
            concept='while_loop',
            explanation_template="Keep looping while '{condition}' is true",
            next_template="Checks condition, if true runs indented code, then checks again",
            extract_groups=['indent', 'condition']
        ),
        PatternDef(
            name='if_statement',
            regex=r'^(\s*)if\s+(.+)\s*:',
            concept='if_statement',
            explanation_template="Check if '{condition}' is true",
            next_template="If true, runs the indented code below; if false, skips it",
            extract_groups=['indent', 'condition']
        ),
        PatternDef(
            name='elif_statement',
            regex=r'^(\s*)elif\s+(.+)\s*:',
            concept='else_if',
            explanation_template="Previous condition was false. Now check if '{condition}' is true",
            next_template="If true, runs this indented code; if false, tries next elif/else",
            extract_groups=['indent', 'condition']
        ),
        PatternDef(
            name='else_statement',
            regex=r'^(\s*)else\s*:',
            concept='else_statement',
            explanation_template="All previous conditions were false",
            next_template="Runs the indented code below (the fallback option)",
            extract_groups=['indent']
        ),
        PatternDef(
            name='function_def',
            regex=r'^(\s*)def\s+(\w+)\s*\(\s*(.*?)\s*\)\s*:',
            concept='function_def',
            explanation_template="Create a function called '{name}'" + " with parameters: {params}" if "{params}" else "",
            next_template="The function body follows (indented). Call it with: {name}({params})",
            extract_groups=['indent', 'name', 'params']
        ),
        PatternDef(
            name='return_statement',
            regex=r'^(\s*)return\s+(.+)',
            concept='return_statement',
            explanation_template="Return the value '{value}' back to where this function was called",
            next_template="Function exits immediately, caller receives: {value}",
            extract_groups=['indent', 'value']
        ),
        PatternDef(
            name='return_empty',
            regex=r'^(\s*)return\s*$',
            concept='return_statement',
            explanation_template="Exit the function without returning any value",
            next_template="Function exits, caller receives None",
            extract_groups=['indent']
        ),
        PatternDef(
            name='print_call',
            regex=r'^(\s*)print\s*\((.*)\)',
            concept='print_output',
            explanation_template="Display {content} on the screen",
            next_template="Output appears in console, then continues to next line",
            extract_groups=['indent', 'content']
        ),
        PatternDef(
            name='input_call',
            regex=r'^(\s*)(\w+)\s*=\s*input\s*\(\s*["\'](.+)["\']\s*\)',
            concept='user_input',
            explanation_template="Show '{prompt}' and wait for user input, store it in '{var}'",
            next_template="Program pauses until user types and presses Enter",
            extract_groups=['indent', 'var', 'prompt']
        ),
        PatternDef(
            name='assignment_number',
            regex=r'^(\s*)(\w+)\s*=\s*(\d+(?:\.\d+)?)\s*$',
            concept='assignment',
            explanation_template="Store the number {value} in a variable called '{name}'",
            next_template="'{name}' now equals {value}, can be used later",
            extract_groups=['indent', 'name', 'value']
        ),
        PatternDef(
            name='assignment_string',
            regex=r'^(\s*)(\w+)\s*=\s*["\'](.+)["\']\s*$',
            concept='assignment',
            explanation_template="Store the text \"{value}\" in a variable called '{name}'",
            next_template="'{name}' now contains that text",
            extract_groups=['indent', 'name', 'value']
        ),
        PatternDef(
            name='assignment_expression',
            regex=r'^(\s*)(\w+)\s*=\s*(.+)\s*$',
            concept='assignment',
            explanation_template="Calculate {value} and store the result in '{name}'",
            next_template="'{name}' now holds the computed value",
            extract_groups=['indent', 'name', 'value']
        ),
        PatternDef(
            name='class_def',
            regex=r'^(\s*)class\s+(\w+)(?:\s*\(\s*(\w+)\s*\))?\s*:',
            concept='class_def',
            explanation_template="Define a class called '{name}'" + (" that inherits from '{parent}'" if "{parent}" else ""),
            next_template="Class body follows (indented). Create objects with: {name}()",
            extract_groups=['indent', 'name', 'parent']
        ),
        PatternDef(
            name='import_module',
            regex=r'^import\s+(\w+)(?:\s+as\s+(\w+))?',
            concept='import_statement',
            explanation_template="Import the '{module}' library" + (" and call it '{alias}'" if "{alias}" else ""),
            next_template="Can now use {module}'s features with: {module}.something()",
            extract_groups=['module', 'alias']
        ),
        PatternDef(
            name='from_import',
            regex=r'^from\s+(\w+)\s+import\s+(.+)',
            concept='import_statement',
            explanation_template="Import {items} from the '{module}' library",
            next_template="Can use {items} directly without the {module}. prefix",
            extract_groups=['module', 'items']
        ),
        PatternDef(
            name='try_block',
            regex=r'^(\s*)try\s*:',
            concept='try_block',
            explanation_template="Attempt to run the code below (it might fail)",
            next_template="Runs the indented code; if error occurs, jumps to 'except'",
            extract_groups=['indent']
        ),
        PatternDef(
            name='except_block',
            regex=r'^(\s*)except(?:\s+(\w+))?\s*:',
            concept='catch_except',
            explanation_template="Catch {error_type} errors from the try block",
            next_template="If that error occurred, runs this code instead of crashing",
            extract_groups=['indent', 'error_type']
        ),
        PatternDef(
            name='comment',
            regex=r'^(\s*)#\s*(.*)',
            concept='comment',
            explanation_template="Comment: {content}",
            next_template="Python ignores this line completely",
            extract_groups=['indent', 'content']
        ),
        PatternDef(
            name='break_statement',
            regex=r'^(\s*)break\s*$',
            concept='loop_break',
            explanation_template="Immediately exit the current loop",
            next_template="Jump to the code after the loop, skipping remaining iterations",
            extract_groups=['indent']
        ),
        PatternDef(
            name='continue_statement',
            regex=r'^(\s*)continue\s*$',
            concept='loop_continue',
            explanation_template="Skip the rest of this iteration",
            next_template="Jump back to the top of the loop for the next iteration",
            extract_groups=['indent']
        ),
    ],
    
    'javascript': [
        PatternDef(
            name='for_loop_classic',
            regex=r'^(\s*)for\s*\(\s*(?:let|var|const)?\s*(\w+)\s*=\s*(\d+)\s*;\s*\w+\s*(<|<=|>|>=)\s*(\d+)\s*;\s*\w+(\+\+|--)',
            concept='for_loop',
            explanation_template="Loop with '{var}' starting at {start}, until {var} {operator} {end}",
            next_template="Runs the code block, then {var} changes by 1, repeats until condition is false",
            extract_groups=['indent', 'var', 'start', 'operator', 'end', 'increment']
        ),
        PatternDef(
            name='for_of',
            regex=r'^(\s*)for\s*\(\s*(?:let|var|const)\s+(\w+)\s+of\s+(\w+)\s*\)',
            concept='for_loop',
            explanation_template="Loop through each item in '{collection}', calling each one '{var}'",
            next_template="Runs the code block for each item in {collection}",
            extract_groups=['indent', 'var', 'collection']
        ),
        PatternDef(
            name='while_loop',
            regex=r'^(\s*)while\s*\(\s*(.+)\s*\)',
            concept='while_loop',
            explanation_template="Keep looping while '{condition}' is true",
            next_template="Checks condition, runs code block if true, repeats",
            extract_groups=['indent', 'condition']
        ),
        PatternDef(
            name='if_statement',
            regex=r'^(\s*)if\s*\(\s*(.+)\s*\)',
            concept='if_statement',
            explanation_template="Check if '{condition}' is true",
            next_template="If true, runs the code block; if false, skips to else (if any)",
            extract_groups=['indent', 'condition']
        ),
        PatternDef(
            name='else_if',
            regex=r'^(\s*)\}\s*else\s+if\s*\(\s*(.+)\s*\)',
            concept='else_if',
            explanation_template="Previous condition was false. Now check if '{condition}'",
            next_template="If true, runs this block; if false, tries next else if/else",
            extract_groups=['indent', 'condition']
        ),
        PatternDef(
            name='else_statement',
            regex=r'^(\s*)\}\s*else\s*\{',
            concept='else_statement',
            explanation_template="All previous conditions were false",
            next_template="Runs this code block (the fallback option)",
            extract_groups=['indent']
        ),
        PatternDef(
            name='function_declaration',
            regex=r'^(\s*)function\s+(\w+)\s*\(\s*(.*?)\s*\)',
            concept='function_def',
            explanation_template="Create a function called '{name}' with parameters: {params}",
            next_template="Function body follows in braces. Call with: {name}({params})",
            extract_groups=['indent', 'name', 'params']
        ),
        PatternDef(
            name='arrow_function',
            regex=r'^(\s*)(?:const|let|var)\s+(\w+)\s*=\s*\(?([^)]*)\)?\s*=>',
            concept='function_def',
            explanation_template="Create an arrow function called '{name}' with parameters: {params}",
            next_template="Function body follows. Call with: {name}({params})",
            extract_groups=['indent', 'name', 'params']
        ),
        PatternDef(
            name='const_declaration',
            regex=r'^(\s*)const\s+(\w+)\s*=\s*(.+)',
            concept='assignment',
            explanation_template="Create a constant '{name}' with value {value} (cannot be changed later)",
            next_template="'{name}' is now set; attempting to reassign will cause an error",
            extract_groups=['indent', 'name', 'value']
        ),
        PatternDef(
            name='let_declaration',
            regex=r'^(\s*)let\s+(\w+)\s*=\s*(.+)',
            concept='assignment',
            explanation_template="Create a variable '{name}' with value {value}",
            next_template="'{name}' can be used and changed in this block",
            extract_groups=['indent', 'name', 'value']
        ),
        PatternDef(
            name='var_declaration',
            regex=r'^(\s*)var\s+(\w+)\s*=\s*(.+)',
            concept='assignment',
            explanation_template="Create a variable '{name}' with value {value} (function-scoped)",
            next_template="'{name}' can be used anywhere in this function",
            extract_groups=['indent', 'name', 'value']
        ),
        PatternDef(
            name='console_log',
            regex=r'^(\s*)console\.log\s*\((.*)\)',
            concept='print_output',
            explanation_template="Print {content} to the console",
            next_template="Output appears in developer console/terminal",
            extract_groups=['indent', 'content']
        ),
        PatternDef(
            name='return_statement',
            regex=r'^(\s*)return\s+(.+)',
            concept='return_statement',
            explanation_template="Return {value} from this function",
            next_template="Function exits, caller receives: {value}",
            extract_groups=['indent', 'value']
        ),
        PatternDef(
            name='class_def',
            regex=r'^(\s*)class\s+(\w+)(?:\s+extends\s+(\w+))?\s*\{',
            concept='class_def',
            explanation_template="Define a class called '{name}'" + (" extending '{parent}'" if "{parent}" else ""),
            next_template="Class body follows. Create objects with: new {name}()",
            extract_groups=['indent', 'name', 'parent']
        ),
        PatternDef(
            name='import_statement',
            regex=r'^import\s+(?:\{([^}]+)\}|(\w+))\s+from\s+["\'](.+)["\']',
            concept='import_statement',
            explanation_template="Import {items} from module '{module}'",
            next_template="Can now use the imported functions/values",
            extract_groups=['items', 'default', 'module']
        ),
        PatternDef(
            name='try_block',
            regex=r'^(\s*)try\s*\{',
            concept='try_block',
            explanation_template="Attempt to run the following code",
            next_template="If an error occurs, execution jumps to 'catch'",
            extract_groups=['indent']
        ),
        PatternDef(
            name='catch_block',
            regex=r'^(\s*)\}\s*catch\s*\((\w+)\)\s*\{',
            concept='catch_except',
            explanation_template="Catch any error and store it in '{error}'",
            next_template="This code runs if an error occurred in try block",
            extract_groups=['indent', 'error']
        ),
        PatternDef(
            name='comment_single',
            regex=r'^(\s*)//\s*(.*)',
            concept='comment',
            explanation_template="Comment: {content}",
            next_template="JavaScript ignores this line",
            extract_groups=['indent', 'content']
        ),
    ],
    
    'java': [
        PatternDef(
            name='class_def',
            regex=r'^(\s*)(?:public|private|protected)?\s*class\s+(\w+)(?:\s+extends\s+(\w+))?(?:\s+implements\s+(.+))?\s*\{',
            concept='class_def',
            explanation_template="Define a class called '{name}'",
            next_template="Class body follows. Create objects with: new {name}()",
            extract_groups=['indent', 'name', 'parent', 'interfaces']
        ),
        PatternDef(
            name='main_method',
            regex=r'^(\s*)public\s+static\s+void\s+main\s*\(\s*String\s*\[\s*\]\s*(\w+)\s*\)',
            concept='function_def',
            explanation_template="The main method - program execution starts here",
            next_template="This is the entry point; code in this method runs first",
            extract_groups=['indent', 'args']
        ),
        PatternDef(
            name='method_def',
            regex=r'^(\s*)(?:public|private|protected)?\s*(?:static)?\s*(\w+)\s+(\w+)\s*\((.*?)\)\s*\{',
            concept='function_def',
            explanation_template="Create a method '{name}' that returns {return_type}",
            next_template="Method body follows. Call with: {name}({params})",
            extract_groups=['indent', 'return_type', 'name', 'params']
        ),
        PatternDef(
            name='for_loop',
            regex=r'^(\s*)for\s*\(\s*(?:int)?\s*(\w+)\s*=\s*(\d+)\s*;\s*\w+\s*(<|<=|>|>=)\s*(\d+)\s*;',
            concept='for_loop',
            explanation_template="Loop with '{var}' from {start}, continuing while {var} {op} {end}",
            next_template="Runs the code block, updates {var}, repeats until condition is false",
            extract_groups=['indent', 'var', 'start', 'op', 'end']
        ),
        PatternDef(
            name='for_each',
            regex=r'^(\s*)for\s*\(\s*(\w+)\s+(\w+)\s*:\s*(\w+)\s*\)',
            concept='for_loop',
            explanation_template="Loop through each {type} in '{collection}', calling it '{var}'",
            next_template="Runs code block for each element in {collection}",
            extract_groups=['indent', 'type', 'var', 'collection']
        ),
        PatternDef(
            name='while_loop',
            regex=r'^(\s*)while\s*\(\s*(.+)\s*\)',
            concept='while_loop',
            explanation_template="Keep looping while '{condition}' is true",
            next_template="Checks condition, runs block if true, repeats",
            extract_groups=['indent', 'condition']
        ),
        PatternDef(
            name='if_statement',
            regex=r'^(\s*)if\s*\(\s*(.+)\s*\)',
            concept='if_statement',
            explanation_template="Check if '{condition}' is true",
            next_template="If true, runs the code block; else, skips or goes to else",
            extract_groups=['indent', 'condition']
        ),
        PatternDef(
            name='sysout',
            regex=r'^(\s*)System\.out\.println\s*\((.*)\)',
            concept='print_output',
            explanation_template="Print {content} to the console (with newline)",
            next_template="Output appears in console, cursor moves to next line",
            extract_groups=['indent', 'content']
        ),
        PatternDef(
            name='variable_decl',
            regex=r'^(\s*)(\w+)\s+(\w+)\s*=\s*(.+);',
            concept='assignment',
            explanation_template="Create a {type} variable '{name}' with value {value}",
            next_template="'{name}' is now set and can be used",
            extract_groups=['indent', 'type', 'name', 'value']
        ),
        PatternDef(
            name='return_statement',
            regex=r'^(\s*)return\s+(.+);',
            concept='return_statement',
            explanation_template="Return {value} from this method",
            next_template="Method exits, caller receives: {value}",
            extract_groups=['indent', 'value']
        ),
        PatternDef(
            name='try_block',
            regex=r'^(\s*)try\s*\{',
            concept='try_block',
            explanation_template="Attempt to run the following code",
            next_template="If exception occurs, execution jumps to 'catch'",
            extract_groups=['indent']
        ),
        PatternDef(
            name='catch_block',
            regex=r'^(\s*)\}\s*catch\s*\(\s*(\w+)\s+(\w+)\s*\)',
            concept='catch_except',
            explanation_template="Catch {exception_type} exceptions, storing in '{var}'",
            next_template="This code runs if that exception type was thrown",
            extract_groups=['indent', 'exception_type', 'var']
        ),
        PatternDef(
            name='comment_single',
            regex=r'^(\s*)//\s*(.*)',
            concept='comment',
            explanation_template="Comment: {content}",
            next_template="Java ignores this line",
            extract_groups=['indent', 'content']
        ),
    ],
    
    'go': [
        PatternDef(
            name='package_decl',
            regex=r'^package\s+(\w+)',
            concept='import_statement',
            explanation_template="Declare this file belongs to package '{name}'",
            next_template="All code in this file is part of the '{name}' package",
            extract_groups=['name']
        ),
        PatternDef(
            name='func_def',
            regex=r'^func\s+(\w+)\s*\((.*?)\)(?:\s*(\w+))?\s*\{',
            concept='function_def',
            explanation_template="Create a function called '{name}'" + (" returning {return_type}" if "{return_type}" else ""),
            next_template="Function body follows. Call with: {name}()",
            extract_groups=['name', 'params', 'return_type']
        ),
        PatternDef(
            name='main_func',
            regex=r'^func\s+main\s*\(\s*\)',
            concept='function_def',
            explanation_template="The main function - program execution starts here",
            next_template="This is the entry point of the program",
            extract_groups=[]
        ),
        PatternDef(
            name='for_loop',
            regex=r'^(\s*)for\s+(\w+)\s*:=\s*(\d+)\s*;\s*\w+\s*(<|<=|>|>=)\s*(\d+)',
            concept='for_loop',
            explanation_template="Loop with '{var}' from {start} while {var} {op} {end}",
            next_template="Runs code block, updates {var}, repeats",
            extract_groups=['indent', 'var', 'start', 'op', 'end']
        ),
        PatternDef(
            name='for_range',
            regex=r'^(\s*)for\s+(?:(\w+)\s*,\s*)?(\w+)\s*:=\s*range\s+(\w+)',
            concept='for_loop',
            explanation_template="Loop through '{collection}', getting {index_or_item} each time",
            next_template="Runs code block for each element",
            extract_groups=['indent', 'index', 'value', 'collection']
        ),
        PatternDef(
            name='if_statement',
            regex=r'^(\s*)if\s+(.+)\s*\{',
            concept='if_statement',
            explanation_template="Check if '{condition}' is true",
            next_template="If true, runs the code block",
            extract_groups=['indent', 'condition']
        ),
        PatternDef(
            name='var_decl_short',
            regex=r'^(\s*)(\w+)\s*:=\s*(.+)',
            concept='assignment',
            explanation_template="Create variable '{name}' with value {value} (type inferred)",
            next_template="'{name}' is now set with automatically determined type",
            extract_groups=['indent', 'name', 'value']
        ),
        PatternDef(
            name='fmt_println',
            regex=r'^(\s*)fmt\.Println\s*\((.*)\)',
            concept='print_output',
            explanation_template="Print {content} to console with newline",
            next_template="Output appears in terminal",
            extract_groups=['indent', 'content']
        ),
        PatternDef(
            name='return_statement',
            regex=r'^(\s*)return\s+(.+)',
            concept='return_statement',
            explanation_template="Return {value} from this function",
            next_template="Function exits, caller receives: {value}",
            extract_groups=['indent', 'value']
        ),
        PatternDef(
            name='import_single',
            regex=r'^import\s+"(.+)"',
            concept='import_statement',
            explanation_template="Import the '{package}' package",
            next_template="Can now use {package}'s functions",
            extract_groups=['package']
        ),
        PatternDef(
            name='comment',
            regex=r'^(\s*)//\s*(.*)',
            concept='comment',
            explanation_template="Comment: {content}",
            next_template="Go ignores this line",
            extract_groups=['indent', 'content']
        ),
    ],
    
    'rust': [
        PatternDef(
            name='fn_def',
            regex=r'^(\s*)(?:pub\s+)?fn\s+(\w+)\s*\((.*?)\)(?:\s*->\s*(\w+))?\s*\{',
            concept='function_def',
            explanation_template="Create a function called '{name}'" + (" returning {return_type}" if "{return_type}" else ""),
            next_template="Function body follows. Call with: {name}()",
            extract_groups=['indent', 'name', 'params', 'return_type']
        ),
        PatternDef(
            name='main_fn',
            regex=r'^fn\s+main\s*\(\s*\)',
            concept='function_def',
            explanation_template="The main function - program execution starts here",
            next_template="This is the entry point of the Rust program",
            extract_groups=[]
        ),
        PatternDef(
            name='let_binding',
            regex=r'^(\s*)let\s+(\w+)\s*=\s*(.+);',
            concept='assignment',
            explanation_template="Create an immutable variable '{name}' with value {value}",
            next_template="'{name}' is set but CANNOT be changed later",
            extract_groups=['indent', 'name', 'value']
        ),
        PatternDef(
            name='let_mut_binding',
            regex=r'^(\s*)let\s+mut\s+(\w+)\s*=\s*(.+);',
            concept='assignment',
            explanation_template="Create a mutable variable '{name}' with value {value}",
            next_template="'{name}' is set and CAN be changed later",
            extract_groups=['indent', 'name', 'value']
        ),
        PatternDef(
            name='for_in',
            regex=r'^(\s*)for\s+(\w+)\s+in\s+(.+)\s*\{',
            concept='for_loop',
            explanation_template="Loop through each item in {collection}, calling each '{var}'",
            next_template="Runs code block for each item",
            extract_groups=['indent', 'var', 'collection']
        ),
        PatternDef(
            name='while_loop',
            regex=r'^(\s*)while\s+(.+)\s*\{',
            concept='while_loop',
            explanation_template="Keep looping while '{condition}' is true",
            next_template="Checks condition, runs block if true, repeats",
            extract_groups=['indent', 'condition']
        ),
        PatternDef(
            name='if_statement',
            regex=r'^(\s*)if\s+(.+)\s*\{',
            concept='if_statement',
            explanation_template="Check if '{condition}' is true",
            next_template="If true, runs the code block",
            extract_groups=['indent', 'condition']
        ),
        PatternDef(
            name='println_macro',
            regex=r'^(\s*)println!\s*\((.*)\)',
            concept='print_output',
            explanation_template="Print {content} to console with newline",
            next_template="Output appears in terminal",
            extract_groups=['indent', 'content']
        ),
        PatternDef(
            name='return_statement',
            regex=r'^(\s*)return\s+(.+);',
            concept='return_statement',
            explanation_template="Return {value} from this function",
            next_template="Function exits, caller receives: {value}",
            extract_groups=['indent', 'value']
        ),
        PatternDef(
            name='use_statement',
            regex=r'^use\s+(.+);',
            concept='import_statement',
            explanation_template="Import {path} into scope",
            next_template="Can now use the imported items directly",
            extract_groups=['path']
        ),
        PatternDef(
            name='struct_def',
            regex=r'^(\s*)(?:pub\s+)?struct\s+(\w+)\s*\{',
            concept='class_def',
            explanation_template="Define a struct called '{name}' (custom data type)",
            next_template="Fields are defined inside the braces",
            extract_groups=['indent', 'name']
        ),
        PatternDef(
            name='comment',
            regex=r'^(\s*)//\s*(.*)',
            concept='comment',
            explanation_template="Comment: {content}",
            next_template="Rust ignores this line",
            extract_groups=['indent', 'content']
        ),
    ],
    
    'c': [
        PatternDef(
            name='include_system',
            regex=r'^#include\s*<(.+)>',
            concept='import_statement',
            explanation_template="Include the system header '{header}'",
            next_template="Can now use functions from {header}",
            extract_groups=['header']
        ),
        PatternDef(
            name='include_local',
            regex=r'^#include\s*"(.+)"',
            concept='import_statement',
            explanation_template="Include the local header file '{header}'",
            next_template="Brings in declarations from that file",
            extract_groups=['header']
        ),
        PatternDef(
            name='main_func',
            regex=r'^int\s+main\s*\(\s*(?:void|int\s+\w+,\s*char\s*\*\s*\w+\[\])?\s*\)',
            concept='function_def',
            explanation_template="The main function - program execution starts here",
            next_template="This is the entry point; return 0 means success",
            extract_groups=[]
        ),
        PatternDef(
            name='func_def',
            regex=r'^(\w+)\s+(\w+)\s*\((.*?)\)\s*\{',
            concept='function_def',
            explanation_template="Create a function '{name}' returning {return_type}",
            next_template="Function body follows. Call with: {name}()",
            extract_groups=['return_type', 'name', 'params']
        ),
        PatternDef(
            name='for_loop',
            regex=r'^(\s*)for\s*\(\s*(?:int\s+)?(\w+)\s*=\s*(\d+)\s*;\s*\w+\s*(<|<=|>|>=)\s*(\d+)',
            concept='for_loop',
            explanation_template="Loop with '{var}' from {start} while {var} {op} {end}",
            next_template="Runs code block, updates {var}, repeats until false",
            extract_groups=['indent', 'var', 'start', 'op', 'end']
        ),
        PatternDef(
            name='while_loop',
            regex=r'^(\s*)while\s*\(\s*(.+)\s*\)',
            concept='while_loop',
            explanation_template="Keep looping while '{condition}' is true",
            next_template="Checks condition, runs block if true, repeats",
            extract_groups=['indent', 'condition']
        ),
        PatternDef(
            name='if_statement',
            regex=r'^(\s*)if\s*\(\s*(.+)\s*\)',
            concept='if_statement',
            explanation_template="Check if '{condition}' is true",
            next_template="If true, runs the code block",
            extract_groups=['indent', 'condition']
        ),
        PatternDef(
            name='printf',
            regex=r'^(\s*)printf\s*\((.*)\)',
            concept='print_output',
            explanation_template="Print {content} to the console",
            next_template="Output appears on screen (use \\n for newline)",
            extract_groups=['indent', 'content']
        ),
        PatternDef(
            name='variable_decl',
            regex=r'^(\s*)(\w+)\s+(\w+)\s*=\s*(.+);',
            concept='assignment',
            explanation_template="Create a {type} variable '{name}' with value {value}",
            next_template="'{name}' is now set in memory",
            extract_groups=['indent', 'type', 'name', 'value']
        ),
        PatternDef(
            name='return_statement',
            regex=r'^(\s*)return\s+(.+);',
            concept='return_statement',
            explanation_template="Return {value} from this function",
            next_template="Function exits, caller receives: {value}",
            extract_groups=['indent', 'value']
        ),
        PatternDef(
            name='comment',
            regex=r'^(\s*)//\s*(.*)',
            concept='comment',
            explanation_template="Comment: {content}",
            next_template="Compiler ignores this line",
            extract_groups=['indent', 'content']
        ),
    ],

    'sql': [
        PatternDef(
            name='select_from',
            regex=r'^\s*SELECT\s+(.+?)\s+FROM\s+(\w+)',
            concept='function_call',
            explanation_template="Get columns {columns} from the '{table}' table",
            next_template="Returns matching rows from the database",
            extract_groups=['columns', 'table']
        ),
        PatternDef(
            name='select_all',
            regex=r'^\s*SELECT\s+\*\s+FROM\s+(\w+)',
            concept='function_call',
            explanation_template="Get ALL columns from the '{table}' table",
            next_template="Returns all rows with all their data",
            extract_groups=['table']
        ),
        PatternDef(
            name='where_clause',
            regex=r'WHERE\s+(.+?)(?:;|$)',
            concept='if_statement',
            explanation_template="Filter results where '{condition}'",
            next_template="Only rows matching this condition are included",
            extract_groups=['condition']
        ),
        PatternDef(
            name='insert_into',
            regex=r'^\s*INSERT\s+INTO\s+(\w+)',
            concept='assignment',
            explanation_template="Add a new row to the '{table}' table",
            next_template="A new record is created with the specified values",
            extract_groups=['table']
        ),
        PatternDef(
            name='update_set',
            regex=r'^\s*UPDATE\s+(\w+)\s+SET\s+(.+?)(?:\s+WHERE|;|$)',
            concept='assignment',
            explanation_template="Modify data in '{table}': set {changes}",
            next_template="Updates matching rows in the database",
            extract_groups=['table', 'changes']
        ),
        PatternDef(
            name='delete_from',
            regex=r'^\s*DELETE\s+FROM\s+(\w+)',
            concept='function_call',
            explanation_template="Remove rows from the '{table}' table",
            next_template="Matching rows are permanently deleted",
            extract_groups=['table']
        ),
        PatternDef(
            name='create_table',
            regex=r'^\s*CREATE\s+TABLE\s+(\w+)',
            concept='class_def',
            explanation_template="Create a new table called '{table}'",
            next_template="Table structure is defined in the parentheses",
            extract_groups=['table']
        ),
        PatternDef(
            name='join',
            regex=r'JOIN\s+(\w+)\s+ON\s+(.+?)(?:\s+WHERE|\s+JOIN|;|$)',
            concept='function_call',
            explanation_template="Combine with '{table}' table where {condition}",
            next_template="Links rows from both tables based on the condition",
            extract_groups=['table', 'condition']
        ),
        PatternDef(
            name='order_by',
            regex=r'ORDER\s+BY\s+(.+?)(?:\s+ASC|\s+DESC)?(?:;|$)',
            concept='function_call',
            explanation_template="Sort results by {columns}",
            next_template="Results are ordered by these columns",
            extract_groups=['columns']
        ),
        PatternDef(
            name='group_by',
            regex=r'GROUP\s+BY\s+(.+?)(?:\s+HAVING|;|$)',
            concept='function_call',
            explanation_template="Group rows by {columns}",
            next_template="Rows with same values are combined for aggregation",
            extract_groups=['columns']
        ),
        PatternDef(
            name='comment',
            regex=r'^--\s*(.*)',
            concept='comment',
            explanation_template="Comment: {content}",
            next_template="SQL ignores this line",
            extract_groups=['content']
        ),
    ],

    'bash': [
        PatternDef(
            name='shebang',
            regex=r'^#!(.+)',
            concept='import_statement',
            explanation_template="Use {interpreter} to run this script",
            next_template="Tells the system which program interprets this file",
            extract_groups=['interpreter']
        ),
        PatternDef(
            name='variable_assign',
            regex=r'^(\s*)(\w+)=(.+)',
            concept='assignment',
            explanation_template="Set variable '{name}' to {value}",
            next_template="Use ${name} to access this value later",
            extract_groups=['indent', 'name', 'value']
        ),
        PatternDef(
            name='echo',
            regex=r'^(\s*)echo\s+(.+)',
            concept='print_output',
            explanation_template="Print {content} to the terminal",
            next_template="Output appears on screen",
            extract_groups=['indent', 'content']
        ),
        PatternDef(
            name='if_statement',
            regex=r'^(\s*)if\s+\[\s*(.+)\s*\]',
            concept='if_statement',
            explanation_template="Check if '{condition}'",
            next_template="If true, runs commands until 'fi'",
            extract_groups=['indent', 'condition']
        ),
        PatternDef(
            name='fi',
            regex=r'^(\s*)fi\s*$',
            concept='else_statement',
            explanation_template="End of the if statement",
            next_template="Continues with code after this point",
            extract_groups=['indent']
        ),
        PatternDef(
            name='for_loop',
            regex=r'^(\s*)for\s+(\w+)\s+in\s+(.+)',
            concept='for_loop',
            explanation_template="Loop through {items}, calling each one '{var}'",
            next_template="Runs commands until 'done' for each item",
            extract_groups=['indent', 'var', 'items']
        ),
        PatternDef(
            name='while_loop',
            regex=r'^(\s*)while\s+\[\s*(.+)\s*\]',
            concept='while_loop',
            explanation_template="Keep looping while '{condition}'",
            next_template="Runs commands until 'done' while condition is true",
            extract_groups=['indent', 'condition']
        ),
        PatternDef(
            name='done',
            regex=r'^(\s*)done\s*$',
            concept='else_statement',
            explanation_template="End of the loop",
            next_template="Loop finishes, continues with code after",
            extract_groups=['indent']
        ),
        PatternDef(
            name='function_def',
            regex=r'^(\s*)(\w+)\s*\(\s*\)\s*\{',
            concept='function_def',
            explanation_template="Create a function called '{name}'",
            next_template="Function body follows. Call with: {name}",
            extract_groups=['indent', 'name']
        ),
        PatternDef(
            name='comment',
            regex=r'^(\s*)#\s*(.*)',
            concept='comment',
            explanation_template="Comment: {content}",
            next_template="Shell ignores this line",
            extract_groups=['indent', 'content']
        ),
    ],
}

# Add aliases for similar languages
LANGUAGE_PATTERNS['cpp'] = LANGUAGE_PATTERNS.get('c', [])  # C++ uses C patterns as base
LANGUAGE_PATTERNS['csharp'] = LANGUAGE_PATTERNS.get('java', [])  # C# similar to Java
LANGUAGE_PATTERNS['typescript'] = LANGUAGE_PATTERNS.get('javascript', [])  # TS similar to JS
LANGUAGE_PATTERNS['kotlin'] = LANGUAGE_PATTERNS.get('java', [])  # Kotlin similar to Java
LANGUAGE_PATTERNS['swift'] = LANGUAGE_PATTERNS.get('rust', [])  # Swift similar-ish to Rust
LANGUAGE_PATTERNS['ruby'] = LANGUAGE_PATTERNS.get('python', [])  # Ruby similar to Python
LANGUAGE_PATTERNS['php'] = LANGUAGE_PATTERNS.get('javascript', [])  # PHP similar to JS


def get_patterns_for_language(language: str) -> List[PatternDef]:
    """Get pattern definitions for a language."""
    return LANGUAGE_PATTERNS.get(language.lower(), [])


def get_concept_info(concept: str) -> dict:
    """Get universal concept information."""
    return UNIVERSAL_CONCEPTS.get(concept, {
        'what': 'A code construct',
        'analogy': 'A building block of the program'
    })
