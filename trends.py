"""Free 'what is hot right now' scan (owner, 2026-12-12): no keys, works from the cloud.
Sources: Wikipedia top-read articles (EN + SK, yesterday; what people are looking up) and Hacker News top stories.
Use it to rank topic ideas, never as a source of facts. On the owner's PC also /last30days (ext/last30days-skill, MIT).
Usage: python3 trends.py [--days 1] [--n 30]"""
import argparse, datetime, json, urllib.request
UA = {'User-Agent': 'kreslene-videa-trends/1.0 (owner channel research)'}
SKIP = ('Main_Page', 'Hlavná_stránka', 'Special:', 'Špeciálne:', 'Wikipedia:', 'Wikipédia:', 'Portal:', 'File:', 'Súbor:')
def get(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=20))
def wiki(lang, day, n):
    u = f'https://wikimedia.org/api/rest_v1/metrics/pageviews/top/{lang}.wikipedia/all-access/{day:%Y/%m/%d}'
    arts = get(u)['items'][0]['articles']
    return [(a['article'].replace('_', ' '), a['views']) for a in arts if not a['article'].startswith(SKIP)][:n]
def hn(n):
    ids = get('https://hacker-news.firebaseio.com/v0/topstories.json')[:n]
    out = []
    for i in ids:
        it = get(f'https://hacker-news.firebaseio.com/v0/item/{i}.json'); out.append((it.get('title', ''), it.get('score', 0)))
    return out
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--days', type=int, default=1); ap.add_argument('--n', type=int, default=30); a = ap.parse_args()
    day = datetime.date.today() - datetime.timedelta(days=a.days)
    for lang in ('en', 'sk'):
        try:
            print(f'\n== Wikipedia {lang} top read {day} =='); [print(f'{v:>9,}  {t}') for t, v in wiki(lang, day, a.n)]
        except Exception as e: print('  unavailable:', e)
    try:
        print('\n== Hacker News top =='); [print(f'{s:>5}  {t}') for t, s in hn(15)]
    except Exception as e: print('  unavailable:', e)
