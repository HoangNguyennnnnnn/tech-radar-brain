import sys
sys.path.append('.')
from tools.secondbrain.wiki import search_raw, _tok
with open('output.txt', 'w', encoding='utf-8') as f:
    f.write('Tokens: ' + str(_tok('Hôm nay tôi có lịch gì?')) + '\n')
    hits = search_raw('c:/Users/admin/Desktop/Intern/Second_Brain/vault', 'Hôm nay tôi có lịch gì?', k=5)
    for h in hits:
        f.write(f"{h['title']} {h['score']}\n")
