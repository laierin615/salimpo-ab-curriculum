"""族語名詞對照：網頁上的名詞顯示成「族語（大）＋中文（小）」。
SCHOOL：課程資料（第 18 稿）原本就有的寫法。DICT：課程資料沒有，取自阿美語萌典收錄的字典，網頁上標 ※，待族語老師或耆老確認。
THEMES：主題名稱；字典裡沒有整個主題的說法，取核心詞或用 ato（和）、no（的）接起來，一律標 ※（傳統服飾除外，核定計畫原本就有）。
野菜、海洋生物、樂器的名稱直接讀選單資料，不寫在這裡。"""
THEMES = {
 '山林與溪流': "Lotok ato 'Alo", '飲食文化': 'Kakaenen', '農耕': 'Omah', '海岸生活': 'Riyar', '家族': "Laloma'an",
 '部落記憶': "Niyaro'", '山海文學（山林）': 'Kongko no Lotok', '山海文學（海洋）': 'Kongko no Riyar', '山海文學': 'Kongko',
 '歲時祭儀': 'Lisin', '社會組織': 'Selal', '生活中的歌謠': 'Radiw', '生活與部落樂舞': 'Radiw ato Misakero',
 '傳統建築': "Loma'", '自然素材': "'Aol ato 'Oway",
}
SCHOOL = {
 '傳統服飾': 'Losid no Amis', '年齡階級': 'Selal', '頭目': "Kakita'an", '家屋': "Loma'", '工寮': "Talo'an", '火塘': 'Parod',
 '入山禮儀': 'Mifetik', '豐年祭': 'Ilisin', '海祭': "Misacepo'", '禁忌': 'Lisin', '換工': 'Mipapaliw', '祭師': 'Cikawasay', '神靈': 'Kawas',
 '氏族': 'Ngasaw', '小米': 'Hafay', '早稻': 'Panay', '稻子': 'Panay', '水稻': 'Panay', '地瓜': 'Konga', '野番茄': 'Kamamit', '野菜': 'Dateng',
 '醃漬': 'Siraw', '石頭火鍋': 'Tines', '退潮': 'Kakerahan', '補網': 'Mikawit', '八卦網': 'Tafokod', '黃藤': "'Oway",
 '串珠': 'Fadah', '十字繡': 'Mitesel', '情人袋': "Alofo'", '昭和草': 'Hikoki', '紫背草': 'Kadawangay',
}
SCHOOL_ASK = {'潛水射魚': 'Pacing', '射魚': 'Pacing', '竹筏': 'Falanga', '五節芒': 'Penen', '林投': 'Paringad', '薯榔': 'Koleto^'}  # 課程資料本身就標 ※ 或有兩種寫法
DICT = {
 '山林': 'Lotok', '溪流': "'Alo", '海洋': 'Riyar', '部落': "Niyaro'", '長輩': "Mato'asay", '祖先': "Tato'asan", '故事': 'Kongko', '傳說': 'Kongko',
 '歌謠': 'Radiw', '祭儀': 'Lisin', '服飾': 'Losid', '食物': 'Kakaenen', '集會所': 'Lalaocan', '穀倉': "'Ariri", '魚筌': 'Rakar', '陷阱': 'Teker',
 '石頭': 'Fokeloh', '竹子': "'Aol", '螃蟹': 'Kalang', '魚蝦': "Foting ato 'Afar", '婚禮': 'Kararamod',
}
SKIP_AFTER = {'海洋': '委員|素材', '魚蝦': '蟹'}  # 後面接這些字時不換
SKIP_BEFORE = {'竹筍': '桂', '笠螺': '星', '龍葵': '雙花', '木琴': '太魯閣族的'}  # 前面是這些字時不換（別的物種、別族的樂器）


def all_terms(menu: dict) -> list[list]:
    """[中文, 族語, 要不要標 ※, 後面接什麼就不換, 前面是什麼就不換]，中文長的在前面。"""
    found = {}
    for source, ask in ((DICT, True), (SCHOOL_ASK, True), (THEMES, True), (SCHOOL, False)):
        for chinese, amis in source.items():
            found[chinese] = [amis, ask]
    plants = [c for m in menu['menus'] for p in m['parts'] for v in p['cells'].values() for cs in v.values() for c in cs] + menu['fixed']
    for item in plants:
        if item['amis'].startswith('請教'):
            continue
        name = item['amis'].split('（')[0]
        found[item['name'].split('（')[0]] = [name.rstrip('※'), name.endswith('※')]
    return [[c, a, k, SKIP_AFTER.get(c, ''), SKIP_BEFORE.get(c, '')] for c, (a, k) in sorted(found.items(), key=lambda pair: -len(pair[0]))]


STYLE = """ami-t{display:inline}ami-w{font-size:1.14em;font-weight:800;margin-left:.12em;word-break:normal;overflow-wrap:break-word}.step .face ami-w{font-size:.92em;margin-left:0}ami-z{font-size:max(13px,.78em);font-weight:500;margin-right:.16em;opacity:.88}ami-w sup{font-size:.55em;font-weight:500;line-height:0}
.name ami-w,h2 ami-w,.core ami-w{font-size:1.1em;margin-left:0}.name>ami-t>ami-z,.name>ami-g>ami-t>ami-z{display:block;margin:2px 0 0;font:600 max(13px,.72em)/1.35 var(--body);opacity:1}
"""
SCRIPT = r"""<script>
{
/** 名詞顯示成族語（大）＋中文（小）；原文已經寫了族語的，合成一個，不重複。 */
const TERMS = /*TERMS*/;
const escape = text => text.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const table = new Map(TERMS.map(([chinese, amis, ask]) => [chinese, {amis, ask}]));
const pattern = new RegExp(TERMS.map(([chinese, amis, , after, before]) => { const a = escape(amis), c = escape(chinese);
  return `(?:${a}※? ?)?${before ? `(?<!${before})` : ''}${c}${after ? `(?!${after})` : ''}(?:（${a}※?）| ${a}※?(?![A-Za-z'^]| [a-z]))?`; }).join('|'), 'gi');
const names = new RegExp(TERMS.map(([chinese]) => escape(chinese)).join('|'));
const SKIP = 'ami-t,script,style,svg,textarea,.eg,[lang=ami],.edition,#edition-log,footer,#sources,a[href^="http"],.unit,.who,#books,#standards';
const make = (tag, text) => { const node = document.createElement(tag); node.textContent = text; return node; };
const termOf = text => {
  const {amis, ask} = table.get(names.exec(text)[0]), term = make('ami-t', ''), word = make('ami-w', amis);
  word.lang = 'ami'; if (ask) word.append(make('sup', '※'));
  term.append(make('wbr', ''), word, ' ', make('ami-z', names.exec(text)[0]));
  return term;
};
const change = node => {
  const parent = node.parentElement, text = node.data;
  if (!parent || !names.test(text) || parent.closest(SKIP)) return;
  if (parent.closest('.strip') && parent.getBoundingClientRect().width < 70) return; // 時序表最窄的格子放不下
  const group = document.createElement('ami-g'); let last = 0;
  for (const found of text.matchAll(pattern)) { group.append(text.slice(last, found.index), termOf(found[0])); last = found.index + found[0].length; }
  if (!last) return;
  group.append(text.slice(last));
  if (/flex|grid/.test(getComputedStyle(parent).display)) node.replaceWith(group); else node.replaceWith(...group.childNodes);
};
const annotate = root => {
  if (root.nodeType === 3) return change(root);
  if (root.nodeType !== 1 || root.closest(SKIP)) return;
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT), nodes = [];
  while (walker.nextNode()) nodes.push(walker.currentNode);
  nodes.forEach(change);
};
annotate(document.body);
new MutationObserver(records => records.forEach(({addedNodes}) => addedNodes.forEach(node => node.isConnected && annotate(node)))).observe(document.body, {childList: true, subtree: true});
}
</script>
"""
