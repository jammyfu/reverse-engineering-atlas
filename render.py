import json
from pathlib import Path
from compose_badges import compose_all
from readme_content import CONTENT
from render_skill_map import load_map, overview, render_details
SKILLS=load_map()
E=json.load(open('data.json'))
IM=json.load(open('images.json'))
UNAVAILABLE=json.load(open('unavailable-previews.json'))
GROUPS=json.load(open('game_groups.json'))['groups']
TARGETS=json.load(open('target_systems.json'))
FALLBACK={
'en':'Preview unavailable · view original project',
'zh-CN':'预览暂不可用 · 查看原项目',
'zh-TW':'預覽暫時無法顯示 · 查看原始專案',
'ja':'プレビューを表示できません · 元のプロジェクトへ',
'ko':'미리보기를 표시할 수 없음 · 원본 프로젝트 보기'
}
try:
  STARS=json.load(open('stars.json'))
except:
  STARS={}
def star_count(e):
  url=e[3]
  if 'github.com/' in url:
    path=url.split('github.com/')[-1].strip('/').split('/')
    if len(path)>=2:
      counted=STARS.get(f"{path[0]}/{path[1]}")
      if counted is not None:
        return counted
  return STARS.get(e[2])

def star_key(e):
  return (star_count(e) is not None, star_count(e) or 0)

def image_record(name):
  if name in UNAVAILABLE:
    return None
  im=IM.get(name)
  if not isinstance(im, list) or len(im)<2 or not im[1]:
    return None
  src=im[1]
  if not str(src).startswith('http'):
    path=Path(src)
    if not path.is_file() or path.stat().st_size<64:
      return None
  kind=im[0] if im[0] in ('readme','site','issue','wiki','publisher','shot','video','card','none') else 'none'
  return [kind, src, im[2] if len(im)>2 else '']
L={'en': {'f': 'README.md',
        'sec': {'gc': 'GameCube',
                'wii': 'Wii',
                'ds': 'Nintendo DS',
                '_3ds': 'Nintendo 3DS',
                'ps1': 'PlayStation',
                'ps2': 'PlayStation 2', 'psp': 'PlayStation Portable',
                'saturn': 'Sega Saturn',
                'xbox': 'Xbox / Xbox 360',
                'official': 'Official REA showcases',
                'games': 'Games',
                'pc': 'PC / DOS / PC-98',
                'n64': 'Nintendo 64',
                'md': 'Mega Drive / Genesis',
                'snes': 'Super Famicom / SNES',
                'nes': 'NES / Famicom',
                'gba': 'Game Boy Advance',
                'gb': 'Game Boy',
                'app': 'Apps / Electron / Desktop',
                'protocol': 'Protocols / Hardware',
                'firmware': 'Firmware / Drivers',
                'security': 'Security / Evaluations',
                'tooling': 'Reverse-engineering tools'},
        'sub': {'decomp': 'Decompilation / Recomp', 'recomp': 'Static Recompilation',
                'remake': 'Remake / Port',
                'tools': 'Asset extraction & tools'},
        'thx': 'See also / thanks: many REA community entries were cross-checked against '
               '[AIshihzong/awesome-reverse-engineer-anything](https://github.com/AIshihzong/awesome-reverse-engineer-anything).',
        'c': 'Contributing: see [CONTRIBUTING.md](CONTRIBUTING.md). License: [CC0-1.0](LICENSE).'},
 'zh-CN': {'f': 'README.zh-CN.md',
           'sec': {'gc': 'GameCube',
                   'wii': 'Wii',
                   'ds': 'NDS',
                   '_3ds': '3DS',
                   'ps1': 'PS1',
                   'ps2': 'PS2', 'psp': 'PSP',
                   'saturn': '世嘉土星',
                   'xbox': 'Xbox / Xbox 360',
                   'official': 'REA 官方 Showcase',
                   'games': '游戏',
                   'pc': 'PC / DOS / PC-98',
                   'n64': '任天堂 64',
                   'md': 'MD / Genesis',
                   'snes': 'SFC / SNES',
                   'nes': 'NES / FC',
                   'gba': 'GBA',
                   'gb': 'Game Boy',
                   'app': '应用 / Electron / 桌面',
                   'protocol': '协议 / 硬件',
                   'firmware': '固件 / 驱动',
                   'security': '安全 / 评测',
                   'tooling': '逆向工具'},
           'sub': {'decomp': '反编译 / 重编译', 'remake': '重制 / 移植', 'recomp': '静态重编译', 'tools': '资源提取与工具'},
           'thx': '另见 / 致谢：许多 REA 社区条目参考并核对了 '
                  '[AIshihzong/awesome-reverse-engineer-anything](https://github.com/AIshihzong/awesome-reverse-engineer-anything)。',
           'c': '贡献指南见 [CONTRIBUTING.md](CONTRIBUTING.md)。许可：[CC0-1.0](LICENSE)。'},
 'zh-TW': {'f': 'README.zh-TW.md',
           'sec': {'gc': 'GameCube',
                   'wii': 'Wii',
                   'ds': 'NDS',
                   '_3ds': '3DS',
                   'ps1': 'PS1',
                   'ps2': 'PS2', 'psp': 'PSP',
                   'saturn': 'SEGA Saturn',
                   'xbox': 'Xbox / Xbox 360',
                   'official': 'REA 官方 Showcase',
                   'games': '遊戲',
                   'pc': 'PC / DOS / PC-98',
                   'n64': 'Nintendo 64',
                   'md': 'MD / Genesis',
                   'snes': 'SFC / SNES',
                   'nes': 'NES / FC',
                   'gba': 'GBA',
                   'gb': 'Game Boy',
                   'app': '應用程式 / Electron / 桌面',
                   'protocol': '協定 / 硬體',
                   'firmware': '韌體 / 驅動',
                   'security': '資安 / 評測',
                   'tooling': '逆向工具'},
           'sub': {'decomp': '反編譯 / 重編譯', 'remake': '重製 / 移植', 'recomp': '靜態重編譯', 'tools': '資源擷取與工具'},
           'thx': '另見 / 致謝：許多 REA 社群條目參考並比對了 '
                  '[AIshihzong/awesome-reverse-engineer-anything](https://github.com/AIshihzong/awesome-reverse-engineer-anything)。',
           'c': '貢獻指南見 [CONTRIBUTING.md](CONTRIBUTING.md)。授權：[CC0-1.0](LICENSE)。'},
 'ja': {'f': 'README.ja.md',
        'sec': {'gc': 'ゲームキューブ',
                'wii': 'Wii',
                'ds': 'ニンテンドーDS',
                '_3ds': 'ニンテンドー3DS',
                'ps1': 'PlayStation',
                'ps2': 'PlayStation 2', 'psp': 'PlayStation Portable',
                'saturn': 'セガサターン',
                'xbox': 'Xbox / Xbox 360',
                'official': 'REA 公式ショーケース',
                'games': 'ゲーム',
                'pc': 'PC / DOS / PC-98',
                'n64': 'NINTENDO64',
                'md': 'メガドライブ / Genesis',
                'snes': 'スーパーファミコン / SNES',
                'nes': 'ファミコン / NES',
                'gba': 'ゲームボーイアドバンス',
                'gb': 'ゲームボーイ',
                'app': 'アプリ / Electron / デスクトップ',
                'protocol': 'プロトコル / ハードウェア',
                'firmware': 'ファームウェア / ドライバ',
                'security': 'セキュリティ / 評価',
                'tooling': 'リバースエンジニアリングツール'},
        'sub': {'decomp': '逆コンパイル / 再コンパイル', 'remake': 'リメイク / 移植', 'recomp': '静的再コンパイル', 'tools': 'アセット抽出・ツール'},
        'thx': '関連リスト／謝辞：REA コミュニティの多くの項目は '
               '[AIshihzong/awesome-reverse-engineer-anything](https://github.com/AIshihzong/awesome-reverse-engineer-anything) '
               'を参照・照合しました。',
        'c': '貢献方法は [CONTRIBUTING.md](CONTRIBUTING.md)、ライセンスは [CC0-1.0](LICENSE)。'},
 'ko': {'f': 'README.ko.md',
        'sec': {'gc': '게임큐브',
                'wii': 'Wii',
                'ds': '닌텐도 DS',
                '_3ds': '닌텐도 3DS',
                'ps1': 'PlayStation',
                'ps2': 'PlayStation 2', 'psp': 'PlayStation Portable',
                'saturn': '세가 새턴',
                'xbox': 'Xbox / Xbox 360',
                'official': 'REA 공식 쇼케이스',
                'games': '게임',
                'pc': 'PC / DOS / PC-98',
                'n64': '닌텐도 64',
                'md': '메가 드라이브 / Genesis',
                'snes': '슈퍼 패미컴 / SNES',
                'nes': '패미컴 / NES',
                'gba': '게임보이 어드밴스',
                'gb': '게임보이',
                'app': '앱 / Electron / 데스크톱',
                'protocol': '프로토콜 / 하드웨어',
                'firmware': '펌웨어 / 드라이버',
                'security': '보안 / 평가',
                'tooling': '리버싱 도구'},
        'sub': {'decomp': '디컴파일 / 리컴파일', 'remake': '리메이크 / 포팅', 'recomp': '정적 리컴파일', 'tools': '에셋 추출 및 도구'},
        'thx': '참고 / 감사: 많은 REA 커뮤니티 항목은 '
               '[AIshihzong/awesome-reverse-engineer-anything](https://github.com/AIshihzong/awesome-reverse-engineer-anything)을 '
               '참고해 확인했습니다.',
        'c': '기여 방법: [CONTRIBUTING.md](CONTRIBUTING.md). 라이선스: [CC0-1.0](LICENSE).'}}
bar=" · ".join(f"[{n}]({L[k]['f']})" for k,n in [('en','English'),('zh-CN','简体中文'),('zh-TW','繁體中文'),('ja','日本語'),('ko','한국어')])
plats=['switch2','switch','nes','snes','md','saturn','gb','gba','n64','gc','wii','ds','3ds','ps1','ps2','psp','xbox','pc']
import re,html
DS=json.load(open('descriptions.json'))
X={
'en':dict(toc="Contents",img="Image",proj="Project",desc="What you get"),
'zh-CN':dict(toc="目录",img="图片",proj="项目",desc="简介"),
'zh-TW':dict(toc="目錄",img="圖片",proj="專案",desc="簡介"),
'ja':dict(toc="目次",img="画像",proj="プロジェクト",desc="概要"),
'ko':dict(toc="목차",img="이미지",proj="프로젝트",desc="소개"),
}
def slug(h,seen):
  s=re.sub(r'[^\w\- ]','',h.strip().lower()).replace(' ','-')
  n=seen.get(s,0);seen[s]=n+1
  return s if n==0 else f'{s}-{n}'
def target_keys(e):
  record=TARGETS['entries'].get(e[2]) or {}
  return [key for key in record.get('systems', []) if key in TARGETS['logos']]

def overlay_alt(e,k):
  keys=target_keys(e)
  names=[html.escape(TARGETS['logos'][key]['alt'][k]) for key in keys]
  base=html.escape(e[2])
  if not names:
    return base
  return f'{base} ({", ".join(names)})'

def image_cell(e,k):
  keys=target_keys(e)
  overlay=OVERLAYS.get(e[2])
  im=image_record(e[2])
  alt=overlay_alt(e,k)
  if overlay:
    attrs=f' src="{html.escape(overlay)}" alt="{alt}"'
    if '/icons/' not in overlay:
      attrs+=f' width="160"'
    return f'<a href="{html.escape(e[3])}"><img{attrs}></a>'
  if e[2] in UNAVAILABLE:
    return f'<a href="{html.escape(e[3])}">{FALLBACK[k]}</a>'
  if im:
    return f'<a href="{e[3]}"><img src="{html.escape(im[1])}" width="160" alt="{alt}"></a>'
  return ''

def table(d,x,es,k):
  r=['<table>',f'<tr><th width="170">{x["img"]}</th><th>{x["proj"]}</th><th>{x["desc"]}</th></tr>']
  for e in es:
    pic=image_cell(e,k)
    nm=e[2].split('/')[-1] if '/' in e[2] and ' ' not in e[2] else e[2]
    own=f'<br><sub>{e[2].split("/")[0]}</sub>' if '/' in e[2] and ' ' not in e[2] else ''
    r.append(f'<tr><td>{pic}</td><td><a href="{e[3]}"><b>{html.escape(nm)}</b></a>{own}</td><td>{html.escape(DS[e[2]][k])}</td></tr>')
  r.append('</table>');return r
for d in L.values():
  d["sec"].update(switch2="Nintendo Switch 2", switch="Nintendo Switch")

DISCOVERY = {
 "en": ("Browse the complete category", "Switch 2 is an editorial priority, not a measured popularity claim. Within each section, projects use the existing cumulative Star snapshot, not live trending data. The snapshot has no capture timestamp; missing counts sort last. All entries remain available below."),
 "zh-CN": ("查看该分类全部项目", "Switch 2 按编辑优先级置顶，不代表实测热度。分类内沿用累计 Star 快照排序，不是实时趋势；原快照未记录采集时间，缺失计数排在最后。所有条目均保留。"),
 "zh-TW": ("查看此分類的所有專案", "Switch 2 依編輯優先順序置頂，不代表實測熱門程度。分類內沿用累計 Star 快照排序，並非即時趨勢；原快照未記錄擷取時間，缺少數據者排在最後。所有項目皆保留。"),
 "ja": ("このカテゴリをすべて表示", "Switch 2 は編集上の優先項目であり、人気の実測順位ではありません。各分類は既存の累計 Star スナップショット順で、リアルタイムのトレンドではありません。取得日時は未記録、件数不明の項目は末尾です。全項目を保持しています。"),
 "ko": ("이 분류의 모든 프로젝트 보기", "Switch 2는 편집상 우선순위이며 실측 인기 순위가 아닙니다. 분류 내에서는 기존 누적 Star 스냅샷을 사용하며 실시간 추세가 아닙니다. 수집 시각은 기록되지 않았으며 수치가 없는 항목은 마지막에 표시합니다. 모든 항목은 유지됩니다.")
}

def preview_table(d,x,es,k):
  first=table(d,x,es[:15],k)
  if len(es)<=15: return first
  return first+["", "<details>", f"<summary>{DISCOVERY[k][0]} (+{len(es)-15})</summary>", ""]+table(d,x,es[15:],k)+["", "</details>", ""]

OVERLAYS=compose_all(E, image_record, target_keys)

for k,d in L.items():
  x=X[k]; text=CONTENT[k]; seen={}; body=[]; toc=[]
  def H(level,title,anchor=None):
    automatic=slug(title,seen)
    if anchor:
      body.extend([f'<a id="{anchor}"></a>', ''])
    toc.append((level,title,anchor or automatic))
    body.extend(['#'*level+' '+title,''])

  H(2,text['start'],'atlas-start')
  body += [f"- **{label}:** {description}" for label,description in text['routes']]
  body += ['',text['search'],'']

  skill_title,skill_lines=overview(k,SKILLS)
  H(2,skill_title,'atlas-skills')
  body += skill_lines

  H(2,text['policy'],'atlas-policy')
  context=dict(sources=len(SKILLS['project_evidence']),date=SKILLS['checked_on'])
  for paragraph in text['policy_lines']:
    body += [paragraph.format(**context),'']

  H(2,d['sec']['games'],'atlas-games')
  for p in plats:
    es=sorted([e for e in E if e[0]==p],key=star_key,reverse=True)
    if not es:continue
    H(3,d['sec'].get(p,d['sec'].get('_'+p)))
    present={e[2]:e for e in es}
    grouped_names=set()
    blocks=[]
    for group in GROUPS:
      if group['platform']!=p: continue
      members=[present[name] for name in group['projects'] if name in present]
      if len(members)<2: continue
      members=sorted(members,key=star_key,reverse=True)
      grouped_names.update(e[2] for e in members)
      top=star_count(members[0])
      blocks.append(((top is not None, top or 0), group, members))
    for _, group, members in sorted(blocks,key=lambda item: item[0],reverse=True):
      title=group['titles'][k];slug(title,seen)
      body += [f'#### {title}','']+preview_table(d,x,members,k)+['']
    for section in ['decomp','remake','recomp','tools']:
      subset=sorted([e for e in es if e[1]==section and e[2] not in grouped_names],key=star_key,reverse=True)
      if subset:
        title=d['sub'][section];slug(title,seen)
        body += [f'#### {title}','']+preview_table(d,x,subset,k)+['']

  for section in ['app','protocol','firmware','security','tooling','official']:
    es=sorted([e for e in E if e[0]==section],key=star_key,reverse=True)
    if es:
      H(2,d['sec'][section],'atlas-'+section)
      body += preview_table(d,x,es,k)+['']

  yes_es=sorted([e for e in E if e[4]=='Yes'],key=star_key,reverse=True)
  if yes_es:
    H(2,text['rea_title'],'atlas-rea')
    body += [text['rea_note'],'','<details>',f"<summary>{text['rea_summary'].format(count=len(yes_es))}</summary>",'']
    body += table(d,x,yes_es,k)+['','</details>','']

  H(2,text['resources'],'atlas-data')
  for paragraph in text['resources_lines']:
    body += [paragraph,'']

  repository_count=sum(bool(re.fullmatch(r'https://github.com/[^/]+/[^/]+/?',e[3])) for e in E)
  stats=text['stats'].format(entries=len(E),repos=repository_count,skills=len(SKILLS['skills']))
  head=['![Reverse Engineering Atlas](images/atlas-hero.webp)', '', bar,'',f"# {text['title']}",'',text['intro'],'',stats,'',DISCOVERY[k][1],'','> '+text['notice'],'',
        f'<p align="center"><img src="images/hot-switch2-collage.webp" alt="{html.escape(text["collage_alt"])}" width="900"></p>','',
        f'<sub>{text["collage_caption"]}</sub>','']
  tl=[f"## {x['toc']}",'']+[("  "*(level-2))+f"- [{title}](#{anchor})" for level,title,anchor in toc]+['']
  output=head+tl+body+['---','',d['thx'],'',d['c'],'']
  open(d['f'],'w',encoding='utf-8').write('\n'.join(output))
render_details(SKILLS,E,DS)
print('ok',len(E))
