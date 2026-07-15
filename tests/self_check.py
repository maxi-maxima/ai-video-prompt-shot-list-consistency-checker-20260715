import subprocess, sys
p=subprocess.run([sys.executable,'src/ai_video_prompt_shot_list_consistency_checker.py','examples/shotlist.md'], text=True, capture_output=True)
assert p.returncode==1 and 'duration over' in p.stdout
print('self-check passed')
