# Generates the 8 static pages. Run: python3 build.py
NAV=[("index.html","Home"),("about.html","About"),("education.html","Education"),("skills.html","Skills"),("projects.html","Projects"),("case-study.html","Case study"),("resume.html","Resume"),("contact.html","Contact")]
LINKEDIN="https://www.linkedin.com/in/amrabdelbaki/"; GH="https://github.com/amr3492"
PROJ=[
("Marketly","Demo e-commerce store","Search with autocomplete, cart, wishlist, reviews, promo codes, delivery slots, 4-step mock checkout, order tracking and an admin dashboard.","React, Vite, Express, SQLite, JWT","https://marketly-shop.onrender.com",GH+"/marketly-shop"),
("Pennywise","Personal expense tracker","Eight-page budgeting app: transactions, budgets, reports, goals, recurring items and categories, with tests.","React, React Router, Vite, Vitest","https://expense-tracker-82yg.onrender.com",GH+"/expense-tracker"),
("Taskboard","Kanban task manager","Accounts, drag-and-drop board, calendar, labels, stats, dark/light theme, and English/Arabic with right-to-left layout.","Node.js, Express, JavaScript (ES modules)","https://taskboard-cl3c.onrender.com",GH+"/taskboard"),
("Notes API","REST API for notes","JWT auth, tags, search, pin/archive and pagination, with per-user data isolation and 7 integration tests.","Node.js, Express, SQLite, bcrypt","https://notes-api-67s8.onrender.com/api/health",GH+"/notes-api"),
]
def page(fn,title,body,desc):
    nav="".join('<a href="%s"%s>%s</a>'%(f,' aria-current="page"' if f==fn else '',n) for f,n in NAV)
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | Amr Abdelbaki</title><meta name="description" content="{desc}">
<link rel="icon" href="favicon.svg"><link rel="stylesheet" href="style.css"></head>
<body><a class="skip" href="#main">Skip to content</a>
<header class="top"><a class="brand" href="index.html"><span class="mark">AA</span> Amr Abdelbaki</a>
<button class="menu" aria-label="Toggle menu" aria-expanded="false">Menu</button><nav id="nav">{nav}</nav></header>
<main id="main">{body}</main>
<footer><p>&copy; 2026 Amr Abdelbaki. <a href="{GH}">GitHub</a> &middot; <a href="{LINKEDIN}">LinkedIn</a></p></footer>
<script src="main.js"></script></body></html>'''
def cards():
    return "".join(f'<article class="card"><h3>{n}</h3><p class="sub">{s}</p><p>{d}</p><p class="tags">{t}</p><p class="links"><a class="btn" href="{l}">Live demo</a> <a class="btn ghost" href="{r}">Source</a></p></article>' for n,s,d,t,l,r in PROJ)
pages={}
pages["index.html"]=("Home",f'''<section class="hero"><p class="eyebrow">Computers &amp; AI student</p><h1>Hi, I'm Amr Abdelbaki.</h1>
<p class="lead">I study Computers &amp; AI at MTI and build full-stack web projects with React and Node.js. Everything below is something I built and you can open.</p>
<p><a class="btn" href="projects.html">See my projects</a> <a class="btn ghost" href="contact.html">Get in touch</a></p></section>
<section><h2>Featured projects</h2><div class="grid">{cards()}</div></section>''',"Portfolio of Amr Abdelbaki, Computers and AI student building full-stack web projects.")
pages["about.html"]=("About",f'''<h1>About</h1><div class="two"><div><p>I'm Amr Abdelbaki, a student in the B.Sc. Computers &amp; AI program at MTI (2023 to 2027).</p>
<p>Alongside my studies I build complete web applications to practise the full path from idea to a deployed product: a database, an API, a React interface, tests, and hosting.</p>
<p>My projects use demo data and a mock payment flow. They are learning projects, not commercial products, and every one has its source on GitHub.</p></div>
<aside class="panel"><h3>Quick facts</h3><dl><dt>Name</dt><dd>Amr Abdelbaki</dd><dt>Studying</dt><dd>B.Sc. Computers &amp; AI, MTI</dd><dt>Years</dt><dd>2023 to 2027</dd><dt>Certificate</dt><dd>ICDL</dd><dt>Code</dt><dd><a href="{GH}">github.com/amr3492</a></dd></dl></aside></div>''',"About Amr Abdelbaki.")
pages["education.html"]=("Education",'''<h1>Education and certificates</h1>
<ol class="timeline"><li><h3>B.Sc. Computers &amp; AI</h3><p class="sub">MTI &middot; 2023 to 2027</p><p>Four-year bachelor's program in computers and artificial intelligence. Currently in progress.</p></li>
<li><h3>ICDL certificate</h3><p class="sub">International Computer Driving Licence</p><p>Certificate in core digital skills.</p></li></ol>''',"Education and certificates.")
pages["skills.html"]=("Skills",'''<h1>Skills</h1><p class="lead">Listed from what I actually used in the projects on this site.</p>
<div class="grid"><article class="card"><h3>Front end</h3><ul><li>React, React Router, Vite</li><li>HTML, CSS, JavaScript</li><li>Responsive layouts for phone, tablet and desktop</li></ul></article>
<article class="card"><h3>Back end</h3><ul><li>Node.js and Express</li><li>REST API design, validation</li><li>JWT authentication, bcrypt password hashing</li></ul></article>
<article class="card"><h3>Data</h3><ul><li>SQLite and SQL (schemas, joins, parameterized queries)</li></ul></article>
<article class="card"><h3>Quality and delivery</h3><ul><li>Automated tests (node:test, Vitest)</li><li>Git and GitHub</li><li>Deploying to Render</li></ul></article></div>''',"Skills used in my projects.")
pages["projects.html"]=("Projects",f'<h1>Projects</h1><p class="lead">Each project has a live demo and public source. Free hosting sleeps when idle, so the first load can take up to a minute.</p><div class="grid">{cards()}</div>',"Projects by Amr Abdelbaki.")
pages["case-study.html"]=("Case study: Marketly",f'''<h1>Case study: Marketly</h1><p class="lead">A demo online store built end to end.</p>
<h2>Goal</h2><p>Practise a realistic shopping flow: browse, search, cart, checkout, order tracking, and an admin side.</p>
<h2>What it does</h2><ul><li>Home, Products, Product, Cart, Checkout, Orders, Account, Admin and Login pages</li><li>Header search with autocomplete, cart drawer, wishlist and reviews</li><li>Promo codes, delivery slots, free delivery over $50</li><li>Admin: product management, order status and stats</li></ul>
<h2>Decisions</h2><ul><li><b>Server-side prices.</b> The server recalculates prices and stock at checkout, so the browser cannot change a total.</li><li><b>Mock payment.</b> Only a card-number format check; no card data is stored and no real payment happens.</li><li><b>SQLite.</b> Simple to run anywhere; on the free host the data resets on restart, so it only holds demo data.</li></ul>
<h2>Stack</h2><p>React, Vite, React Router, Express, SQLite, JWT, bcrypt, 7 backend tests.</p>
<p><a class="btn" href="https://marketly-shop.onrender.com">Live demo</a> <a class="btn ghost" href="{GH}/marketly-shop">Source</a></p>''',"Case study of the Marketly demo store.")
pages["resume.html"]=("Resume",f'''<h1>Resume</h1><p class="noprint"><button class="btn" onclick="window.print()">Print or save as PDF</button></p>
<section><h2>Amr Abdelbaki</h2><p><a href="{LINKEDIN}">{LINKEDIN}</a> &middot; <a href="{GH}">github.com/amr3492</a></p></section>
<section><h2>Education</h2><p><b>B.Sc. Computers &amp; AI</b>, MTI, 2023 to 2027 (in progress)</p></section>
<section><h2>Certificates</h2><p>ICDL</p></section>
<section><h2>Projects</h2><ul>{"".join(f"<li><b>{n}</b>: {s}. {t}.</li>" for n,s,d,t,l,r in PROJ)}</ul></section>''',"Resume of Amr Abdelbaki.")
pages["contact.html"]=("Contact",f'''<h1>Contact</h1><p class="lead">The best way to reach me is LinkedIn.</p>
<div class="grid"><article class="card"><h3>LinkedIn</h3><p><a class="btn" href="{LINKEDIN}">Open profile</a></p></article><article class="card"><h3>GitHub</h3><p><a class="btn ghost" href="{GH}">github.com/amr3492</a></p></article></div>''',"Contact Amr Abdelbaki.")
for fn,(t,b,d) in pages.items(): open(fn,"w").write(page(fn,t,b,d))
