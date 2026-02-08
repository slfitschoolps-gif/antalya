(() => {
  const tbody = document.querySelector("#sale-items");
  const template = document.querySelector("#sale-row-template");
  const addButton = document.querySelector("[data-add-item]");
  const totalEl = document.querySelector("[data-sale-total]");

  if (!tbody || !template || !addButton) {
    return;
  }

  const parseNumber = (value) => {
    if (!value) return 0;
    const normalized = value.replace(",", ".");
    const parsed = parseFloat(normalized);
    return Number.isFinite(parsed) ? parsed : 0;
  };

  const formatNumber = (value) => value.toFixed(2);

  const updateTotals = () => {
    let total = 0;
    tbody.querySelectorAll("tr").forEach((row) => {
      const qty = parseNumber(row.querySelector("input[name='qty']")?.value);
      const price = parseNumber(row.querySelector("input[name='price']")?.value);
      const lineTotal = qty * price;
      const lineEl = row.querySelector("[data-line-total]");
      if (lineEl) {
        lineEl.textContent = formatNumber(lineTotal);
      }
      total += lineTotal;
    });
    if (totalEl) {
      totalEl.textContent = formatNumber(total);
    }
  };

  const setPriceFromOption = (select) => {
    const option = select.selectedOptions[0];
    if (!option) return;
    const row = select.closest("tr");
    if (!row) return;
    const priceInput = row.querySelector("input[name='price']");
    if (!priceInput) return;
    if (parseNumber(priceInput.value) > 0) return;
    const price = option.dataset.price;
    if (price) {
      priceInput.value = price;
    }
  };

  addButton.addEventListener("click", () => {
    const clone = template.content.firstElementChild.cloneNode(true);
    tbody.appendChild(clone);
    updateTotals();
  });

  tbody.addEventListener("click", (event) => {
    if (event.target.matches("[data-remove-item]")) {
      const row = event.target.closest("tr");
      if (row) {
        row.remove();
        updateTotals();
      }
    }
  });

  tbody.addEventListener("change", (event) => {
    if (event.target.matches("select[name='product_id']")) {
      setPriceFromOption(event.target);
    }
    updateTotals();
  });

  tbody.addEventListener("input", updateTotals);

  updateTotals();
})();
