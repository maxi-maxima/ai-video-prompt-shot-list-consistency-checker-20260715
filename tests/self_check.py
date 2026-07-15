import pathlib, subprocess, sys
p=subprocess.run([sys.executable,'src/ai_video_prompt_shot_list_consistency_checker.py','examples/shotlist.md'], text=True, capture_output=True)
assert p.returncode==1 and 'duration over' in p.stdout
ci=pathlib.Path('.github/workflows/ci.yml').read_text(encoding='utf-8')
assert 'python tests/self_check.py' in ci and 'py_compile' in ci
print('self-check passed')
