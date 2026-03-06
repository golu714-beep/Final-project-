import re

def cleanup_index_html():
    with open('index.html', 'r', encoding='utf-8') as f:
        html = f.read()

    # 1. Replace fonts
    old_fonts = """<link
      href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Outfit:wght@500;700;800&display=swap"
      rel="stylesheet"
    />"""
    new_fonts = """<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300..700&family=Quicksand:wght@300..700&display=swap" rel="stylesheet" />"""
    if old_fonts in html:
        html = html.replace(old_fonts, new_fonts)
    else:
        # Just to be safe, regex replace any google fonts links
        html = re.sub(r'<link[^>]*fonts\.googleapis\.com[^>]*>', new_fonts, html)

    # 2. Remove tailwind.config
    html = re.sub(r'<script>\s*tailwind\.config.*?</script>', '', html, flags=re.DOTALL)

    # 3. Remove old <style> block from <head>
    # It starts after the <script> block and ends before </head>
    html = re.sub(r'<style>.*?</style>', '', html, flags=re.DOTALL)

    # 4. Strip classes from <body> tag
    html = re.sub(r'<body[^>]*>', '<body>', html)

    # 5. The reference repo uses <link rel="stylesheet" href="styles.css" /> in head maybe?
    # Oh wait, we didn't see <link rel="stylesheet" href="styles.css"> in the head snippet in my earlier view!! 
    # Let me check if styles.css is linked.
    if '<link rel="stylesheet" href="styles.css"' not in html:
        html = html.replace('</head>', '    <link rel="stylesheet" href="styles.css" />\n  </head>')

    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)
        
    print("Files cleaned up!")

cleanup_index_html()
