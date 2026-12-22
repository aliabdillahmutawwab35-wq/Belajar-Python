import os, re, glob

base = r'D:\laragon\www\belajar-python'

# Standard Header
header_full = '''    <header class="site-header">
        <div class="header-inner">
            <a href="index.html" class="brand">
                <img src="img/logo.png" alt="Logo Python" class="logo">
                Akademi Python
            </a>
            <div class="header-controls">
                <nav class="main-nav" aria-label="Navigasi utama">
                    <a href="belajar.html" class="nav-btn">Belajar Materi</a>
                    <a href="ujian.html" class="nav-btn">Ujian</a>
                    <a href="game.html" class="nav-btn">Game</a>
                </nav>
                <button class="theme-toggle-btn" id="theme-toggle" onclick="toggleTheme()" aria-label="Ubah Tema">🌙</button>
            </div>
        </div>
    </header>'''

# 1) Standardize index.html: Add header
p = os.path.join(base, 'index.html')
s = open(p, encoding='utf-8').read()
if '<header class="site-header">' not in s:
    s = s.replace('<body>', '<body>\n' + header_full.replace('href="index.html"', 'href="index.html"').replace('src="img/', 'src="img/').replace('href="belajar.html"', 'href="belajar.html"').replace('href="ujian.html"', 'href="ujian.html"').replace('href="game.html"', 'href="game.html"'), 1)
    open(p, 'w', encoding='utf-8').write(s)
    print('index header added')

# 2) Standardize levels
level_files = sorted(glob.glob(os.path.join(base, 'levels', 'level-*.html')))

for lf in level_files:
    s = open(lf, encoding='utf-8').read()
    
    # Standardize Header for level (relative paths)
    header_level = header_full.replace('src="img/', 'src="../img/').replace('href="index.html"', 'href="../index.html"').replace('href="belajar.html"', 'href="../belajar.html"').replace('href="ujian.html"', 'href="../ujian.html"').replace('href="game.html"', 'href="../game.html"')
    
    header_pattern = r'<header class="site-header">.*?</header>'
    if re.search(header_pattern, s, flags=re.S):
        s = re.sub(header_pattern, header_level, s, flags=re.S)
    else:
        s = s.replace('<body>', '<body>\n' + header_level, 1)

    # Standardize Styles
    if '.header-controls' not in s:
        # insert after brand styles if present, or just header styles
        css_style = '''
        .header-controls { display: flex; align-items: center; gap: 12px; }
        .theme-toggle-btn { background: var(--panel-2); border: 1px solid var(--border); color: var(--bright); width: 40px; height: 40px; border-radius: 10px; display: grid; place-items: center; cursor: pointer; font-size: 1.1rem; transition: transform 0.2s, background-color 0.2s; }
        .theme-toggle-btn:hover { transform: scale(1.05); background: var(--border); }'''
        s = s.replace('        .site-header {', css_style + '\n        .site-header {', 1)

    # Theme JS
    if 'function toggleTheme()' not in s:
        theme_js = '''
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
        (function() { setTheme(localStorage.getItem('py_theme') || 'dark'); })();'''
        s = s.replace('</script>', theme_js + '\n    </script>', 1)
        
    open(lf, 'w', encoding='utf-8').write(s)
    print('level navbar fixed', os.path.basename(lf))
