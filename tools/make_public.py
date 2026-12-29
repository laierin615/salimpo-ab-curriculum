"""把 1_成品 的離線網頁做成 GitHub 公開版。用法：python3 tools/make_public.py <1_成品 資料夾>
換稿時先改下面的 VERSION、DATE、CHANGES，再執行。"""
import json, re, shutil, sys
from pathlib import Path
from urllib.parse import quote
import terms
VERSION, DATE = '第 18.2 稿', '115.12.29'
CHANGES = [
 ('第 18.2 稿', '低年級潮間帶 A、B 版去不同的地點：A 版石門溪（南竹湖海邊），B 版膽曼海岸；漁港和節數不變'),
 ('第 18.1 稿', '課程內容不變；網頁名詞改成族語大字、中文小字，課程資料原本沒有的族語名標 ※ 待確認'),
 ('第 18 稿', '從課程、民族教育、實驗教育等角度審視：補通則、出校的安全條件、對照的法規、核心問題、山海文學候選篇目、每學期末看的資料；26 格補條件、9 格改寫學習表現'),
 ('第 17 稿', '野菜從 19 種加到 61 種，先分類再分年段；三張選單共 113 種，每種只放一格'),
 ('第 16 稿', '祭儀的歌移到主題 11；主題 13 改成生活與部落樂舞；加上樂器和部定音樂課的對照'),
 ('第 15 稿', '加上和社會、自然、生活課的對照時序，以及部落年表'),
 ('第 14 稿', '補「兩年不重複」、心智圖、田調題、教案分組和研討'),
 ('第 13 稿', '補單元代碼、學習內容、學習表現、核心素養、先縮的步驟，節數和 115 計畫逐項對照；農耕 A 版改種小米和紅藜'),
]
OUT = Path(__file__).resolve().parent.parent
src = Path(sys.argv[1])
PDFS = ['螺旋銜接白板', '心智圖', '對照白板', '樂器對照白板']
page = (src / 'Salimpo_AB版課程網頁.html').read_text(encoding='utf-8')
def swap(old, new, count=1):
    global page
    assert page.count(old) == count, (page.count(old), old[:80])
    page = page.replace(old, new)
doc = quote('Salimpo_AB版課程_完整文件.pdf')
swap(f'<li><a href="{doc}">完整文件</a></li>', '<li>白板都是第 18 稿的內容，低年級潮間帶的地點以網頁為準。白板裡提到的完整文件沒有放在這個網站。</li>')
swap(f'<a href="{doc}">完整文件</a>', '完整文件')
swap(f"const DOCUMENT_URL = '{doc}';\n", '')
swap('都在<a href="${DOCUMENT_URL}">完整文件</a>裡。', '都在完整文件裡（這個網站沒有放，請向課研處索取）。')
page, hits = re.subn(r'(含有會傷肝的成分)。[^"]*?(只教怎麼認，不煮、不吃。)', r'\1，\2', page)
assert hits == 1, hits
swap('寫在完整文件的壹之五、壹之十和壹之十一。</li>', '寫在完整文件的壹之五、壹之十和壹之十一。完整文件和選用紀錄表沒有放在這個網站，請向課研處索取。</li>')
swap('<h1>Salimpo AB 版課程</h1>', f'<h1>Salimpo AB 版課程</h1>\n<p class="edition"><b>{VERSION}</b>寧埔國小・{DATE}・共備討論用，待課發會審議 <a href="#edition-log">版本紀錄</a></p>')
swap('<title>Salimpo AB 版課程', '<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 32 32%22%3E%3Crect width=%2216%22 height=%2232%22 fill=%22%231c5fa8%22/%3E%3Crect x=%2216%22 width=%2216%22 height=%2232%22 fill=%22%232b7a48%22/%3E%3C/svg%3E">\n<title>Salimpo AB 版課程')
swap('</style>\n</head>', '.edition{margin:10px 0;font-size:15px}.edition b{display:inline-block;margin-right:8px;padding:2px 10px;border-radius:6px;background:var(--earth);color:#fff}.edition a{display:inline-block;padding:4px 0;font-weight:700;text-underline-offset:4px}\n.edition-log{padding-block:8px 48px}.edition-log dl{display:grid;grid-template-columns:auto minmax(0,1fr);gap:10px 20px;margin-top:16px}.edition-log dt{font-weight:700;white-space:nowrap}\n</style>\n</head>')
rows = ''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a, b in CHANGES)
swap('</main>', f'<section class="edition-log wrap" id="edition-log"><h2>版本紀錄</h2><dl>{rows}</dl></section>\n</main>')
# 第 18.2 稿：低年級潮間帶 A、B 版去不同的地點。只改網頁；併入主文件 new.md、重做成品以後，刪掉這一段
swap('"認花松螺、月光螺或藤壺；看漁網", "認蜈蚣藻或馬尾藻；看射魚的裝備"', '"石門溪認花松螺、月光螺或藤壺；漁港看漁網", "膽曼認蜈蚣藻或馬尾藻；漁港看射魚的裝備"')
swap('["到潮池認，不採捕", "螺貝", "海菜"]', '["到潮池認，不採捕", "石門溪的螺貝", "膽曼的海菜"]')
swap('"a": ["認螺貝，從選單選一種（建議先選花松螺', '"a": ["潮池地點：石門溪潮間帶（南竹湖海邊），兩次都去這裡", "認螺貝，從選單選一種（建議先選花松螺')
swap('"b": ["認海菜，從選單選一種（建議先選蜈蚣藻', '"b": ["潮池地點：膽曼海岸（開學前踏查，學校和耆老同意才去），兩次都去這裡", "認海菜，從選單選一種（建議先選蜈蚣藻')
swap('"第二年換新的：採集物、當年看的漁法和訪問的人', '"第二年換新的：潮池地點、採集物、當年看的漁法和訪問的人')
swap('"出校要搭車時怎麼排，見捌之三"', ', '.join(f'"{note}"' for note in (
    '石門溪：114 下低年級去過，找過螺類和海膽。115 下的二年級就是那時的一年級，在教室看過月光螺和藤壺的實物，所以這次建議認花松螺，只看、不採；踏查時先看石門溪有這三種裡的哪幾種，再決定認哪一種',
    '膽曼：學校 111 學年度科展在烏石鼻漁港到膽曼這段海岸記到蜈蚣藻和馬尾藻。這段有海蝕平台，不少地方附近水深危險或水流混亂，也沒查到低年級去過的紀錄。開學前先踏查，由學校和耆老決定低年級能不能去、停在哪裡；不適合就不去，另定地點',
    '到膽曼只在長輩指定、離浪遠的地方看，不往平台邊緣找；看不到海菜就改認寄居蟹',
    '以前去石門溪（低年級）和膽曼（中年級）都是搭車。潮池兩次要搭車時，每次都連排 4 節：第一次把「認採集物與分布」、第二次把「提問」（問同行的長輩）移到現場做；漁港也要搭車時，把「認兩種漁法」移到現場做。總節數仍是 22 節（捌之三）')))
# 名詞改成族語（大）＋中文（小）
menu = json.JSONDecoder().raw_decode(page, page.index('{', page.index('const MENU = ')))[0]
words = terms.all_terms(menu)
swap('escapeHtml(amisOf(chosen))}</p>', "escapeHtml(chosen.amis.startsWith('請教') ? amisOf(chosen) : (chosen.amis.match(/（.*$/) ?? [''])[0])}</p>")
swap('</style>\n</head>', terms.STYLE + '</style>\n</head>')
swap('</body>', terms.SCRIPT.replace('/*TERMS*/', json.dumps(words, ensure_ascii=False)) + '</body>')
assert 'DOCUMENT_URL' not in page and 'claude.ai' not in page and doc not in page
(OUT / 'index.html').write_text(page, encoding='utf-8')
for n in PDFS: shutil.copyfile(src / f'Salimpo_AB版課程_{n}.pdf', OUT / f'Salimpo_AB版課程_{n}.pdf')
(OUT / '.nojekyll').touch()
print('ok', len(page))
