"""Offline checks for the files students assemble in Week 6 Lessons 26 and 27."""
import json
import inspect
import io
import contextlib
import types
import unittest
from unittest.mock import patch
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
import my_email_graph as email
import my_document_graph as document
import my_email_groq as live_email
import my_document_groq as live_document
from week06_common import ASSETS

class GuidedGraphTests(unittest.TestCase):
    def test_email_three_cases_and_drafts(self):
        samples = json.loads((ASSETS / 'emails.json').read_text())
        graph = email.build_graph()
        for case in ('legitimate', 'spam', 'urgent'):
            with self.subTest(case=case):
                result = email.process_case(graph, samples[case])
                expected = ['read_email', 'classify_email']
                expected += ['handle_spam'] if case == 'spam' else ['draft_response', 'notify_mr_wayne']
                self.assertEqual(result['visited'], expected)
                self.assertEqual(result['is_spam'], case == 'spam')
                if case == 'spam':
                    self.assertIsNone(result['draft'])
                else:
                    self.assertIn('review', result['draft'])

    def test_changed_input_takes_spam_branch(self):
        samples = json.loads((ASSETS / 'emails.json').read_text())
        changed = {**samples['legitimate'], 'subject': 'Lottery prize'}
        result = email.process_case(email.build_graph(), changed)
        self.assertEqual(result['visited'][-1], 'handle_spam')
        self.assertIsNone(result['draft'])

    def test_bad_model_json_is_rejected(self):
        for value in ('not json', '{"is_spam":"false"}', '[]', '{"is_spam":0}'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                live_email.parse_classification(value)
        self.assertFalse(live_email.parse_classification('{"is_spam":false}')['is_spam'])

    def assert_round_trip(self, task, tool):
        result = document.run_task(document.build_graph(), task)
        messages = result['messages']
        self.assertEqual([type(m) for m in messages], [HumanMessage, AIMessage, ToolMessage, AIMessage])
        self.assertEqual(len(messages[1].tool_calls), 1)
        call = messages[1].tool_calls[0]
        self.assertEqual(call['name'], tool)
        self.assertEqual(messages[2].name, tool)
        self.assertEqual(messages[2].tool_call_id, call['id'])
        self.assertEqual(messages[-1].tool_calls, [])
        return messages

    def test_math_completes_real_tool_round_trip(self):
        messages = self.assert_round_trip('math', 'divide')
        self.assertEqual(str(messages[2].content), '1358.0')
        self.assertIn('1358.0', str(messages[-1].content))

    def test_note_uses_labeled_transcript(self):
        messages = self.assert_round_trip('note', 'extract_text')
        self.assertIn('NOT image recognition', str(messages[2].content))
        self.assertIn('200 g spinach', str(messages[-1].content))

    def run_with_changed_call(self, task, changed_args):
        original = document.AIMessage
        def change_request(*args, **kwargs):
            for call in kwargs.get('tool_calls', []):
                call['args'] = changed_args
            return original(*args, **kwargs)
        with patch.object(document, 'AIMessage', side_effect=change_request):
            return document.run_task(document.build_graph(), task)['messages']

    def test_tool_reports_zero_division(self):
        messages = self.run_with_changed_call('math', {'a': 100.0, 'b': 0.0})
        self.assertEqual(str(messages[2].content), 'ERROR: cannot divide by zero')
        self.assertIn('ERROR: cannot divide by zero', str(messages[-1].content))
        self.assertEqual(messages[-1].tool_calls, [])

    def test_tool_refuses_other_file_paths(self):
        for path in ('../private.png', '/etc/passwd'):
            messages = self.run_with_changed_call('note', {'img_path': path})
            self.assertEqual(str(messages[2].content), 'ERROR: only assets/wayne_training_note.png is allowed')

    def test_offline_never_constructs_model(self):
        with patch('week06_common.get_llm', side_effect=AssertionError('Unexpected model call')):
            samples = json.loads((ASSETS / 'emails.json').read_text())
            email.process_case(email.build_graph(), samples['legitimate'])
            document.run_task(document.build_graph(), 'note')

    def test_unknown_question_does_not_read_note(self):
        reply = document.scripted_assistant({'messages': [HumanMessage(content='What is 6790 over 5?')]})
        self.assertEqual(reply.tool_calls, [])
        self.assertIn('Unsupported', str(reply.content))

    def test_missing_return_edge_is_detected(self):
        source = inspect.getsource(document).replace('    builder.add_edge("tools", "assistant")', '')
        module = types.ModuleType('missing_edge')
        exec(compile(source, 'missing_edge.py', 'exec'), module.__dict__)
        result = module.run_task(module.build_graph(), 'math')
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            summary = module.summarize_messages(result)
        self.assertFalse(summary['complete'])
        self.assertEqual(len(summary['calls']), 1)
        self.assertEqual(len(summary['results']), 1)
        self.assertIn('missing final assistant answer', output.getvalue())

    def test_wrong_router_label_raises_keyerror(self):
        samples = json.loads((ASSETS / 'emails.json').read_text())
        with patch.object(email, 'route_email', return_value='request'):
            with self.assertRaises(KeyError):
                email.process_case(email.build_graph(), samples['legitimate'])

    def test_live_email_adapter_with_mock_model(self):
        class Response:
            def __init__(self, content): self.content = content
        class Model:
            def bind(self, **kwargs): return self
            def invoke(self, messages):
                if 'Classify' in messages[0].content:
                    return Response('{"is_spam":false,"category":"request"}')
                return Response('Draft for review')
        samples = json.loads((ASSETS / 'emails.json').read_text())
        with patch.object(live_email, 'get_llm', return_value=Model()):
            result = email.process_case(email.build_graph(live_email.classify_with_model, live_email.draft_with_model), samples['legitimate'])
        self.assertEqual(result['draft'], 'Draft for review')
        self.assertEqual(result['visited'][-1], 'notify_mr_wayne')

    def test_live_document_adapter_with_mock_model(self):
        image_calls = []
        class Model:
            def bind_tools(self, *args, **kwargs): return self
            def invoke(self, messages):
                last = messages[-1]
                if isinstance(last.content, list):
                    image_calls.append(last.content[1]['image_url']['url'])
                    return AIMessage(content='SHOPPING ITEMS: 200 g spinach')
                if isinstance(last, ToolMessage):
                    return AIMessage(content='Result: ' + str(last.content))
                name, args = ('divide', {'a':6790.,'b':5.}) if last.content == document.MATH_QUESTION else ('extract_text', {'img_path':'assets/wayne_training_note.png'})
                return AIMessage(content='', tool_calls=[{'name':name,'args':args,'id':'mock','type':'tool_call'}])
        with patch.object(live_document, 'get_llm', return_value=Model()):
            graph = document.build_graph(live_document.assistant_with_model, [document.divide, live_document.extract_text])
            math = document.run_task(graph, 'math')
            note = document.run_task(graph, 'note')
        self.assertEqual(str(math['messages'][2].content), '1358.0')
        self.assertIn('200 g spinach', str(note['messages'][-1].content))
        self.assertTrue(image_calls[0].startswith('data:image/png;base64,'))

if __name__ == '__main__':
    unittest.main()
