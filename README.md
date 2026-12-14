<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Cinema Ticket Booking System — Project Overview</title>
  <style>
    :root {
      --bg: #090b10;
      --surface: #121622;
      --surface-2: #181e2e;
      --border: rgba(255, 255, 255, 0.08);
      --text: #f3f5f8;
      --muted: #9aa4b8;
      --accent: #e50914;
      --accent-soft: rgba(229, 9, 20, 0.14);
      --gold: #f5b942;
      --gold-soft: rgba(245, 185, 66, 0.14);
      --emerald: #22c55e;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
      background: radial-gradient(circle at top right, rgba(229, 9, 20, 0.14), transparent 36%),
                  radial-gradient(circle at bottom left, rgba(245, 185, 66, 0.09), transparent 38%),
                  var(--bg);
      color: var(--text);
      line-height: 1.6;
      padding: 36px 20px 72px;
    }

    .container {
      max-width: 1060px;
      margin: 0 auto;
    }

    .hero {
      background: linear-gradient(135deg, rgba(229, 9, 20, 0.16), rgba(18, 22, 34, 0.96) 55%);
      border: 1px solid var(--border);
      border-radius: 20px;
      padding: 36px;
      margin-bottom: 28px;
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.45);
    }

    .badges {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      margin-bottom: 16px;
    }

    .badge {
      font-size: 12px;
      font-weight: 600;
      padding: 5px 12px;
      border-radius: 999px;
      border: 1px solid var(--border);
      background: var(--surface-2);
      color: var(--text);
    }

    .badge.red {
      background: var(--accent-soft);
      border-color: rgba(229, 9, 20, 0.35);
      color: #ff6b72;
    }

    .badge.gold {
      background: var(--gold-soft);
      border-color: rgba(245, 185, 66, 0.35);
      color: var(--gold);
    }

    h1 {
      font-size: clamp(1.8rem, 4vw, 2.7rem);
      letter-spacing: -0.02em;
      margin-bottom: 12px;
    }

    .subtitle {
      color: var(--muted);
      font-size: 1.02rem;
      max-width: 780px;
    }

    .grid-4 {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
      gap: 16px;
      margin-bottom: 28px;
    }

    .stat-card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 20px;
    }

    .stat-label {
      color: var(--muted);
      font-size: 0.82rem;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      margin-bottom: 6px;
    }

    .stat-value {
      font-size: 1.35rem;
      font-weight: 700;
      color: var(--text);
    }

    .stat-note {
      font-size: 0.86rem;
      color: var(--muted);
      margin-top: 4px;
    }

    section {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 18px;
      padding: 28px;
      margin-bottom: 24px;
    }

    h2 {
      font-size: 1.35rem;
      margin-bottom: 16px;
      display: flex;
      align-items: center;
      gap: 10px;
    }

    h2 span.dot {
      width: 10px;
      height: 10px;
      border-radius: 50%;
      background: var(--accent);
      display: inline-block;
    }

    .grid-2 {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
      gap: 16px;
    }

    .box {
      background: var(--surface-2);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 18px;
    }

    .box h3 {
      font-size: 1rem;
      margin-bottom: 8px;
      color: var(--gold);
    }

    .box p, .box li {
      color: var(--muted);
      font-size: 0.94rem;
    }

    ul {
      padding-left: 18px;
    }

    li {
      margin-bottom: 6px;
    }

    pre {
      background: #07090e;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 16px;
      overflow-x: auto;
      color: #dbe4f3;
      font-family: Consolas, Monaco, monospace;
      font-size: 0.88rem;
      line-height: 1.5;
    }

    .roadmap {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 14px;
    }

    .week {
      background: var(--surface-2);
      border: 1px solid var(--border);
      border-top: 3px solid var(--accent);
      border-radius: 14px;
      padding: 16px;
    }

    .week:nth-child(2) { border-top-color: var(--gold); }
    .week:nth-child(3) { border-top-color: #38bdf8; }
    .week:nth-child(4) { border-top-color: var(--emerald); }

    .week-tag {
      font-size: 0.78rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: var(--muted);
      margin-bottom: 6px;
    }

    .week h3 {
      font-size: 1.02rem;
      margin-bottom: 8px;
    }

    .week p {
      font-size: 0.9rem;
      color: var(--muted);
    }
  </style>
</head>
<body>
  <div class="container">
    <header class="hero">
      <div class="badges">
        <span class="badge red">Cinema Ticket Booking System</span>
        <span class="badge gold">Python &bull; OOP &bull; Streamlit</span>
        <span class="badge">JSON File Storage (No SQL)</span>
        <span class="badge">Weekly GitHub Submissions</span>
      </div>
      <h1>Cinema Ticket Booking System</h1>
      <p class="subtitle">
        A dark cinema-themed web application built with Python, Object-Oriented Programming (OOP),
        Streamlit, and local JSON file handling to manage movies, customers, seats, and ticket bookings
        without relying on an external database.
      </p>
    </header>

    <div class="grid-4">
      <div class="stat-card">
        <div class="stat-label">Interface</div>
        <div class="stat-value">Streamlit UI</div>
        <div class="stat-note">Dark cinema theme, sidebar &amp; cards</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">Storage</div>
        <div class="stat-value">JSON Files</div>
        <div class="stat-note">movies.json, customers.json, bookings.json</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">Design Pattern</div>
        <div class="stat-value">Modular OOP</div>
        <div class="stat-note">Separated UI, classes, utils &amp; data</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">Timeline</div>
        <div class="stat-value">4 Weeks</div>
        <div class="stat-note">Incremental weekly GitHub commits</div>
      </div>
    </div>

    <section>
      <h2><span class="dot"></span>4-Week Development Roadmap</h2>
      <div class="roadmap">
        <div class="week">
          <div class="week-tag">Week 1</div>
          <h3>Movie Management</h3>
          <p>Create, view, search, update, and delete movies with unique IDs, show timings, pricing, and validation.</p>
        </div>
        <div class="week">
          <div class="week-tag">Week 2</div>
          <h3>Customer Management</h3>
          <p>Register and manage customer profiles with unique IDs and input validation for reliable bookings.</p>
        </div>
        <div class="week">
          <div class="week-tag">Week 3</div>
          <h3>Ticket &amp; Seat Booking</h3>
          <p>Select seats per show, prevent double bookings, and store confirmed booking records in JSON.</p>
        </div>
        <div class="week">
          <div class="week-tag">Week 4</div>
          <h3>Integration &amp; Testing</h3>
          <p>Combine all modules with dashboard metrics, full testing, updated README, and final submission.</p>
        </div>
      </div>
    </section>

    <section>
      <h2><span class="dot"></span>Project Architecture</h2>
      <pre>Cinema_Ticket_Booking/
├── app.py
├── requirements.txt
├── README.md
├── classes/
│   ├── movie.py
│   ├── customer.py
│   ├── seat.py
│   └── booking.py
├── modules/
│   ├── movie_management.py
│   ├── customer_management.py
│   ├── ticket_booking.py
│   └── dashboard.py
├── data/
│   ├── movies.json
│   ├── customers.json
│   └── bookings.json
└── utils/
    ├── file_handler.py
    └── helpers.py</pre>
    </section>

    <section>
      <h2><span class="dot"></span>Core Rules &amp; Capabilities</h2>
      <div class="grid-2">
        <div class="box">
          <h3>OOP &amp; Data Integrity</h3>
          <ul>
            <li>Encapsulated classes with constructors, methods, and validation.</li>
            <li>Inheritance and polymorphism applied where logically useful.</li>
            <li>Safe JSON read/write handling for missing or empty files.</li>
            <li>Zero accidental overwrites and strict duplicate-seat prevention.</li>
          </ul>
        </div>
        <div class="box">
          <h3>Run &amp; Weekly Workflow</h3>
          <pre>pip install -r requirements.txt
streamlit run app.py

git add .
git commit -m "Week X: feature update"
git push</pre>
        </div>
      </div>
    </section>
  </div>
</body>
</html>
