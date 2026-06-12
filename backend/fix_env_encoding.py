from pathlib import Path
p = Path('.env')
text = p.read_bytes().decode('utf-16')
p.write_text(text, encoding='utf-8')
print('converted', p, 'size', p.stat().st_size)
