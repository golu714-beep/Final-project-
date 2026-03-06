def cleanup_styles_css():
    with open('styles.css', 'r', encoding='utf-8') as f:
        content = f.read()
        
    keyword = "/* --- Migrated Header CSS --- */"
    idx = content.find(keyword)
    
    if idx != -1:
        new_content = content[idx:]
        with open('styles.css', 'w', encoding='utf-8') as f:
            f.write(new_content)
        print("styles.css cleaned!")
    else:
        print("Keyword not found in styles.css.")

cleanup_styles_css()
