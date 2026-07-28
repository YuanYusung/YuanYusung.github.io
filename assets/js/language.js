(() => {
  const getStoredValue = (key) => {
    try {
      return localStorage.getItem(key);
    } catch (error) {
      return null;
    }
  };

  const setStoredValue = (key, value) => {
    try {
      localStorage.setItem(key, value);
    } catch (error) {
      // The control still works for the current page when local storage is unavailable.
    }
  };

  const setTheme = (theme, persist = false) => {
    const normalizedTheme = theme === "dark" ? "dark" : "light";
    const icon = document.querySelector("#theme-icon");
    if (normalizedTheme === "dark") {
      document.documentElement.dataset.theme = "dark";
      icon?.classList.remove("fa-sun");
      icon?.classList.add("fa-moon");
    } else {
      delete document.documentElement.dataset.theme;
      icon?.classList.remove("fa-moon");
      icon?.classList.add("fa-sun");
    }
    if (persist) setStoredValue("theme", normalizedTheme);
  };

  const initializeThemeToggle = () => {
    const savedTheme = getStoredValue("theme");
    const initialTheme = savedTheme === "dark" || savedTheme === "light"
      ? savedTheme
      : window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
    setTheme(initialTheme);

    const toggle = document.querySelector("#theme-toggle a");
    if (toggle) {
      toggle.addEventListener("click", (event) => {
        event.preventDefault();
        setTheme(document.documentElement.dataset.theme === "dark" ? "light" : "dark", true);
      });
    }
  };

  const getLanguage = () => document.documentElement.dataset.language === "zh" ? "zh" : "en";

  const updateToggle = (language) => {
    const toggle = document.querySelector("#language-toggle a");
    if (!toggle) return;

    const isChinese = language === "zh";
    toggle.setAttribute("aria-pressed", String(isChinese));
    toggle.setAttribute("aria-label", isChinese ? "Switch to English" : "切换至中文");
    toggle.setAttribute("title", isChinese ? "Switch to English" : "切换至中文");
  };

  const updateTitle = (language) => {
    const pageTitle = document.querySelector(`.page__title .i18n-${language}`);
    if (pageTitle) {
      document.title = `${pageTitle.textContent.trim()} - Yuan Yusong（袁宇嵩）`;
    }
  };

  const setLanguage = (language, persist = true) => {
    const normalizedLanguage = language === "zh" ? "zh" : "en";
    document.documentElement.dataset.language = normalizedLanguage;
    document.documentElement.lang = normalizedLanguage === "zh" ? "zh-CN" : "en";

    if (persist) {
      try {
        localStorage.setItem("site-language", normalizedLanguage);
      } catch (error) {
        // Language switching still works when local storage is unavailable.
      }
    }

    updateToggle(normalizedLanguage);
    updateTitle(normalizedLanguage);
  };

  const initializeLanguageToggle = () => {
    initializeThemeToggle();
    setLanguage(getLanguage(), false);
    const toggle = document.querySelector("#language-toggle a");
    if (toggle) {
      toggle.addEventListener("click", (event) => {
        event.preventDefault();
        setLanguage(getLanguage() === "zh" ? "en" : "zh");
      });
    }
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initializeLanguageToggle, { once: true });
  } else {
    initializeLanguageToggle();
  }
})();
