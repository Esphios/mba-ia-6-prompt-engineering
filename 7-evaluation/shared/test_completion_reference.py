"""Offline tests of response and reference contracts; SDK is mocked."""
import importlib.util
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import patch

N = types.SimpleNamespace


class Contracts(unittest.TestCase):
    def setUp(self):
        stubs = {name: types.ModuleType(name) for name in ('langchain', 'langchain.prompts', 'shared', 'shared.clients', 'shared.parsers')}
        stubs['langchain.prompts'].load_prompt = lambda path: None
        stubs['shared.clients'].get_model_name = lambda: 'fixture'
        stubs['shared.clients'].get_temperature = lambda: 0
        stubs['shared.parsers'].coerce_text_content = str
        self.stubs = stubs
        spec = importlib.util.spec_from_file_location('prompt_helpers', Path(__file__).with_name('prompts.py'))
        self.module = importlib.util.module_from_spec(spec)
        with patch.dict(sys.modules, stubs):
            spec.loader.exec_module(self.module)

    def execute(self, mode, content='answer', finish='stop', choices=1):
        client = N(chat=N(completions=N(create=lambda **kw: N(choices=[N(finish_reason=finish, message=N(content=content))] * choices))))
        prompt = N(format=lambda **kw: 'prompt', format_messages=lambda **kw: [N(type='human', content='prompt')])
        with patch.dict(sys.modules, self.stubs):
            if mode == 'text':
                return self.module.execute_text_prompt(prompt, {'code':'code'}, client)
            return self.module.execute_chat_prompt(prompt, {}, client, code='code')

    def test_text_valid(self):
        self.assertEqual(self.execute('text'), {'output':'answer'})

    def test_chat_valid(self):
        self.assertEqual(self.execute('chat'), {'output':'answer'})

    def test_text_truncated(self):
        with self.assertRaises(ValueError): self.execute('text', finish='length')

    def test_chat_truncated(self):
        with self.assertRaises(ValueError): self.execute('chat', finish='length')

    def test_text_multiple(self):
        with self.assertRaises(ValueError): self.execute('text', choices=2)

    def test_chat_blank(self):
        with self.assertRaises(ValueError): self.execute('chat', content=' ')

    def test_chat_nontext(self):
        with self.assertRaises(ValueError): self.execute('chat', content=None)

    def test_text_no_choice(self):
        with self.assertRaises(ValueError): self.execute('text', choices=0)

    def test_filtered(self):
        with self.assertRaises(ValueError): self.execute('chat', finish='content_filter')


if __name__ == '__main__':
    unittest.main()
