import re
import os

html_path = "index.html"
with open(html_path, "r", encoding="utf-8") as f:
    text = f.read()

text = text.replace("tailwind.config = {\n        theme: {", "tailwind.config = {\n        darkMode: 'class',\n        theme: {")

cta_block = """<!-- CTA -->
          <div class="hidden md:flex items-center">"""
new_cta_block = """<!-- CTA -->
          <div class="hidden md:flex items-center gap-4">
            <button id="theme-toggle" class="text-gray-600 hover:text-gray-900 dark:text-gray-300 dark:hover:text-white transition-colors">
              <i class="ri-moon-line text-xl dark:hidden"></i>
              <i class="ri-sun-line text-xl hidden dark:block text-brand-400"></i>
            </button>"""
text = text.replace(cta_block, new_cta_block)

m = re.search(r'<!-- ROI Calculator Section -->\s*<section.*?id="roi".*?</section>', text, flags=re.DOTALL)
if m:
    roi_text = m.group(0)
    text = text.replace(roi_text, "")
    text = text.replace("<!-- Footer -->", roi_text + "\n\n    <!-- Footer -->")

with open(html_path, "w", encoding="utf-8") as f:
    f.write(text)

js_path = "script.js"
with open(js_path, "r", encoding="utf-8") as f:
    js = f.read()

toggle_js = """
  // Theme Toggle
  const themeToggleBtn = document.getElementById("theme-toggle");
  const currentTheme = localStorage.getItem("theme");
  if (currentTheme === "dark") document.documentElement.classList.add("dark");
  
  if (themeToggleBtn) {
    themeToggleBtn.addEventListener("click", () => {
      document.documentElement.classList.toggle("dark");
      localStorage.setItem("theme", document.documentElement.classList.contains("dark") ? "dark" : "light");
    });
  }
"""
if "Theme Toggle" not in js:
    js = js.replace("});\n\n// 5. Pricing Toggle Logic", toggle_js + "\n});\n\n// 5. Pricing Toggle Logic")
    with open(js_path, "w", encoding="utf-8") as f:
        f.write(js)

print("Updates applied successfully.")
