const input = document.getElementById("inputText");
const STORAGE_KEY = "textCleaningUtilityRecords";

function setStatus(message) {
  document.getElementById("status").textContent = message;
  updateStats();
}
function cleanSpaces() {
  input.value = input.value.replace(/\s+/g, " ").trim();
  setStatus("Extra spaces removed");
}
function removePunctuation() {
  input.value = input.value.replace(/[!"#$%&'()*+,\-./:;<=>?@[\\\]^_`{|}~]/g, "");
  setStatus("Punctuation removed");
}
function toLowercase() {
  input.value = input.value.toLowerCase();
  setStatus("Converted to lowercase");
}
function removeDuplicates() {
  const seen = new Set();
  input.value = input.value.split(/\s+/).filter(word => {
    if (!word) return false;
    const key = word.toLowerCase();
    if (seen.has(key)) return false;
    seen.add(key);
    return true;
  }).join(" ");
  setStatus("Duplicate words removed");
}
function cleanAll() {
  input.value = input.value.replace(/\s+/g, " ").trim()
    .replace(/[!"#$%&'()*+,\-./:;<=>?@[\\\]^_`{|}~]/g, "")
    .toLowerCase();
  const seen = new Set();
  input.value = input.value.split(/\s+/).filter(word => {
    if (!word || seen.has(word)) return false;
    seen.add(word);
    return true;
  }).join(" ");
  setStatus("All cleaning operations completed");
}
function clearText() {
  input.value = "";
  document.getElementById("searchTerm").value = "";
  document.getElementById("searchResult").textContent = "Search results will appear here.";
  document.getElementById("highlightedText").textContent = "Matching words will be highlighted here.";
  setStatus("Text cleared");
}
function loadSample() {
  input.value = "  Hello   World! This is a sample text. Hello world, welcome to the TEXT cleaning utility.  ";
  setStatus("Sample text loaded");
}
function escapeHTML(text) {
  return text.replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
}
function searchText() {
  const text = input.value;
  const query = document.getElementById("searchTerm").value.trim();
  const result = document.getElementById("searchResult");
  const display = document.getElementById("highlightedText");
  if (!query) {
    result.textContent = "Please enter a word to search.";
    display.textContent = text || "No text entered yet.";
    return;
  }
  const escaped = query.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  const pattern = new RegExp("(^|[^\\w])(" + escaped + ")(?=$|[^\\w])", "gi");
  let count = 0;
  const highlighted = escapeHTML(text).replace(pattern, (match, prefix, word) => {
    count++;
    return prefix + "<mark>" + word + "</mark>";
  });
  result.textContent = count ? `"${query}" found ${count} time(s).` : `"${query}" was not found.`;
  display.innerHTML = highlighted || "No text entered yet.";
}
function updateStats() {
  const text = input.value;
  document.getElementById("wordCount").textContent = text.trim() ? text.trim().split(/\s+/).length : 0;
  document.getElementById("charCount").textContent = text.length;
  document.getElementById("charNoSpace").textContent = text.replace(/\s/g, "").length;
  document.getElementById("lineCount").textContent = text ? text.split(/\r\n|\r|\n/).length : 0;
}
function getRecords() {
  try { return JSON.parse(localStorage.getItem(STORAGE_KEY)) || []; }
  catch (error) { return []; }
}
function saveRecord() {
  const text = input.value.trim();
  if (!text) {
    alert("Please enter some text before saving a record.");
    return;
  }
  const records = getRecords();
  records.unshift({
    id: Date.now(),
    date: new Date().toLocaleString(),
    text: text,
    words: text.split(/\s+/).length
  });
  localStorage.setItem(STORAGE_KEY, JSON.stringify(records.slice(0, 50)));
  renderRecords();
  setStatus("Record saved in this browser");
  alert("Your text record has been saved.");
}
function renderRecords() {
  const body = document.getElementById("recordsBody");
  const records = getRecords();
  body.innerHTML = "";
  if (!records.length) {
    body.innerHTML = '<tr><td colspan="4" class="empty">No saved records yet.</td></tr>';
    return;
  }
  records.forEach(record => {
    const row = document.createElement("tr");
    const dateCell = document.createElement("td");
    dateCell.textContent = record.date;
    const textCell = document.createElement("td");
    textCell.textContent = record.text.length > 65 ? record.text.slice(0, 65) + "..." : record.text;
    const wordsCell = document.createElement("td");
    wordsCell.textContent = record.words;
    const actionCell = document.createElement("td");
    const viewButton = document.createElement("button");
    viewButton.textContent = "View";
    viewButton.onclick = () => {
      input.value = record.text;
      updateStats();
      setStatus("Saved record loaded");
      window.scrollTo({top: 0, behavior: "smooth"});
    };
    const deleteButton = document.createElement("button");
    deleteButton.textContent = "Delete";
    deleteButton.className = "danger";
    deleteButton.onclick = () => {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(getRecords().filter(item => item.id !== record.id)));
      renderRecords();
    };
    actionCell.append(viewButton, document.createTextNode(" "), deleteButton);
    row.append(dateCell, textCell, wordsCell, actionCell);
    body.appendChild(row);
  });
}
function clearRecords() {
  if (confirm("Delete all saved records from this browser?")) {
    localStorage.removeItem(STORAGE_KEY);
    renderRecords();
    setStatus("All saved records deleted");
  }
}
input.addEventListener("input", updateStats);
updateStats();
renderRecords();
