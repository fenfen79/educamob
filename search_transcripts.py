import glob
import json
import re

paths = glob.glob(r'C:\Users\nepov\.gemini\antigravity\brain\*\.system_generated\logs\transcript.jsonl')
found = False

for path in paths:
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            if 'package.json' in line and ('write_to_file' in line or 'run_command' in line or 'npm install' in line or 'npm run build' in line):
                try:
                    data = json.loads(line)
                    content = data.get('content', '')
                    if 'mobme' in content.lower() or 'educamob' in content.lower() or 'next' in content.lower():
                        print(f"Found in {path}: {content[:300]}")
                        found = True
                        break
                except:
                    pass
            elif 'npx create-next-app' in line:
                print(f"Found create-next-app in {path}")
                found = True
                break
    if found:
        pass

if not found:
    print("No clues found in transcript logs.")
