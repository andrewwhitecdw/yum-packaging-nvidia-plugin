import ast
import os
import unittest


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TestReviveMsg(unittest.TestCase):
    def test_no_unused_val_or_return(self):
        source_path = os.path.join(ROOT, 'nvidia-dnf.py')
        with open(source_path) as f:
            tree = ast.parse(f.read())

        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef) and node.name == 'revive_msg':
                args = [a.arg for a in node.args.args]
                self.assertEqual(args, ['var', 'msg'])
                self.assertFalse(node.args.defaults)
                returns = [n for n in ast.walk(node) if isinstance(n, ast.Return)]
                self.assertEqual(returns, [])
                return
        self.fail('revive_msg not found')


