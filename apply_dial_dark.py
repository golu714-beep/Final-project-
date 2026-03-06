import re

html_path = "index.html"
with open(html_path, "r", encoding="utf-8") as f:
    text = f.read()

# 1. Update phone screen background
text = text.replace(
    'bg-gray-50 h-full w-full rounded-[2rem] overflow-hidden relative flex flex-col',
    'bg-gradient-to-b from-gray-900 to-brand-950 h-full w-full rounded-[2rem] overflow-hidden relative flex flex-col'
)

# 2. Update phone screen text colors
text = text.replace(
    '<h3 class="text-lg font-bold text-gray-900 leading-tight">Try our agent now</h3>',
    '<h3 class="text-lg font-bold text-white leading-tight">Try our agent now</h3>'
)
text = re.sub(
    r'<span id="dial-display" class="text-3xl font-light text-gray-900([^>]*)>',
    r'<span id="dial-display" class="text-3xl font-light text-white\1>',
    text
)

# 3. Update dial buttons
text = text.replace(
    'dial-btn w-16 h-16 rounded-full bg-gray-100 hover:bg-gray-200',
    'dial-btn w-16 h-16 rounded-full bg-white/10 hover:bg-white/20'
)
text = text.replace(
    '<span class="text-2xl font-normal text-gray-900',
    '<span class="text-2xl font-normal text-white'
)
text = text.replace(
    '<span class="text-3xl font-normal text-gray-900',
    '<span class="text-3xl font-normal text-white'
)
text = text.replace(
    '<span class="text-[9px] font-bold text-gray-500',
    '<span class="text-[9px] font-bold text-gray-400'
)
text = text.replace(
    '<span class="text-[10px] font-bold text-gray-500',
    '<span class="text-[10px] font-bold text-gray-400'
)

# 4. Update top bar
text = text.replace(
    'w-full h-12 flex justify-between items-center px-6 text-xs font-semibold pt-2 text-gray-900 absolute top-0 z-20',
    'w-full h-12 flex justify-between items-center px-6 text-xs font-semibold pt-2 text-white/90 absolute top-0 z-20'
)

# 5. Delete button color
text = text.replace(
    'text-gray-400 hover:text-gray-900',
    'text-gray-400 hover:text-white'
)

with open(html_path, "w", encoding="utf-8") as f:
    f.write(text)

print("Dialpad dark theme updated successfully.")
