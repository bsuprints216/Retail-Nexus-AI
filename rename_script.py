import os

def replace_in_file(filepath, old_text, new_text):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    new_content = content.replace(old_text, new_text)
    if content != new_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {filepath}")

for root, dirs, files in os.walk('.'):
    if '.git' in root or 'venv' in root or '__pycache__' in root:
        continue
    for file in files:
        if file.endswith(('.py', '.html', '.md', '.txt', '.example')):
            filepath = os.path.join(root, file)
            replace_in_file(filepath, 'RetailNexus AI', 'RetailNexus AI')
            replace_in_file(filepath, 'retailnexus', 'retailnexus')

try:
    os.rename('retailnexus', 'retailnexus')
    print("Renamed retailnexus to retailnexus")
except Exception as e:
    print(f"Error renaming folder: {e}")
