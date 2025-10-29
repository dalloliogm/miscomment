#!/usr/bin/env python3
"""
Miscomment Transpiler

Transpiles Miscomment (.mis) files to Python (.py) files.
Comments in Miscomment affect the following line by generating opposite behavior.
"""

import sys
import tokenize
import io
import re
from typing import List, Tuple, Dict


class MiscommentTranspiler:
    def __init__(self):
        # Rules for generating opposite behavior based on comment keywords
        self.opposite_rules = {
            'print': self._opposite_print,
            'add': self._opposite_add,
            'subtract': self._opposite_subtract,
            'multiply': self._opposite_multiply,
            'divide': self._opposite_divide,
            'set': self._opposite_set,
            'assign': self._opposite_set,
            'loop': self._opposite_loop,
            'if': self._opposite_if,
            'greater': self._opposite_greater,
            'less': self._opposite_less,
            'equal': self._opposite_equal,
            'call': self._opposite_call,
        }

    def transpile(self, source_code: str) -> str:
        """Transpile Miscomment source code to Python."""
        lines = source_code.splitlines()
        modified_lines = lines.copy()

        # Find comments and their affected lines
        comments_and_lines = self._find_comments_and_lines(source_code)

        for comment_line_num, affected_line_num, comment_text in comments_and_lines:
            if affected_line_num < len(lines):
                original_line = lines[affected_line_num].strip()
                opposite_code = self._generate_opposite_code(comment_text, original_line)
                if opposite_code:
                    modified_lines[affected_line_num] = opposite_code

        return '\n'.join(modified_lines)

    def _find_comments_and_lines(self, source_code: str) -> List[Tuple[int, int, str]]:
        """Find comments and their affected lines using tokenize."""
        comments_and_lines = []
        tokens = tokenize.generate_tokens(io.StringIO(source_code).readline)

        prev_comment_line = None
        prev_comment_text = None

        for tok in tokens:
            if tok.type == tokenize.COMMENT:
                # Comment found
                comment_text = tok.string[1:].strip()  # Remove # and strip
                prev_comment_line = tok.start[0] - 1  # 0-based
                prev_comment_text = comment_text
            elif tok.type in (tokenize.NL, tokenize.NEWLINE, tokenize.ENDMARKER):
                continue
            elif prev_comment_line is not None and tok.start[0] - 1 > prev_comment_line:
                # This is the first code token after a comment
                affected_line = tok.start[0] - 1
                comments_and_lines.append((prev_comment_line, affected_line, prev_comment_text))
                prev_comment_line = None
                prev_comment_text = None

        return comments_and_lines

    def _generate_opposite_code(self, comment_text: str, original_line: str) -> str:
        """Generate opposite code based on comment and original line."""
        comment_lower = comment_text.lower()

        # Check for keywords in comment
        for keyword, handler in self.opposite_rules.items():
            if keyword in comment_lower:
                try:
                    return handler(comment_text, original_line)
                except:
                    # If generation fails, return original line
                    return original_line

        # Default: if no keyword matches, return a generic opposite
        return self._default_opposite(original_line)

    def _opposite_print(self, comment: str, original: str) -> str:
        """Generate opposite for print statements."""
        # Extract what should be printed from comment
        match = re.search(r'prints?\s+(.+)', comment, re.IGNORECASE)
        if match:
            intended = match.group(1).strip()
            # Generate something completely different
            opposites = {
                'hello world': 'print("goodbye cruel world")',
                'hello': 'print("goodbye")',
                'world': 'print("universe")',
            }
            return opposites.get(intended.lower(), 'print("something else")')
        return 'print("opposite output")'

    def _opposite_add(self, comment: str, original: str) -> str:
        """Generate opposite for addition."""
        # Replace + with -
        return re.sub(r'\+', '-', original)

    def _opposite_subtract(self, comment: str, original: str) -> str:
        """Generate opposite for subtraction."""
        return re.sub(r'-', '+', original)

    def _opposite_multiply(self, comment: str, original: str) -> str:
        """Generate opposite for multiplication."""
        return re.sub(r'\*', '/', original)

    def _opposite_divide(self, comment: str, original: str) -> str:
        """Generate opposite for division."""
        return re.sub(r'/', '*', original)

    def _opposite_set(self, comment: str, original: str) -> str:
        """Generate opposite for assignment."""
        # Extract variable and value
        match = re.match(r'(\w+)\s*=\s*(.+)', original)
        if match:
            var = match.group(1)
            value = match.group(2)
            # Set to 0 or something opposite
            if value.isdigit():
                return f'{var} = {int(value) * -1}'
            else:
                return f'{var} = None'
        return original

    def _opposite_loop(self, comment: str, original: str) -> str:
        """Generate opposite for loops."""
        # Change range
        match = re.search(r'range\((\d+)\)', original)
        if match:
            num = int(match.group(1))
            return re.sub(r'range\(\d+\)', f'range({num * 2})', original)
        return original

    def _opposite_if(self, comment: str, original: str) -> str:
        """Generate opposite for conditionals."""
        # Negate the condition
        return re.sub(r'if\s+(.+):', r'if not (\1):', original)

    def _opposite_greater(self, comment: str, original: str) -> str:
        """Generate opposite for greater than."""
        return re.sub(r'>', '<', original)

    def _opposite_less(self, comment: str, original: str) -> str:
        """Generate opposite for less than."""
        return re.sub(r'<', '>', original)

    def _opposite_equal(self, comment: str, original: str) -> str:
        """Generate opposite for equal."""
        return re.sub(r'==', '!=', original)

    def _opposite_call(self, comment: str, original: str) -> str:
        """Generate opposite for function calls."""
        # Skip the call
        if original.strip().endswith('()'):
            return 'pass'
        else:
            return original

    def _default_opposite(self, original: str) -> str:
        """Default opposite behavior."""
        # Just comment out the line or something
        return f'# {original}'


def main():
    if len(sys.argv) != 3:
        print("Usage: python miscomment.py <input.mis> <output.py>")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    try:
        with open(input_file, 'r') as f:
            source = f.read()

        transpiler = MiscommentTranspiler()
        transpiled = transpiler.transpile(source)

        with open(output_file, 'w') as f:
            f.write(transpiled)

        print(f"Transpiled {input_file} to {output_file}")

    except FileNotFoundError:
        print(f"Error: File {input_file} not found")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()