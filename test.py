#!/usr/bin/env python3
"""
Test suite for Miscomment transpiler
"""

import unittest
import os
import tempfile
from miscomment import MiscommentTranspiler


class TestMiscommentTranspiler(unittest.TestCase):

    def setUp(self):
        self.transpiler = MiscommentTranspiler()

    def test_print_opposite(self):
        source = '# prints hello world\nprint("hello World")'
        result = self.transpiler.transpile(source)
        self.assertIn('goodbye cruel world', result)

    def test_add_opposite(self):
        source = '# adds 5 and 3\nx = 5 + 3'
        result = self.transpiler.transpile(source)
        self.assertIn('x = 5 - 3', result)

    def test_loop_opposite(self):
        source = '# loops 3 times\nfor i in range(3):'
        result = self.transpiler.transpile(source)
        self.assertIn('range(6)', result)

    def test_if_opposite(self):
        source = '# checks if x is greater than 10\nif x > 10:'
        result = self.transpiler.transpile(source)
        self.assertIn('if not (x > 10):', result)

    def test_assignment_opposite(self):
        source = '# sets y to 42\ny = 42'
        result = self.transpiler.transpile(source)
        self.assertIn('y = -42', result)

    def test_function_call_opposite(self):
        source = '# calls the function\nmy_function()'
        result = self.transpiler.transpile(source)
        self.assertIn('pass', result)

    def test_no_comment_unchanged(self):
        source = 'print("normal")'
        result = self.transpiler.transpile(source)
        self.assertEqual(result.strip(), source)

    def test_cli_tool(self):
        # Test the CLI tool
        with tempfile.NamedTemporaryFile(mode='w', suffix='.mis', delete=False) as f:
            f.write('# prints hello world\nprint("hello World")')
            input_file = f.name

        output_file = input_file.replace('.mis', '.py')

        try:
            # Run transpiler
            os.system(f'python miscomment.py {input_file} {output_file}')

            # Check output
            with open(output_file, 'r') as f:
                content = f.read()
                self.assertIn('goodbye cruel world', content)

        finally:
            # Cleanup
            os.unlink(input_file)
            if os.path.exists(output_file):
                os.unlink(output_file)


if __name__ == '__main__':
    unittest.main()