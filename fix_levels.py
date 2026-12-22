import os, re

level_dir = r'D:\laragon\www\belajar-python\levels'

for path in sorted(os.listdir(level_dir)):
    if not path.startswith('level-') or not path.endswith('.html'):
        continue
    full = os.path.join(level_dir, path)
    with open(full, 'r', encoding='utf-8') as f:
        s = f.read()

    # Fix css typo 10x
    s = s.replace('border-radius: 10x;', 'border-radius: 10px;')

    # Fix unquoted error in options arrays
    s = s.replace('"Halo", \'Halo\', error, "kosong"',
                  '"Halo", "\'Halo\'", "error", "kosong"')

    # Determine level number
    m = re.search(r'level-(\d+)\.html', path)
    n = int(m.group(1)) if m else 1

    # Fix nextLevel destination
    if n < 10:
        s = s.replace("window.location.href = 'level-3.html';",
                      f"window.location.href = 'level-{n+1}.html';")
        s = s.replace("'✅ Lanjut ke Level 3'",
                      f"'✅ Lanjut ke Level {n+1}'")
    else:
        s = s.replace("window.location.href = 'level-3.html';",
                      "window.location.href = '../ujian.html';")
        s = s.replace("'✅ Lanjut ke Level 3'",
                      "'🏆 Selesai! Ke Ujian'")

    # Fix restartLevel to restore action-buttons HTML
    old_restart = '''        function restartLevel() {
            lives = TOTAL_LIVES;
            score = 0;
            currentQ = 0;
            answered = false;
            answeredIdx = null;
            document.getElementById('life-value').innerText = '❤️'.repeat(lives);
            document.getElementById('score-value').innerText = score;
            document.getElementById('progress-bar').style.width = '0%';
            document.getElementById('next-btn').disabled = true;
            document.getElementById('next-btn').innerText = 'Selesaikan Level';
            document.getElementById('stars-wrap').style.display = 'none';
            renderQuestion();
        }'''

    new_restart = f'''        function restartLevel() {{
            lives = TOTAL_LIVES;
            score = 0;
            currentQ = 0;
            answered = false;
            answeredIdx = null;
            document.getElementById('life-value').innerText = '❤️'.repeat(lives);
            document.getElementById('score-value').innerText = score;
            document.getElementById('progress-bar').style.width = '0%';
            document.getElementById('action-buttons').innerHTML = `<button class='restart-btn' onclick='restartLevel()'>🔄 Restart Level</button><button class='primary-btn' id='next-btn' onclick='{("nextLevel()" if n < 10 else "nextLevel()")}' disabled>Selesaikan Level</button>`;
            document.getElementById('next-btn').disabled = true;
            document.getElementById('next-btn').innerText = 'Selesaikan Level';
            document.getElementById('stars-wrap').style.display = 'none';
            renderQuestion();
        }}'''

    if old_restart in s:
        s = s.replace(old_restart, new_restart)
    else:
        print(f'NO MATCH restart in {path}')

    # Add level access gate before renderQuestion
    gate = f'''    (function checkLevelAccess() {{
        const p = JSON.parse(localStorage.getItem('py_game_progress') || '{{"unlocked": 1}}');
        const unlocked = p.unlocked || 1;
        if ({n} > unlocked) {{
            alert('Level ini masih terkunci! Selesaikan level sebelumnya dulu.');
            window.location.href = '../belajar.html';
        }}
    }})();
'''
    if 'checkLevelAccess' not in s:
        s = s.replace('function renderQuestion() {', gate + 'function renderQuestion() {', 1)

    with open(full, 'w', encoding='utf-8') as f:
        f.write(s)
    print('fixed', path)

print('done')
