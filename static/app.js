const $ = (id) => document.getElementById(id);
const article = $("article"), checkBtn = $("check"), clearBtn = $("clear");
const errorEl = $("error"), resultEl = $("result"), stamp = $("stamp");

const wordCount = (t) => (t.trim() ? t.trim().split(/\s+/).length : 0);
article.addEventListener("input", () => {
  $("count").textContent = `${wordCount(article.value)} words`;
});

clearBtn.addEventListener("click", () => {
  article.value = "";
  $("count").textContent = "0 words";
  errorEl.hidden = true;
  resultEl.hidden = true;
  article.focus();
});

checkBtn.addEventListener("click", async () => {
  errorEl.hidden = true;
  checkBtn.disabled = true;
  checkBtn.textContent = "Checking…";
  try {
    const res = await fetch("/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text: article.value }),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "Something went wrong. Try again.");
    showResult(data);
  } catch (e) {
    resultEl.hidden = true;
    errorEl.textContent = e.message;
    errorEl.hidden = false;
  } finally {
    checkBtn.disabled = false;
    checkBtn.textContent = "Check article";
  }
});

function showResult(d) {
  const real = d.label === "real";
  resultEl.hidden = false;
  stamp.className = "stamp " + d.label;
  stamp.innerHTML = real ? "LIKELY<br>REAL" : "LIKELY<br>FAKE";
  void stamp.offsetWidth;
  stamp.classList.add("land");
  $("confidence-text").textContent = `${d.confidence}% confident it reads like ${real ? "real" : "fake"} news`;
  const fill = $("meter-fill");
  fill.className = real ? "" : "fake";
  fill.style.width = d.confidence + "%";
  const list = $("drivers");
  list.innerHTML = "";
  d.drivers.forEach((w) => {
    const li = document.createElement("li");
    li.textContent = w;
    list.appendChild(li);
  });
  resultEl.scrollIntoView({ behavior: "smooth", block: "nearest" });
}
