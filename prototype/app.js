const RESOURCES = [
  {
    id: 1,
    title: "Introduction to Algorithms",
    author: "T. Cormen • QA76.6",
    category: "Textbooks",
    reserve: true,
    status: "Available",
    coverBg: "#EEF2FF",
    summary: "Comprehensive textbook on data structures, graph algorithms, and dynamic programming.",
  },
  {
    id: 2,
    title: "Designing Data-Intensive Apps",
    author: "M. Kleppmann • QA76.9",
    category: "Textbooks",
    reserve: true,
    status: "Available",
    coverBg: "#E0E7FF",
    summary: "Principles of reliable, scalable, and maintainable distributed data systems.",
  },
  {
    id: 3,
    title: "Pattern Recognition & ML",
    author: "C. Bishop • Q327.B5",
    category: "Course Reserves",
    reserve: true,
    status: "Waitlist",
    coverBg: "#FEF3C7",
    summary: "Foundational statistical pattern recognition, Bayesian methods, and neural networks.",
  },
  {
    id: 4,
    title: "Operating System Concepts",
    author: "A. Silberschatz • QA76.7",
    category: "Textbooks",
    reserve: true,
    status: "Available",
    coverBg: "#DCFCE7",
    summary: "Core operating system architecture: processes, memory management, and file systems.",
  },
  {
    id: 5,
    title: "ACM Computing Surveys (2026)",
    author: "ACM Digital • Vol. 58",
    category: "Journals",
    reserve: false,
    status: "Available",
    coverBg: "#F3E8FF",
    summary: "Peer-reviewed survey articles on human-computer interaction and usable security.",
  },
  {
    id: 6,
    title: "Database System Concepts",
    author: "H. Korth • QA76.9.D3",
    category: "Course Reserves",
    reserve: true,
    status: "Waitlist",
    coverBg: "#FCE7F3",
    summary: "Relational model, SQL optimization, transaction processing, and distributed storage.",
  },
];

let activeFilter = "All";
let searchQuery = "";
let signedInUser = null;
const reservedIds = new Set();

const cardsGridEl = document.getElementById("cards-grid");
const resultsCountEl = document.getElementById("results-count");
const searchInputEl = document.getElementById("search-input");
const authBtnEl = document.getElementById("auth-btn");
const modalBackdropEl = document.getElementById("modal-backdrop");
const modalTitleEl = document.getElementById("modal-title");
const modalBodyEl = document.getElementById("modal-body");

function openModal(title, htmlContent) {
  modalTitleEl.textContent = title;
  modalBodyEl.innerHTML = htmlContent;
  modalBackdropEl.classList.remove("hidden");
}

function closeModal() {
  modalBackdropEl.classList.add("hidden");
}

function openSignInModal(pendingResourceId = null) {
  openModal(
    "Sign In to EduLib",
    `
      <p>Sign in with your university email to reserve copies and manage loans.</p>
      <input id="signin-email" type="email" placeholder="student@university.edu" />
      <input id="signin-pass" type="password" placeholder="Password (min 4 chars)" />
      <p id="signin-err" style="color:#b91c1c;font-size:12px;font-weight:600;"></p>
      <button id="signin-submit" class="btn-primary" type="button">Sign In</button>
    `
  );

  document.getElementById("signin-submit").addEventListener("click", () => {
    const email = document.getElementById("signin-email").value.trim();
    const pass = document.getElementById("signin-pass").value.trim();
    if (!email.includes("@") || pass.length < 4) {
      document.getElementById("signin-err").textContent = "Enter a valid email and password (4+ chars).";
      return;
    }
    signedInUser = email;
    authBtnEl.textContent = "Sign Out";
    if (pendingResourceId !== null) {
      reservedIds.add(pendingResourceId);
    }
    closeModal();
    renderCards();
  });
}

function renderCards() {
  const filtered = RESOURCES.filter((item) => {
    const matchesSearch =
      !searchQuery ||
      item.title.toLowerCase().includes(searchQuery) ||
      item.author.toLowerCase().includes(searchQuery);
    const matchesFilter =
      activeFilter === "All" ||
      (activeFilter === "Available" && item.status === "Available") ||
      (activeFilter === "Course Reserves" && item.reserve) ||
      item.category === activeFilter;
    return matchesSearch && matchesFilter;
  });

  resultsCountEl.textContent = `Showing ${filtered.length} of ${RESOURCES.length}`;
  cardsGridEl.innerHTML = "";

  filtered.forEach((item) => {
    const isReserved = reservedIds.has(item.id);
    const card = document.createElement("article");
    card.className = "resource-card";
    card.innerHTML = `
      <div class="card-top">
        <div class="cover-thumb" style="background:${item.coverBg}">
          <div class="cover-line"></div>
          <div class="cover-line short"></div>
        </div>
        <div class="card-meta">
          <h3>${item.title}</h3>
          <p>${item.author}</p>
          <span class="status-pill ${item.status === "Available" ? "available" : "waitlist"}">
            ${isReserved ? "Reserved by You" : item.status}
          </span>
        </div>
      </div>
      <div class="card-actions">
        <button class="btn-secondary details-btn" type="button">Details</button>
        <button class="btn-primary reserve-btn" type="button">
          ${isReserved ? "Reserved" : "Reserve Copy"}
        </button>
      </div>
    `;

    card.querySelector(".details-btn").addEventListener("click", () => {
      openModal(
        item.title,
        `<p><strong>Author / Call#:</strong> ${item.author}</p>
         <p><strong>Category:</strong> ${item.category}</p>
         <p>${item.summary}</p>`
      );
    });

    card.querySelector(".reserve-btn").addEventListener("click", () => {
      if (!signedInUser) {
        openSignInModal(item.id);
        return;
      }
      reservedIds.add(item.id);
      renderCards();
    });

    cardsGridEl.appendChild(card);
  });
}

function init() {
  document.getElementById("filter-chips").addEventListener("click", (e) => {
    const btn = e.target.closest(".chip");
    if (!btn) return;
    activeFilter = btn.dataset.filter;
    document.querySelectorAll(".chip").forEach((c) => c.classList.toggle("active", c === btn));
    renderCards();
  });

  document.getElementById("search-btn").addEventListener("click", () => {
    searchQuery = searchInputEl.value.trim().toLowerCase();
    renderCards();
  });

  searchInputEl.addEventListener("input", () => {
    searchQuery = searchInputEl.value.trim().toLowerCase();
    renderCards();
  });

  authBtnEl.addEventListener("click", () => {
    if (signedInUser) {
      signedInUser = null;
      reservedIds.clear();
      authBtnEl.textContent = "Sign In";
      renderCards();
    } else {
      openSignInModal();
    }
  });

  document.getElementById("mnav-account").addEventListener("click", () => authBtnEl.click());
  document.getElementById("modal-close").addEventListener("click", closeModal);

  const liveStage = document.getElementById("live-stage");
  const artifactsStage = document.getElementById("artifacts-stage");
  const viewLiveBtn = document.getElementById("view-live");
  const viewArtBtn = document.getElementById("view-artifacts");

  viewLiveBtn.addEventListener("click", () => {
    viewLiveBtn.classList.add("active");
    viewArtBtn.classList.remove("active");
    liveStage.classList.remove("hidden");
    artifactsStage.classList.add("hidden");
  });

  viewArtBtn.addEventListener("click", () => {
    viewArtBtn.classList.add("active");
    viewLiveBtn.classList.remove("active");
    artifactsStage.classList.remove("hidden");
    liveStage.classList.add("hidden");
  });

  const frame = document.getElementById("viewport-frame");
  const vpButtons = {
    "vp-desktop": "desktop",
    "vp-tablet": "tablet",
    "vp-mobile": "mobile",
  };

  Object.entries(vpButtons).forEach(([id, mode]) => {
    document.getElementById(id).addEventListener("click", () => {
      frame.className = `viewport-frame ${mode}`;
      document.querySelectorAll(".vp-btn").forEach((b) => b.classList.toggle("active", b.id === id));
    });
  });

  renderCards();
}

init();
