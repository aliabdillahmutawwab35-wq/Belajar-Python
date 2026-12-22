import os, re

base = r'D:\laragon\www\belajar-python'

# 1) Fix index.html nav to include Game
p = os.path.join(base, 'index.html')
s = open(p, encoding='utf-8').read()
old = '''                <nav class="main-nav" aria-label="Navigasi utama">
                    <a href="belajar.html" class="nav-btn">Belajar Materi</a>
                    <a href="ujian.html" class="nav-btn">Ujian</a>
                </nav>'''
new = '''                <nav class="main-nav" aria-label="Navigasi utama">
                    <a href="belajar.html" class="nav-btn">Belajar Materi</a>
                    <a href="ujian.html" class="nav-btn">Ujian</a>
                    <a href="game.html" class="nav-btn">Game</a>
                </nav>'''
if old in s:
    s = s.replace(old, new)
    open(p, 'w', encoding='utf-8').write(s)
    print('index ok')
else:
    print('index nav pattern NOT FOUND - checking')

# 2) Standardize level page navbar header to match belajar/ujian structure
# (header-inner > brand + header-controls > main-nav + theme-toggle-btn)
# plus add theme CSS vars, theme-toggle CSS, toggleTheme JS, and active Game link

level_files = sorted(glob.glob(os.path.join(base, 'levels', 'level-*.html')))
import glob
level_files = sorted(glob.glob(os.path.join(base, 'levels', 'level-*.html')))

for lf in level_files:
    s = open(lf, encoding='utf-8').read()
    n = int(re.search(r'level-(\d+)\.html', lf).group(1))

    # a) Replace header block with standardized one
    header_old = re.search(r'<header class="site-header">.*?</header>', s, flags=re.S)
    if header_old:
        header_new = '''<header class="site-header">
        <div class="header-inner">
            <a href="../index.html" class="brand">
                <img src="../img/logo.png" alt="Logo Python" class="logo">
                Akademi Python
            </a>
            <div class="header-controls">
                <nav class="main-nav" aria-label="Navigasi utama">
                    <a href="../belajar.html" class="nav-btn">Belajar Materi</a>
                    <a href="../ujian.html" class="nav-btn">Ujian</a>
                    <a href="../game.html" class="nav-btn active">Game</a>
                </nav>
                <button class="theme-toggle-btn" id="theme-toggle" onclick="toggleTheme()" aria-label="Ubah Tema">🌙</button>
            </div>
        </div>
    </header>'''
        s = s[:header_old.start()] + header_new + s[header_old.end():]

    # b) Ensure header-controls and theme-toggle CSS exist
    if '.header-controls {' not in s:
        # insert after .brand .logo rule
        anchor = re.search(r'(\.brand \.logo \{[^}]*\})', s)
        if anchor:
            insert_css = anchor.group(1) + '\n        .header-controls { display: flex; align-items: center; gap: 12px; }'
            s = s.replace(anchor.group(1), insert_css, 1)
    if '.theme-toggle-btn {' not in s:
        anchor = re.search(r'(\.main-nav \{[^}]*\})', s)
        if anchor:
            insert_css = anchor.group(1) + '\n        .theme-toggle-btn { background: var(--panel-2); border: 1px solid var(--border); color: var(--bright); width: 40px; height: 40px; border-radius: 10px; display: grid; place-items: center; cursor: pointer; font-size: 1.1rem; transition: transform 0.2s, background-color 0.2s; }\n        .theme-toggle-btn:hover { transform: scale(1.05); background: var(--border); }'
            s = s.replace(anchor.group(1), insert_css, 1)

    # c) Ensure data-theme light variables exist (level pages :root may lack them)
    if '[data-theme="light"]' not in s:
        anchor = re.search(r'(:root \{[^}]*\})', s, flags=re.S)
        if anchor:
            light_vars = '''

        [data-theme="light"] {
            --bg: #f1f5f9;
            --panel: #ffffff;
            --panel-2: #e2e8f0;
            --border: #cbd5e1;
            --text: #2d3748;
            --text-dim: #718096;
            --bright: #1a202c;
            --blue: #4a90e2;
            --blue-hover: #3182ce;
            --blue-rgb: 74, 144, 226;
            --green: #48bb78;
            --yellow: #b7791f;
            --red: #f56565;
        }'''
            s = s.replace(anchor.group(1), anchor.group(1) + light_vars, 1)

    # d) Ensure theme toggle JS exists (before checkLevelAccess or at end of script)
    if 'function toggleTheme()' not in s:
        theme_js = '''
        // Theme management
        function setTheme(theme) {
            document.documentElement.setAttribute('data-theme', theme);
            localStorage.setItem('py_theme', theme);
            const btn = document.getElementById('theme-toggle');
            if (btn) btn.innerText = theme === 'light' ? '☀️' : '🌙';
        }
        function toggleTheme() {
            const current = localStorage.getItem('py_theme') || 'dark';
            setTheme(current === 'dark' ? 'light' : 'dark');
        }
        (function() { setTheme(localStorage.getItem('py_theme') || 'dark'); })();
'''
        # insert right after opening <script> of main script
        s = re.sub(r'(<script>\s*\n\s*// =+ DATA LEVEL)', lambda m: m.group(1) + '\n' + theme_js, s, count=1)
        if 'function toggleTheme()' not in s:
            # fallback: insert before checkLevelAccess
            s = s.replace('    (function checkLevelAccess() {', theme_js + '\n    (function checkLevelAccess() {', 1)

    open(lf, 'w', encoding='utf-8').write(s)
    print('navbar fixed', os.path.basename(lf))

print('done')
