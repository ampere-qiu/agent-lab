"""Assemble the bilingual lessons from a fresh starter; never call a live model."""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import ast
import os
import re
import shlex
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

def run(directory, args, success=True):
    result = subprocess.run([sys.executable, *args], cwd=directory, text=True, capture_output=True,
                            env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1'})
    if success and result.returncode:
        raise RuntimeError(result.stdout + result.stderr)
    return result

def main():
    for language in ('docs', 'docs-ja'):
        with TemporaryDirectory(prefix='week06-evaluation-') as temp:
            destination = Path(temp) / 'week06-exercises'
            with ZipFile(ROOT / 'docs/downloads/week06-starter.zip') as archive:
                for name in archive.namelist():
                    relative = Path(name).relative_to('week06-exercises')
                    assert '..' not in relative.parts
                    target = destination / relative
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(archive.read(name))
            for page, filename in (('week-6-first-graph.md','my_hello_graph.py'), ('week-6-email-graph.md','my_email_graph.py'), ('week-6-tool-agent.md','my_document_graph.py')):
                text = (ROOT / language / page).read_text()
                if 'first-graph' in page:
                    blocks = re.findall(r'^```python[^\n]*\n(.*?)^```', text.split('{ #modify }')[0], re.M | re.S)
                    code = '\n'.join(blocks)
                    (destination / filename).write_text(code)
                    run(destination, [filename])
                    program = destination / filename
                    program.write_text(code.replace('    builder.add_edge("greet", "finish")', ''))
                    shortened = run(destination, [filename]).stdout
                    assert 'PATH: greet' in shortened and 'Alfred is ready.' not in shortened
                    program.write_text(code.replace('builder.add_node("finish", finish)', 'builder.add_node("finsih", finish)'))
                    failed = run(destination, [filename], success=False)
                    assert failed.returncode and 'unknown node' in failed.stderr
                    program.write_text(code.replace(', "visited": []', ''))
                    failed = run(destination, [filename], success=False)
                    assert failed.returncode and "KeyError: 'visited'" in failed.stderr
                    program.write_text(code)
                    continue
                # Check each construction prefix before executing its next checkpoint.
                events = re.findall(r'^```(python title="'+re.escape(filename)+r' — block \d+ of \d+"|bash)\n(.*?)^```', text.split('## Optional live model:')[0] if language == 'docs' else text.split('## 任意の実モデル：')[0], re.M | re.S)
                code = ''
                for kind, body in events:
                    if kind.startswith('python'):
                        code += body + '\n'
                        ast.parse(code)
                        (destination / filename).write_text(code)
                    elif 'check_my_' not in body:
                        for command in body.strip().splitlines():
                            args = shlex.split(command)
                            assert args.pop(0) == 'python'
                            run(destination, args)
                # Extract separate optional files and baseline checkers without executing live main.
                for name in (('my_email_groq.py','check_my_email.py') if 'email' in page else ('my_document_groq.py','check_my_tools.py')):
                    blocks = re.findall(r'^```python title="'+re.escape(name)+r'(?: — block \d+ of \d+)?"\n(.*?)^```', text, re.M | re.S)
                    assert blocks, name
                    full = '\n'.join(blocks)
                    ast.parse(full)
                    (destination / name).write_text(full)
            email_text = (ROOT / language / 'week-6-email-graph.md').read_text()
            solution = re.search(r'^    ```python title="my_urgent_graph.py"\n(.*?)^    ```', email_text, re.M | re.S)[1]
            solution = '\n'.join(line[4:] if line.startswith('    ') else line for line in solution.splitlines())
            (destination / 'my_urgent_graph.py').write_text(solution)
            urgent_output = run(destination, ['my_urgent_graph.py']).stdout
            assert 'urgent read_email -> classify_email -> handle_urgent -> draft_response -> notify_mr_wayne' in urgent_output
            assert 'spam read_email -> classify_email -> handle_spam' in urgent_output
            shutil.copytree(ROOT / 'week06-tests', destination / 'tests')
            run(destination, ['-m','unittest','discover','-s','tests','-v'])
            for name in ('check_my_email.py','check_my_tools.py'):
                run(destination,[name])
            # Both suggested arithmetic edits must fail the baseline value assertions.
            p = destination / 'my_document_graph.py';original=p.read_text()
            for b, expected in ((4.0,'25.0'),(0.0,'ERROR: cannot divide by zero')):
                changed=original.replace('"a": 6790.0, "b": 5.0',f'"a": 100.0, "b": {b}')
                changed=changed.replace('divide 6790 by 5.',f'divide 100 by {int(b)}.')
                p.write_text(changed)
                assert expected in run(destination,['my_document_graph.py']).stdout
                check=run(destination,['check_my_tools.py'],success=False)
                assert check.returncode != 0 and 'AssertionError' in check.stderr
            p.write_text(original)
            # A wrong route label should expose exception type, file and line.
            p=destination/'my_email_graph.py';s=p.read_text()
            p.write_text(s.replace('return "spam" if state["is_spam"] else "legitimate"','return "request"'))
            failed=run(destination,['my_email_graph.py'],success=False)
            assert failed.returncode and 'Traceback' in failed.stderr and "KeyError: 'request'" in failed.stderr and 'my_email_graph.py' in failed.stderr
            p.write_text(s)
            print(language + ': PASS — incremental checkpoints, baseline values, error locations, failure edits and mocked live adapters')

if __name__ == '__main__':
    main()
