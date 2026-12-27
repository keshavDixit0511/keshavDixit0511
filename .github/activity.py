import datetime, json, sys
from pathlib import Path

calendar = json.load(sys.stdin)['data']['user']['contributionsCollection']['contributionCalendar']
days = [(datetime.date.fromisoformat(d['date']), d['contributionCount'])
        for week in calendar['weeks'] for d in week['contributionDays']]
total = sum(n for _, n in days)
active = sum(n > 0 for _, n in days)
if len(days) < 350 or total != calendar['totalContributions']:
    raise ValueError('Incomplete calendar')
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="206" viewBox="0 0 900 206"><rect width="900" height="206" rx="10" fill="#102136"/>']
def label(x,y,size,value,color='#c6d7e6',weight=500):
    svg.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}">{value}</text>')
label(26,35,20,f'{total} contributions across {active} active days','#62ebcc',700)
label(597,34,16,f'{days[0][0]:%d %b %Y} – {days[-1][0]:%d %b %Y}')
for i,(day,n) in enumerate(days):
    col,row = divmod(i+(days[0][0].weekday()+1)%7,7)
    x,y = 26+16*col,78+16*row
    if day.day == 1:
        label(x,67,13,day.strftime('%b'))
    fill = ['#21354b','#185951','#268d7c','#38c7a9','#62ebcc'][min(4,n)]
    svg.append(f'<rect x="{x}" y="{y}" width="13" height="13" rx="3" fill="{fill}"/>')
Path('assets/activity.svg').write_text(''.join(svg)+'</svg>\n')
