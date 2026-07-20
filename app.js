let notes = [];

const searchInput = document.getElementById('searchInput');
const resultsContainer = document.getElementById('results');

function renderResults(items) {
  resultsContainer.innerHTML = '';

  if (!items.length) {
    resultsContainer.innerHTML = '<div class="empty">No matching notes found.</div>';
    return;
  }

  const fragment = document.createDocumentFragment();

  items.forEach((item) => {
    const card = document.createElement('article');
    card.className = 'result-card';

    const title = document.createElement('div');
    title.className = 'result-title';
    title.textContent = item.topic;

    const meta = document.createElement('div');
    meta.className = 'result-meta';
    meta.textContent = `${item.date} • ${item.file}`;

    const code = document.createElement('pre');
    code.className = 'result-code';
    code.textContent = item.code;

    card.appendChild(title);
    card.appendChild(meta);
    card.appendChild(code);
    fragment.appendChild(card);
  });

  resultsContainer.appendChild(fragment);
}

function filterNotes(query) {
  const cleanQuery = query.trim().toLowerCase();
  if (!cleanQuery) {
    return notes;
  }

  return notes.filter((item) => {
    const haystack = `${item.topic} ${item.date} ${item.file} ${item.folder} ${item.code}`.toLowerCase();
    return haystack.includes(cleanQuery);
  });
}

async function loadNotes() {
  try {
    const response = await fetch('./data/notes_index.json');
    if (!response.ok) throw new Error('Failed to load notes');
    notes = await response.json();
    renderResults(notes);
  } catch (error) {
    resultsContainer.innerHTML = '<div class="empty">Unable to load notes right now.</div>';
    console.error(error);
  }
}

searchInput.addEventListener('input', (event) => {
  const query = event.target.value;
  renderResults(filterNotes(query));
});

loadNotes();
