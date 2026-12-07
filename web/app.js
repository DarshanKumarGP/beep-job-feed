const filters = document.querySelector('#filters');
const query = document.querySelector('#query');
const city = document.querySelector('#city');
const clear = document.querySelector('#clear');
const status = document.querySelector('#status');
const list = document.querySelector('#jobs');
const more = document.querySelector('#more');
const template = document.querySelector('#job-card');

const pageSize = 12;
const dateFormat = new Intl.DateTimeFormat('en-IN', {
  day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC',
});
let jobs = [];
let matches = [];
let shown = 0;

function appendJobs() {
  const cards = document.createDocumentFragment();
  for (const job of matches.slice(shown, shown + pageSize)) {
    const card = template.content.cloneNode(true);
    card.querySelector('.title').textContent = job.title;
    card.querySelector('.company').textContent = job.company;
    card.querySelector('.location').textContent = job.city;
    card.querySelector('.experience').textContent = job.experience;
    const date = card.querySelector('.date');
    date.dateTime = job.posted_on;
    date.textContent = `Posted ${dateFormat.format(new Date(job.posted_on))}`;
    cards.append(card);
  }
  list.append(cards);
  shown = list.childElementCount;
  const count = matches.length;
  status.textContent = count
    ? `Showing ${shown} of ${count} ${count === 1 ? 'role' : 'roles'} · Newest first`
    : 'No matching roles. Try another title or city.';
  more.hidden = shown >= count;
}

function applyFilters() {
  const role = query.value.trim().toLowerCase();
  matches = jobs.filter(job =>
    (!city.value || job.city === city.value) && job.title.toLowerCase().includes(role)
  );
  list.replaceChildren();
  shown = 0;
  appendJobs();
}

filters.addEventListener('submit', event => event.preventDefault());
filters.addEventListener('reset', event => {
  event.preventDefault();
  query.value = '';
  city.value = '';
  applyFilters();
});
query.addEventListener('input', applyFilters);
city.addEventListener('change', applyFilters);
more.addEventListener('click', () => {
  const firstNewCard = shown;
  appendJobs();
  const nextTitle = list.children[firstNewCard]?.querySelector('h3');
  if (nextTitle) {
    nextTitle.tabIndex = -1;
    nextTitle.focus();
  }
});

try {
  const response = await fetch(new URL('jobs.json', import.meta.url));
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  jobs = await response.json();
  const cities = [...new Set(jobs.map(job => job.city))].sort((a, b) => a.localeCompare(b));
  for (const name of cities) city.add(new Option(name, name));
  query.disabled = city.disabled = clear.disabled = false;
  applyFilters();
} catch (error) {
  console.error('Could not load the job feed', error);
  status.textContent = 'Could not load jobs. Refresh the page to try again.';
}
