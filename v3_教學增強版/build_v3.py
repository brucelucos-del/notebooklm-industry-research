# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

SLIDE_W = 12192000
FONT = 'Microsoft JhengHei'
DARK = RGBColor(0x1A, 0x1A, 0x2E)
BLUE = RGBColor(0x2D, 0x5B, 0xFF)
ACCENT = RGBColor(0x00, 0xB8, 0xA9)
GRAY = RGBColor(0x6B, 0x6B, 0x6B)
LBG = RGBColor(0xF5, 0xF7, 0xFA)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
ORANGE = RGBColor(0xFF, 0x8C, 0x00)
RED = RGBColor(0xE8, 0x3A, 0x3A)
GREEN = RGBColor(0x22, 0xC5, 0x5E)

def bar(s):
    r = s.shapes.add_shape(1, 0, 0, SLIDE_W - 305, 109728)
    r.fill.solid(); r.fill.fore_color.rgb = BLUE; r.line.fill.background()

def ttl(s, t, c=DARK):
    tx = s.shapes.add_textbox(530352, 274320, 10972800, 201168)
    p = tx.text_frame.paragraphs[0]; p.text = t
    p.font.name = FONT; p.font.size = Pt(28); p.font.bold = True; p.font.color.rgb = c

def sub(s, t):
    tx = s.shapes.add_textbox(502920, 512064, 11064240, 502920)
    p = tx.text_frame.paragraphs[0]; p.text = t
    p.font.name = FONT; p.font.size = Pt(14); p.font.color.rgb = GRAY

def ftr(s, n, total=31):
    tx = s.shapes.add_textbox(502920, 6547104, 11064240, 146304)
    p = tx.text_frame.paragraphs[0]
    p.text = f'NotebookLM 產業研究工作流  {n:02d} / {total:02d}'
    p.font.name = FONT; p.font.size = Pt(9); p.font.color.rgb = GRAY
    r = s.shapes.add_shape(1, 6858000, 6473952, 4892040, 274320)
    r.fill.solid(); r.fill.fore_color.rgb = LBG; r.line.fill.background()
    tx2 = s.shapes.add_textbox(7543800, 6528816, 3977639, 146304)
    p2 = tx2.text_frame.paragraphs[0]
    p2.text = f'整合教學 SOP 版  {n:02d} / {total:02d}'
    p2.font.name = FONT; p2.font.size = Pt(9); p2.font.color.rgb = GRAY; p2.alignment = PP_ALIGN.RIGHT

def txt(s, l, t, w, h, lines, fs=12):
    tx = s.shapes.add_textbox(l, t, w, h); tx.text_frame.word_wrap = True
    for i, (text, lv, bold, color) in enumerate(lines):
        p = tx.text_frame.paragraphs[0] if i == 0 else tx.text_frame.add_paragraph()
        p.text = text; p.font.name = FONT; p.font.size = Pt(fs); p.font.bold = bold
        if color: p.font.color.rgb = color
        p.level = lv

def rrect(s, l, t, w, h, fc, ac=None):
    r = s.shapes.add_shape(5, l, t, w, h)
    r.fill.solid(); r.fill.fore_color.rgb = fc; r.line.fill.background()
    if ac:
        a = s.shapes.add_shape(1, l, t, 73152, h)
        a.fill.solid(); a.fill.fore_color.rgb = ac; a.line.fill.background()

def tbl(s, l, t, w, h, headers, rows, cw=None):
    ts = s.shapes.add_table(len(rows)+1, len(headers), l, t, w, h)
    tb = ts.table
    if cw:
        for i, wd in enumerate(cw): tb.columns[i].width = wd
    for i, hd in enumerate(headers):
        c = tb.cell(0, i); c.text = hd
        for p in c.text_frame.paragraphs:
            p.font.name = FONT; p.font.size = Pt(11); p.font.bold = True; p.font.color.rgb = WHITE
        c.fill.solid(); c.fill.fore_color.rgb = BLUE
    for r, row in enumerate(rows):
        for c, val in enumerate(row):
            cell = tb.cell(r+1, c); cell.text = str(val)
            for p in cell.text_frame.paragraphs:
                p.font.name = FONT; p.font.size = Pt(10); p.font.color.rgb = DARK
            cell.fill.solid(); cell.fill.fore_color.rgb = LBG if r % 2 == 0 else WHITE

src = r'D:\45. ChatGPT\NotebookLM_產業研究工作流_精簡附件包\NotebookLM_產業研究工作流_v2.pptx'
out = r'C:\Users\Bruce.Lee\Documents\NotebookLM產業教學\NotebookLM_產業研究工作流_v3.pptx'
prs = Presentation(src)
bl = prs.slide_layouts[6]

# Remove last slide properly
xml_slides = prs.slides._sldIdLst
rId = xml_slides[-1].attrib['{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id']
xml_slides.remove(xml_slides[-1])
prs.part.drop_rel(rId)

# S26: MCP table
s = prs.slides.add_slide(bl)
bar(s); ttl(s, 'MCP 工具對照表'); sub(s, '7 步驟各自對應哪個 MCP 工具 — Codex 透過 MCP 自動串接 NotebookLM')
tbl(s, 502920, 1180000, 11100000, 4800000,
    ['步驟', '做什麼', 'MCP 工具', '自動/人工'],
    [['Step 0', '定義主角與主線、建 Notebook', 'notebook_create', '人工選主題 -> 自動建本'],
     ['Step 1', 'Deep Research 破冰', 'research_start -> research_status -> research_import', '自動跑 -> 人工確認'],
     ['Step 2', '篩選來源 + 補資料', 'notebook_get / source_add / source_delete', '人工篩選 -> Codex 執行'],
     ['Step 3', '建立術語表', 'studio_create(report) 或 notebook_query', '自動'],
     ['Step 4', '掌握全局觀', 'studio_create(mind_map) + Studio 產出', '自動'],
     ['Step 5', '顆粒度三連問', 'notebook_query x 多輪', '自動跑 -> 人工讀完再繼續'],
     ['Step 6', '填學習單 + 驗證', 'notebook_query', '人工填 -> 自動驗證'],
     ['Step 7', '存回 Obsidian', 'note_create + filesystem', '自動存檔']],
    cw=[900000, 3200000, 4200000, 2800000])
ftr(s, 26)

# S27: comparison
s = prs.slides.add_slide(bl)
bar(s); ttl(s, '手動 vs Skill 比較'); sub(s, '同一套 7 步驟流程，兩種執行方式的差異')
tbl(s, 502920, 1180000, 11100000, 5000000,
    ['比較維度', '直接用 NotebookLM 手動操作', '用 Codex Skill + 存回 Obsidian'],
    [['總耗時', '60-90 分鐘（含等待與手動切換）', '20-30 分鐘（Skill 自動串接）'],
     ['操作步驟', '每步驟手動貼 Prompt、切換畫面', '一句話啟動，Skill 依序自動執行'],
     ['來源篩選', '人工逐一點選、取消勾選', 'Codex 列出清單，人工確認後自動刪除'],
     ['圖表產出', '手動進 Studio 逐一建立', 'Skill 自動呼叫 studio_create 生成'],
     ['術語表/全局觀', '手動貼 Prompt 到研讀指南', '自動呼叫 studio_create + mind_map'],
     ['三連問', '手動依序貼大中小三段 Prompt', 'Skill 自動多輪 query，跑完存 note'],
     ['學習單驗證', '手動貼驗證 Prompt、自己比對', 'Skill 自動驗證並標註錯誤、遺漏'],
     ['成果保存', '手動複製貼到筆記軟體', '自動存回 Obsidian vault + frontmatter'],
     ['知識迴旋', '下次研究要手動找舊筆記', '自動建立 related 連結，自動接續'],
     ['錯誤風險', '容易跳過 Step 5 或 Step 6', 'Skill 依 SOP 強制跑完，附完成檢查'],
     ['適用情境', '初次學習、想理解每步在做什麼', '已熟悉後的重複性研究、批量產出'],
     ['學習曲線', '門檻低，打開 NotebookLM 即可', '需安裝 Codex + MCP + Skill']],
    cw=[2000000, 4500000, 4600000])
ftr(s, 27)

# S28: usage
s = prs.slides.add_slide(bl)
bar(s); ttl(s, '使用方式：一句話啟動'); sub(s, '只需要說出公司名稱，Skill 自動跑完 7 步驟')
rrect(s, 502920, 1200000, 11100000, 800000, RGBColor(0xE8, 0xF0, 0xFE), BLUE)
txt(s, 700000, 1250000, 10600000, 700000,
    [('啟動 Prompt：', 0, True, BLUE),
     ('「我想研究 [公司名稱] 這家公司，請用 NotebookLM 產業研究工作流幫我跑一遍。」', 0, False, DARK)], fs=14)
flow = [('Step 0', '建筆記本', BLUE), ('Step 1', 'Deep Research\n收來源', BLUE),
        ('Step 2', '篩選來源\n人工確認', ACCENT), ('Step 3', '術語表\n自動生成', BLUE),
        ('Step 4', '心智圖\n全局觀', BLUE), ('Step 5', '三連問\n多輪 query', BLUE),
        ('Step 6', '學習單\nAI 驗證', ACCENT), ('Step 7', '存回\nObsidian', GREEN)]
bw = 1300000; gp = 95000; sx = 502920; y = 2300000
for i, (st, desc, col) in enumerate(flow):
    x = sx + i * (bw + gp)
    rrect(s, x, y, bw, 1600000, LBG, col)
    txt(s, x+100000, y+150000, bw-200000, 400000, [(st, 0, True, col)], fs=13)
    txt(s, x+100000, y+550000, bw-200000, 900000, [(desc, 0, False, DARK)], fs=11)
txt(s, 502920, 4200000, 11100000, 1800000,
    [('Skill 自動執行：', 0, True, DARK),
     ('(1) 建筆記本 (2) 跑 Deep Research 匯入來源 (3) 列出來源清單供人工篩選', 1, False, GRAY),
     ('(4) 自動建術語表 (5) 自動建心智圖 (6) 依序跑大中小三連問', 1, False, GRAY),
     ('(7) 跑學習單驗證 (8) 自動存回 Obsidian vault', 1, False, GRAY),
     ('', 0, False, DARK),
     ('人工判斷：', 0, True, DARK),
     ('(1) 選研究主題 (2) 篩選來源確認 (3) 用自己的話填學習單 (4) 30 秒口語版驗收', 1, False, GRAY),
     ('', 0, False, DARK),
     ('GitHub：brucelucos-del/notebooklm-industry-research（開源）', 0, False, BLUE)], fs=11)
ftr(s, 28)

# S29: auto outputs
s = prs.slides.add_slide(bl)
bar(s); ttl(s, 'Skill 自動產出的圖表'); sub(s, 'Studio 工具自動生成 — 心智圖、資料表、報告，不需手動操作')
cw3 = 3500000; ch3 = 2200000; cy3 = 1200000
gx = (11100000 - cw3 * 3) // 2
x1 = 502920; x2 = x1 + cw3 + gx; x3 = x2 + cw3 + gx
rrect(s, x1, cy3, cw3, ch3, LBG, BLUE)
txt(s, x1+150000, cy3+100000, cw3-300000, 400000, [('(1) 心智圖 Mind Map', 0, True, BLUE)], fs=14)
txt(s, x1+150000, cy3+550000, cw3-300000, 1500000,
    [('MCP: studio_create(mind_map)', 0, False, GRAY), ('', 0, False, DARK),
     ('自動展開所有子主題分支', 0, False, DARK), ('3-5 分鐘掌握全貌', 0, False, DARK),
     ('標記想追問的方向', 0, False, DARK), ('', 0, False, DARK),
     ('冠捷案例：ODM/OBM 雙軌', 0, True, ACCENT), ('上下游架構自動展開', 0, False, ACCENT)], fs=11)
rrect(s, x2, cy3, cw3, ch3, LBG, ACCENT)
txt(s, x2+150000, cy3+100000, cw3-300000, 400000, [('(2) 資料表 Data Table', 0, True, ACCENT)], fs=14)
txt(s, x2+150000, cy3+550000, cw3-300000, 1500000,
    [('MCP: studio_create(data_table)', 0, False, GRAY), ('', 0, False, DARK),
     ('競爭對手比較表', 0, False, DARK), ('企業概覽關鍵指標', 0, False, DARK),
     ('上中下游玩家清單', 0, False, DARK), ('', 0, False, DARK),
     ('冠捷案例：競爭對手比較', 0, True, ACCENT), ('+ 企業概覽自動生成', 0, False, ACCENT)], fs=11)
rrect(s, x3, cy3, cw3, ch3, LBG, ORANGE)
txt(s, x3+150000, cy3+100000, cw3-300000, 400000, [('(3) 報告 Report', 0, True, ORANGE)], fs=14)
txt(s, x3+150000, cy3+550000, cw3-300000, 1500000,
    [('MCP: studio_create(report)', 0, False, GRAY), ('', 0, False, DARK),
     ('Briefing Doc 簡介文件', 0, False, DARK), ('Study Guide 研讀指南', 0, False, DARK),
     ('FAQ 問題清單', 0, False, DARK), ('', 0, False, DARK),
     ('冠捷案例：Briefing Doc', 0, True, ACCENT), ('+ Study Guide 自動生成', 0, False, ACCENT)], fs=11)
txt(s, 502920, 3700000, 11100000, 2500000,
    [('其他自動產出（Skill 依步驟呼叫）：', 0, True, DARK), ('', 0, False, DARK),
     ('Step 3 研讀指南 -> 自動整理核心術語表（英文、中文、縮寫、優先序）', 1, False, GRAY),
     ('Step 5 三連問 -> 自動跑大中小三輪 query，每輪結果自動存成 note', 1, False, GRAY),
     ('Step 6 驗證 -> 自動比對學習單與來源，標註事實錯誤、遺漏、偏差', 1, False, GRAY),
     ('Step 7 存檔 -> 自動寫入 Obsidian vault，含 frontmatter、related 連結、標籤', 1, False, GRAY),
     ('', 0, False, DARK),
     ('重點：這些圖表都是 Skill 自動呼叫 MCP 工具生成，不需要手動進 NotebookLM 介面操作。', 0, True, RED)], fs=12)
ftr(s, 29)

# S30: workflows as skills
s = prs.slides.add_slide(bl)
bar(s); ttl(s, '這些流程都能做成 Skill'); sub(s, '不只是產業研究 — 任何重複性工作流程都能用 Codex Skill 自動化')
rrect(s, 502920, 1200000, 5400000, 4600000, LBG, BLUE)
txt(s, 750000, 1350000, 4900000, 4300000,
    [('為什麼流程能做成 Skill？', 0, True, BLUE), ('', 0, False, DARK),
     ('1. 有明確的步驟順序', 0, True, DARK), ('流程可以拆成 Step 1 -> 2 -> 3', 1, False, GRAY), ('', 0, False, DARK),
     ('2. 每步有可重複的 Prompt', 0, True, DARK), ('同一段 Prompt 換個公司名稱就能用', 1, False, GRAY), ('', 0, False, DARK),
     ('3. 有對應的 API / MCP 工具', 0, True, DARK), ('NotebookLM MCP、GitHub MCP 等', 1, False, GRAY), ('都能被 Codex 直接呼叫', 1, False, GRAY), ('', 0, False, DARK),
     ('4. 人工判斷點可明確標示', 0, True, DARK), ('哪些自動跑、哪些需要人工確認', 1, False, GRAY), ('Skill 會暫停等使用者決定', 1, False, GRAY)], fs=12)
rrect(s, 6100000, 1200000, 5500000, 4600000, LBG, ACCENT)
txt(s, 6350000, 1350000, 5000000, 4300000,
    [('哪些流程適合做成 Skill？', 0, True, ACCENT), ('', 0, False, DARK),
     ('產業研究工作流 OK', 0, True, DARK), ('Deep Research -> 篩選 -> 術語 -> 全局觀 -> 三連問', 1, False, GRAY), ('', 0, False, DARK),
     ('競品分析工作流 OK', 0, True, DARK), ('收集資料 -> 比較表 -> SWOT -> 護城河分析', 1, False, GRAY), ('', 0, False, DARK),
     ('法說會整理工作流 OK', 0, True, DARK), ('上傳簡報 -> 逐頁摘要 -> 關鍵指標提取', 1, False, GRAY), ('', 0, False, DARK),
     ('Podcast / 長影片研究 OK', 0, True, DARK), ('上傳音檔 -> 逐段摘要 -> 重點提取', 1, False, GRAY), ('', 0, False, DARK),
     ('任何「每次都做一樣的事」的流程 OK', 0, True, RED), ('只要能寫成 SOP，就能做成 Skill', 1, False, GRAY)], fs=12)
ftr(s, 30)

# S31: closing
s = prs.slides.add_slide(bl)
bar(s); ttl(s, '教材索引與下一步'); sub(s, '建議順序：1.先讀本教學版 2.實作時開附件A 3.對照冠捷案例開附件B 4.回查原文開附件C')
cw4 = 5300000; ch4 = 1800000; y1 = 1200000; y2 = y1 + ch4 + 200000
rrect(s, 502920, y1, cw4, ch4, LBG, BLUE)
txt(s, 652920, y1+100000, cw4-300000, 1600000,
    [('附件 A | SOP 實作手冊 PDF', 0, True, BLUE), ('完整逐步操作、截圖、提醒與可複製 Prompt', 1, False, GRAY), ('附件_A_SOP_實作手冊.pdf（25 頁）', 1, False, DARK)], fs=13)
rrect(s, 6200000, y1, cw4, ch4, LBG, ACCENT)
txt(s, 6350000, y1+100000, cw4-300000, 1600000,
    [('附件 B | NotebookLM 生成內容 PDF', 0, True, ACCENT), ('冠捷案例的兩份報告與資料表', 1, False, GRAY), ('附件_B_NotebookLM生成內容.pdf', 1, False, DARK)], fs=13)
rrect(s, 502920, y2, cw4, ch4, LBG, ORANGE)
txt(s, 652920, y2+100000, cw4-300000, 1600000,
    [('附件 C | Obsidian 原始教材', 0, True, ORANGE), ('9 份 clipping 的原始 Markdown 檔與 ZIP', 1, False, GRAY), ('附件_C_Obsidian_Clippings_MD.zip', 1, False, DARK)], fs=13)
rrect(s, 6200000, y2, cw4, ch4, LBG, GREEN)
txt(s, 6350000, y2+100000, cw4-300000, 1600000,
    [('Skill 套件 | Codex 自動化', 0, True, GREEN), ('SKILL.md + references/prompts.md + agents/openai.yaml', 1, False, GRAY), ('GitHub: brucelucos-del/notebooklm-industry-research', 1, False, DARK)], fs=13)
txt(s, 502920, 5300000, 11100000, 800000,
    [('下一步：', 0, True, DARK), ('(1) 自己挑一家公司跑一遍 Step 0-7  (2) 安裝 Skill 套件體驗自動化  (3) 把你的工作流也寫成 Skill', 1, False, GRAY)], fs=12)
ftr(s, 31)

prs.save(out)
print(f'v3 PPTX saved: {out}')
print(f'Total slides: {len(prs.slides)}')
