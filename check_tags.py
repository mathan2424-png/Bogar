import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

def count_tags(tag_name):
    opening = len(re.findall(f'<{tag_name}[\\s>]', content, re.IGNORECASE))
    closing = len(re.findall(f'</{tag_name}>', content, re.IGNORECASE))
    return opening, closing

tags_to_check = ['html', 'head', 'body', 'header', 'footer', 'div', 'section', 'ul', 'li', 'a', 'p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'span', 'i', 'button']

for tag in tags_to_check:
    o, c = count_tags(tag)
    if o != c:
        print(f"!!! {tag:10} | Open: {o:4} | Close: {c:4} | DIFF: {o-c}")
    else:
        print(f"    {tag:10} | Open: {o:4} | Close: {c:4} | OK")
