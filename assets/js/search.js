(() => {
  const search = document.querySelector("[data-search]");
  if (!search) return;

  const input = search.querySelector("input");
  const results = search.querySelector(".search-results");
  let indexPromise;

  function closeResults() {
    results.hidden = true;
    input.setAttribute("aria-expanded", "false");
  }

  async function searchPages() {
    const query = input.value.trim().toLowerCase();
    if (!query) {
      closeResults();
      return;
    }

    results.hidden = false;
    input.setAttribute("aria-expanded", "true");
    results.textContent = "Searching...";
    try {
      if (!indexPromise) {
        indexPromise = fetch(search.dataset.index).then((response) => {
          if (!response.ok) throw new Error("Search index unavailable");
          return response.json();
        }).catch((error) => {
          indexPromise = undefined;
          throw error;
        });
      }
      const pages = await indexPromise;
      if (query !== input.value.trim().toLowerCase()) return;
      const terms = query.split(/\s+/);
      const matches = pages.map((page) => {
        const title = page.title.toLowerCase();
        const content = page.content.toLowerCase();
        if (!terms.every((term) => title.includes(term) || content.includes(term))) return null;
        return { page, score: terms.reduce((score, term) => score + (title.includes(term) ? 2 : 0), 0) };
      }).filter(Boolean).sort((a, b) => b.score - a.score).slice(0, 7);
      results.replaceChildren();
      if (!matches.length) {
        results.textContent = "No results found. Try another search.";
        return;
      }
      for (const { page } of matches) {
        const link = document.createElement("a");
        link.href = page.url;
        const title = document.createElement("strong");
        title.textContent = page.title;
        const section = document.createElement("span");
        section.textContent = page.section;
        link.append(title, section);
        results.append(link);
      }
    } catch (error) {
      if (query !== input.value.trim().toLowerCase()) return;
      results.textContent = "Search is unavailable. Please try again.";
      console.error("Could not load the search index:", error);
    }
  }

  input.addEventListener("input", searchPages);
  input.addEventListener("focus", () => { if (input.value.trim()) searchPages(); });
  document.addEventListener("click", (event) => { if (!search.contains(event.target)) closeResults(); });
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
      closeResults();
      input.blur();
    } else if (event.key === "/" && !event.ctrlKey && !event.metaKey && !event.altKey &&
      !/^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName) && !document.activeElement.isContentEditable) {
      event.preventDefault();
      input.focus();
    }
  });
})();
