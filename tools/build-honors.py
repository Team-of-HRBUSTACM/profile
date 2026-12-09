# 从资料目录的获奖记录与队员表生成荣誉页与成员页的内容片段。
# 用法：python -I tools/build-honors.py <资料目录> <输出目录>
import csv, sys, html, collections, pathlib

src = pathlib.Path(sys.argv[1])
out = pathlib.Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)

def read(name):
    with open(src / name, encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

awards = read('获奖记录.csv')
members = read('队员与年级待核表.csv')

# 荣誉页：按年份降序的时间线，每条注明赛事与队伍
by_year = collections.defaultdict(list)
for r in awards:
    by_year[r['赛事日期'][:4]].append(r)

lines = []
for year in sorted(by_year, reverse=True):
    lines.append('{%% timeline %s,blue %%}' % year)
    for r in sorted(by_year[year], key=lambda x: x['赛事日期'], reverse=True):
        event = html.escape(r['赛事'])
        team = html.escape(r['队名'])
        people = html.escape(r['队员'] or '队员待补充')
        lines.append('<!-- timeline %s · %s -->' % (r['赛事日期'], r['系列']))
        lines.append('**%s** — %s（%s）' % (r['奖项'], event, team))
        lines.append('队员：%s。' % people)
        lines.append('<!-- endtimeline -->')
        lines.append('')
    lines.append('{% endtimeline %}')
    lines.append('')
(out / 'honors.md').write_text('\n'.join(lines), encoding='utf-8')

# 成员页：已核实年级的三人进入年级面板；其余归入“年级待核”
confirmed = [m for m in members if m['入学年级'].strip()]
pending = [m for m in members if not m['入学年级'].strip()]
grades = collections.defaultdict(list)
for m in confirmed:
    grades[m['入学年级']].append(m)

def card(m):
    return ('<article class="member"><h3>%s</h3>'
            '<p class="member-major">%s · 最近参赛 %s</p>'
            '<p class="member-intro">参赛记录 %s 条，最近赛事：%s（%s）。</p></article>') % (
        html.escape(m['姓名']), html.escape(m['校区标注']), m['最近榜单日期'],
        m['参赛记录数'], html.escape(m['最近赛事']), html.escape(m['最近队名']))

(out / 'members-confirmed.json').write_text(
    __import__('json').dumps({g: [m['姓名'] for m in v] for g, v in grades.items()}, ensure_ascii=False, indent=2),
    encoding='utf-8')
(out / 'members-pending.txt').write_text('\n'.join(m['姓名'] for m in pending), encoding='utf-8')
print('awards:', len(awards), 'years:', sorted(by_year))
print('members:', len(members), 'confirmed grade:', len(confirmed), 'pending:', len(pending))
