(() => {
    const currentPath = window.location.pathname;
    // Detect language from URL
    const lang = currentPath.startsWith("/ar/") ? "ar" : "tr";

    // Apply RTL class if Arabic
    if (lang === "ar") {
        document.documentElement.dir = "rtl";
        document.documentElement.lang = "ar";
        document.body.classList.add("is-rtl");
    } else {
        document.documentElement.dir = "ltr";
        document.documentElement.lang = "tr";
        document.body.classList.remove("is-rtl");
    }

    // Load Translations
    const loadTranslations = async () => {
        try {
            const response = await fetch(`/i18n/${lang}.json`);
            if (!response.ok) throw new Error("Translation file not found");
            const translations = await response.json();
            applyTranslations(translations);
        } catch (error) {
            console.error("Failed to load translations:", error);
        }
    };

    const applyTranslations = (translations) => {
        document.querySelectorAll("[data-i18n]").forEach((element) => {
            const key = element.getAttribute("data-i18n");
            if (translations[key]) {
                element.textContent = translations[key];
            }
        });

        // Handle attributes like placeholders or alt text
        document.querySelectorAll("[data-i18n-placeholder]").forEach((element) => {
            const key = element.getAttribute("data-i18n-placeholder");
            if (translations[key]) {
                element.setAttribute("placeholder", translations[key]);
            }
        });
    };

    // Language Switcher Logic
    const setupLanguageSwitcher = () => {
        const switchers = document.querySelectorAll("[data-switch-to]");

        switchers.forEach(switcher => {
            switcher.addEventListener("click", (e) => {
                e.preventDefault();
                const targetLang = switcher.getAttribute("data-switch-to");
                if (!targetLang) return;

                // Allow generic switching logic if we add more langs later, 
                // but for now it just swaps the current lang segment
                const pathSegments = currentPath.split("/").filter(Boolean);
                if (pathSegments.length > 0 && (pathSegments[0] === "tr" || pathSegments[0] === "ar")) {
                    pathSegments[0] = targetLang;
                    const newPath = "/" + pathSegments.join("/");
                    window.location.href = newPath;
                } else {
                    // Fallback for root or weird paths
                    window.location.href = `/${targetLang}/index.html`;
                }
            });
        });
    };

    // Initial load
    loadTranslations();
    setupLanguageSwitcher();
})();
