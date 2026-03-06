import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

phone_content_start = content.find("<!-- Phone Content -->")
call_button_end = content.find("<!-- Voice Demos Floating Card -->")

new_phone_content = """<!-- Phone Content -->
            <div class="mt-10 text-center flex flex-col items-center w-full">
              <div
                class="bg-blue-900/40 border border-blue-800 text-[#4da6ff] text-[9px] font-extrabold uppercase tracking-[0.2em] flex items-center gap-1.5 justify-center py-1.5 px-3.5 rounded-full mb-4 shadow-[0_0_15px_rgba(77,166,255,0.15)]"
              >
                <span class="text-xs">✦</span>
                LIVE DEMO
              </div>
              <h2 class="font-bold text-lg leading-tight mb-1">
                Try our agent now
              </h2>
              <p class="text-gray-400 text-xs font-medium mb-3">
                Dial your number below
              </p>

              <!-- Phone Number Input -->
              <div id="dial-display" class="text-[34px] font-light tracking-wide text-white mb-6 h-[46px] flex items-center justify-center transition-all">
                +91
              </div>

              <!-- Keypad -->
              <div class="grid grid-cols-3 gap-x-8 gap-y-5 w-full px-8 pointer-events-auto">
                <div class="dial-btn flex flex-col items-center justify-center w-[72px] h-[72px] rounded-full bg-white/5 hover:bg-white/10 active:bg-white/20 transition cursor-pointer" data-digit="1">
                  <span class="text-3xl font-light pointer-events-none">1</span>
                  <span class="text-[9px] text-gray-500 font-semibold tracking-widest invisible">ABC</span>
                </div>
                <div class="dial-btn flex flex-col items-center justify-center w-[72px] h-[72px] rounded-full bg-white/5 hover:bg-white/10 active:bg-white/20 transition cursor-pointer" data-digit="2">
                  <span class="text-3xl font-light pointer-events-none">2</span>
                  <span class="text-[8px] text-gray-400 font-semibold tracking-widest uppercase pointer-events-none">abc</span>
                </div>
                <div class="dial-btn flex flex-col items-center justify-center w-[72px] h-[72px] rounded-full bg-white/5 hover:bg-white/10 active:bg-white/20 transition cursor-pointer" data-digit="3">
                  <span class="text-3xl font-light pointer-events-none">3</span>
                  <span class="text-[8px] text-gray-400 font-semibold tracking-widest uppercase pointer-events-none">def</span>
                </div>
                <div class="dial-btn flex flex-col items-center justify-center w-[72px] h-[72px] rounded-full bg-white/5 hover:bg-white/10 active:bg-white/20 transition cursor-pointer" data-digit="4">
                  <span class="text-3xl font-light pointer-events-none">4</span>
                  <span class="text-[8px] text-gray-400 font-semibold tracking-widest uppercase pointer-events-none">ghi</span>
                </div>
                <div class="dial-btn flex flex-col items-center justify-center w-[72px] h-[72px] rounded-full bg-white/5 hover:bg-white/10 active:bg-white/20 transition cursor-pointer" data-digit="5">
                  <span class="text-3xl font-light pointer-events-none">5</span>
                  <span class="text-[8px] text-gray-400 font-semibold tracking-widest uppercase pointer-events-none">jkl</span>
                </div>
                <div class="dial-btn flex flex-col items-center justify-center w-[72px] h-[72px] rounded-full bg-white/5 hover:bg-white/10 active:bg-white/20 transition cursor-pointer" data-digit="6">
                  <span class="text-3xl font-light pointer-events-none">6</span>
                  <span class="text-[8px] text-gray-400 font-semibold tracking-widest uppercase pointer-events-none">mno</span>
                </div>
                <div class="dial-btn flex flex-col items-center justify-center w-[72px] h-[72px] rounded-full bg-white/5 hover:bg-white/10 active:bg-white/20 transition cursor-pointer" data-digit="7">
                  <span class="text-3xl font-light pointer-events-none">7</span>
                  <span class="text-[8px] text-gray-400 font-semibold tracking-widest uppercase pointer-events-none">pqrs</span>
                </div>
                <div class="dial-btn flex flex-col items-center justify-center w-[72px] h-[72px] rounded-full bg-white/5 hover:bg-white/10 active:bg-white/20 transition cursor-pointer" data-digit="8">
                  <span class="text-3xl font-light pointer-events-none">8</span>
                  <span class="text-[8px] text-gray-400 font-semibold tracking-widest uppercase pointer-events-none">tuv</span>
                </div>
                <div class="dial-btn flex flex-col items-center justify-center w-[72px] h-[72px] rounded-full bg-white/5 hover:bg-white/10 active:bg-white/20 transition cursor-pointer" data-digit="9">
                  <span class="text-3xl font-light pointer-events-none">9</span>
                  <span class="text-[8px] text-gray-400 font-semibold tracking-widest uppercase pointer-events-none">wxyz</span>
                </div>
                <div class="dial-btn flex flex-col items-center justify-center w-[72px] h-[72px] rounded-full bg-white/5 hover:bg-white/10 active:bg-white/20 transition cursor-pointer pt-3" data-digit="*">
                  <span class="text-4xl font-light text-gray-300 pointer-events-none">*</span>
                </div>
                <div class="dial-btn flex flex-col items-center justify-center w-[72px] h-[72px] rounded-full bg-white/5 hover:bg-white/10 active:bg-white/20 transition cursor-pointer" data-digit="0">
                  <span class="text-3xl font-light pointer-events-none">0</span>
                  <span class="text-[12px] text-gray-400 font-semibold tracking-widest uppercase pointer-events-none">+</span>
                </div>
                <div class="dial-btn flex flex-col items-center justify-center w-[72px] h-[72px] rounded-full bg-white/5 hover:bg-white/10 active:bg-white/20 transition cursor-pointer pt-1" data-digit="#">
                  <span class="text-3xl font-light text-gray-300 pointer-events-none">#</span>
                </div>
              </div>

              <!-- Call Button -->
              <div class="mt-8 flex justify-center w-full pb-6 z-30 pointer-events-auto">
                <div id="demo-call-btn" class="w-[72px] h-[72px] bg-green-500 hover:bg-green-400 hover:scale-105 active:scale-95 transition-all rounded-full flex items-center justify-center text-white text-[32px] shadow-[0_4px_24px_rgba(34,197,94,0.4)] cursor-pointer relative overflow-hidden">
                  <i id="demo-call-icon" class="ri-phone-fill pointer-events-none relative z-10 transition-transform"></i>
                  <!-- Pulse effect element -->
                  <div class="absolute inset-0 bg-green-300 rounded-full opacity-0 ui-pulse-ring pointer-events-none"></div>
                </div>
              </div>
            </div>
          </div>

          """

content = content[:phone_content_start] + new_phone_content + content[call_button_end:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)
print("Updated successfully")
