document.addEventListener("DOMContentLoaded", () => {
  // 1. Mobile Menu Toggle
  const mobileMenuBtn = document.getElementById("mobile-menu-btn");
  const mobileMenu = document.getElementById("mobile-menu");
  let isMenuOpen = false;

  mobileMenuBtn.addEventListener("click", () => {
    isMenuOpen = !isMenuOpen;
    if (isMenuOpen) {
      mobileMenu.classList.remove("hidden");
      mobileMenuBtn.innerHTML = '<i class="ri-close-line text-2xl"></i>';
    } else {
      mobileMenu.classList.add("hidden");
      mobileMenuBtn.innerHTML = '<i class="ri-menu-3-line text-2xl"></i>';
    }
  });

  mobileMenu.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => {
      isMenuOpen = false;
      mobileMenu.classList.add("hidden");
      mobileMenuBtn.innerHTML = '<i class="ri-menu-3-line text-2xl"></i>';
    });
  });

  // 2. Navbar Scroll Effect
  const navbar = document.getElementById("navbar");
  window.addEventListener("scroll", () => {
    if (window.scrollY > 20) {
      navbar.classList.add("shadow-md");
    } else {
      navbar.classList.remove("shadow-md");
    }
  });

  // 3. ROI Calculator Logic
  const agentsSlider = document.getElementById("agentsSlider");
  const salarySlider = document.getElementById("salarySlider");
  const agentsVal = document.getElementById("agentsVal");
  const salaryVal = document.getElementById("salaryVal");

  const monthlySavingsVal = document.getElementById("monthlySavingsVal");
  const yearlySavingsVal = document.getElementById("yearlySavingsVal");

  const AI_COST_PER_AGENT_MONTHLY = 199;

  function animateValue(obj, start, end, duration) {
    let startTimestamp = null;
    const step = (timestamp) => {
      if (!startTimestamp) startTimestamp = timestamp;
      const progress = Math.min((timestamp - startTimestamp) / duration, 1);
      const currentVal = Math.floor(progress * (end - start) + start);
      obj.textContent = "$" + currentVal.toLocaleString();
      if (progress < 1) {
        window.requestAnimationFrame(step);
      } else {
        obj.textContent = "$" + end.toLocaleString(); // ensure exact final format
      }
    };
    window.requestAnimationFrame(step);
  }

  let lastMonthlySavings = 0;
  let lastYearlySavings = 0;

  function calculateROI() {
    const numAgents = parseInt(agentsSlider.value);
    const monthlySalary = parseInt(salarySlider.value);

    const currentMonthlyCost = numAgents * monthlySalary;
    const aiMonthlyCost = numAgents * AI_COST_PER_AGENT_MONTHLY;

    let monthlySavings = currentMonthlyCost - aiMonthlyCost;
    if (monthlySavings < 0) monthlySavings = 0;

    const yearlySavings = monthlySavings * 12;

    agentsVal.textContent = numAgents;
    salaryVal.textContent = "$" + monthlySalary.toLocaleString();

    animateValue(monthlySavingsVal, lastMonthlySavings, monthlySavings, 400);
    animateValue(yearlySavingsVal, lastYearlySavings, yearlySavings, 400);

    lastMonthlySavings = monthlySavings;
    lastYearlySavings = yearlySavings;
  }

  agentsSlider.addEventListener("input", calculateROI);
  salarySlider.addEventListener("input", calculateROI);

  calculateROI();

  // 4. Voice Demo Widget functionality
  const voiceSelectors = document.querySelectorAll(".voice-selector");
  const agentNameDisplay = document.getElementById("agent-name-display");
  const toggleCallBtn = document.getElementById("toggle-call-btn");
  const phoneUi = document.getElementById("phone-ui");
  const callStatus = document.getElementById("call-status");
  const waveElements = document.querySelectorAll(".animate-wave");

  let isCallActive = true;
  let timerInterval;
  let callSeconds = 12;

  function formatTime(secs) {
    return `00:${secs.toString().padStart(2, "0")}`;
  }

  function startCallTimer() {
    clearInterval(timerInterval);
    timerInterval = setInterval(() => {
      callSeconds++;
      if (callSeconds > 59) callSeconds = 0;
      callStatus.textContent = formatTime(callSeconds);
    }, 1000);
  }
  startCallTimer();

  voiceSelectors.forEach((selector) => {
    selector.addEventListener("click", () => {
      voiceSelectors.forEach((v) => {
        v.classList.remove(
          "border-brand-500",
          "ring-2",
          "ring-brand-200",
          "shadow-lg",
        );
        const icon = v.querySelector("div:last-child i");
        if (icon) icon.className = "ri-play-fill text-xl ml-1";
      });

      selector.classList.add(
        "border-brand-500",
        "ring-2",
        "ring-brand-200",
        "shadow-lg",
      );
      const icon = selector.querySelector("div:last-child i");
      if (icon) icon.className = "ri-pause-fill text-xl ml-0";

      const newVoice = selector.getAttribute("data-voice");
      agentNameDisplay.textContent = newVoice + " AI";

      callSeconds = 0;
      callStatus.textContent = formatTime(callSeconds);
      if (isCallActive) startCallTimer();
    });
  });

  // Initial select
  if (voiceSelectors.length > 0) {
    voiceSelectors[0].classList.add(
      "border-brand-500",
      "ring-2",
      "ring-brand-200",
      "shadow-lg",
    );
    const firstIcon = voiceSelectors[0].querySelector("div:last-child i");
    if (firstIcon) firstIcon.className = "ri-pause-fill text-xl ml-0";
  }

  toggleCallBtn.addEventListener("click", () => {
    isCallActive = !isCallActive;
    const icon = toggleCallBtn.querySelector("i");

    if (!isCallActive) {
      icon.className = "ri-phone-fill";
      toggleCallBtn.classList.replace("bg-red-500", "bg-green-500");
      toggleCallBtn.classList.replace(
        "shadow-red-500/30",
        "shadow-green-500/30",
      );
      clearInterval(timerInterval);
      callStatus.textContent = "Call Ended";
      callStatus.classList.remove("text-brand-600", "animate-pulse");
      callStatus.classList.add("text-gray-500");
      waveElements.forEach((el) => (el.style.animationPlayState = "paused"));

      // disable play icons
      voiceSelectors.forEach((v) => {
        const viIcon = v.querySelector("div:last-child i");
        if (viIcon) viIcon.className = "ri-play-fill text-xl ml-1";
      });
    } else {
      icon.className = "ri-phone-fill rotate-135";
      toggleCallBtn.classList.replace("bg-green-500", "bg-red-500");
      toggleCallBtn.classList.replace(
        "shadow-green-500/30",
        "shadow-red-500/30",
      );
      callSeconds = 0;
      callStatus.textContent = formatTime(callSeconds);
      callStatus.classList.add("text-brand-600", "animate-pulse");
      callStatus.classList.remove("text-gray-500");
      waveElements.forEach((el) => (el.style.animationPlayState = "running"));
      startCallTimer();
    }
  });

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

  // 6. Interactive Dialer Logic
  const dialDisplay = document.getElementById("dial-display");
  const dialBtns = document.querySelectorAll(".dial-btn");
  const demoCallBtn = document.getElementById("demo-call-btn");
  const demoCallIcon = document.getElementById("demo-call-icon");
  
  if (dialDisplay && dialBtns.length > 0 && demoCallBtn) {
    let currentNumber = "+91";
    const MAX_DIGITS = 16;
    let isDemoCallActive = false;
    let demoCallInterval;
    let demoSeconds = 0;

    dialBtns.forEach(btn => {
      btn.addEventListener("click", () => {
        if (isDemoCallActive) return; // Prevent typing while calling
        const digit = btn.getAttribute("data-digit");
        if (digit && currentNumber.length < MAX_DIGITS) {
          // If it's just +91, we can add a space for formatting
          if (currentNumber === "+91") currentNumber += " ";
          currentNumber += digit;
          dialDisplay.textContent = currentNumber;
        }
      });
    });

    demoCallBtn.addEventListener("click", () => {
      const pulseRing = demoCallBtn.querySelector(".ui-pulse-ring");

      if (!isDemoCallActive) {
        if (!currentNumber || currentNumber === "+91" || currentNumber === "+91 ") return;
        
        isDemoCallActive = true;
        demoCallIcon.className = "ri-phone-fill rotate-135";
        demoCallBtn.classList.replace("bg-green-500", "bg-red-500");
        demoCallBtn.classList.replace("hover:bg-green-400", "hover:bg-red-400");
        demoCallBtn.classList.replace("shadow-[0_4px_24px_rgba(34,197,94,0.4)]", "shadow-[0_4px_24px_rgba(239,68,68,0.4)]");
        
        if (pulseRing) {
            pulseRing.classList.remove("opacity-0");
            pulseRing.classList.add("animate-pulse-ring", "bg-red-300");
        }

        demoSeconds = 0;
        dialDisplay.textContent = "Calling...";
        dialDisplay.classList.add("text-[#4da6ff]", "animate-pulse");

        demoCallInterval = setInterval(() => {
          demoSeconds++;
          const mins = Math.floor(demoSeconds / 60);
          const secs = demoSeconds % 60;
          dialDisplay.textContent = `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
          dialDisplay.classList.remove("animate-pulse");
        }, 1000);
      } else {
        // End Call
        isDemoCallActive = false;
        demoCallIcon.className = "ri-phone-fill";
        demoCallBtn.classList.replace("bg-red-500", "bg-green-500");
        demoCallBtn.classList.replace("hover:bg-red-400", "hover:bg-green-400");
        demoCallBtn.classList.replace("shadow-[0_4px_24px_rgba(239,68,68,0.4)]", "shadow-[0_4px_24px_rgba(34,197,94,0.4)]");
        
        if (pulseRing) {
            pulseRing.classList.add("opacity-0");
            pulseRing.classList.remove("animate-pulse-ring", "bg-red-300");
        }

        clearInterval(demoCallInterval);
        dialDisplay.textContent = currentNumber;
        dialDisplay.classList.remove("text-[#4da6ff]");
      }
    });
  }

});

// 5. Pricing Toggle Logic
function setPricing(type) {
  const btnMonthly = document.getElementById("btn-monthly");
  const btnAnnually = document.getElementById("btn-annually");
  const toggleBg = document.getElementById("toggle-bg");
  const priceDisplays = document.querySelectorAll(".price-display");

  if (type === "monthly") {
    toggleBg.style.transform = "translateX(0)";
    btnMonthly.classList.remove("text-gray-600");
    btnMonthly.classList.add("text-gray-900");
    btnAnnually.classList.remove("text-gray-900");
    btnAnnually.classList.add("text-gray-600");

    priceDisplays.forEach((el) => {
      el.textContent = el.getAttribute("data-monthly");
    });
  } else {
    toggleBg.style.transform = `translateX(128px)`; // 8rem -> 128px
    btnAnnually.classList.remove("text-gray-600");
    btnAnnually.classList.add("text-gray-900");
    btnMonthly.classList.remove("text-gray-900");
    btnMonthly.classList.add("text-gray-600");

    priceDisplays.forEach((el) => {
      el.textContent = el.getAttribute("data-annual");
    });
  }
}
