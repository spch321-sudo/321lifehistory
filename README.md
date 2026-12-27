# 321生活文明史

以食、衣、住、行、育、樂六條線，看人類生活的發展、各國各族的特色與現代生活，看見上帝在萬國萬民的恩典。純靜態 PWA，姊妹 App：321人類文明史（歷史與發明）、321世界歷史、321世界地理。

- 繁體：https://spch321-sudo.github.io/321lifehistory/
- 簡體：https://spch321-sudo.github.io/321lifehistory/sc/
- English：https://spch321-sudo.github.io/321lifehistory/en/

## 2.0（2026-12-27）

中文內容由約 1.5 萬字增為約 3.9 萬字：48 篇加深、民族 30→42、短文 8→12、題庫 26→50；新增「探索」分頁（物品的旅行、人生大事、現代議題、十二週小組、全文搜尋）、萬國護照與閱讀進度。舊畫線依句子文字自動搬到新位置。

| 內容 | 來源檔 |
|---|---|
| 八個時代 × 六條線（48 篇） | `src/eras.txt`、`src/life.txt`、`src/lines.txt` |
| 四十二個民族（每族九行：標題、食衣住行育樂、恩典、代禱） | `src/peoples.txt` |
| 48 篇細讀：走進那一天、四方的樣子、看見恩典（每篇三行） | `src/deep.txt` |
| 各族問候、待客、節期、俗語、學一件事 | `src/more.txt` |
| 物品的旅行（含路線座標）、人生大事、現代議題、十二週小組 | `src/trips.txt`、`src/rites.txt`、`src/issues.txt`、`src/lessons.txt` |
| 一個早晨的禮物、現代生活、世界數字 | `src/morning.txt`、`src/modern.txt`、`src/facts.txt` |
| 恩典短文、題庫 | `src/grace.txt`、`src/quiz.txt` |
| 畫面與功能 | `tools/index.html`、`tools/upd.js`、`tools/sw.js` |

## 製作

`python3 tools/build.py` 產生 `index.html`、`data/`、`sc/`、`sw.js`、`version.json`（版本號一致）。不要手改這些產出檔。

- 需要 `pip install opencc-python-reimplemented`；和合本資料放 `/home/claude/cuv`（或環境變數 `CUV321`），取自 321互動聖經的 `toc.json` 與 `bible.zh.*.json`（存成 `law.json` 等）。經文一律由程式取出。
- 插畫：`python3 tools/art.py` 產生長河與四十二個人物（`src/gen/fig.json`）；八格轉成 1600x900 的 PNG 後，再跑 `tools/art2.py` 產生 `img/e1–e8.jpg`。
- 封面與圖示：主視覺在 `src/art/cover-tc.jpg`、`cover-en.jpg`，換圖後跑 `python3 tools/icons.py`。
- `tts321.js`、`bgm321.js`、`spk.css`、`pron321.js` 是各 321 App 共用模組，不在這裡修改。程式一律用 ES5。
- 存檔鍵 `lc321`，快取前綴 `lc321-`，都不可和別的 App 相同。

## 英文版

- 由 `build.py` 最後執行 `tools/build_en.py` 產生 `en/`。譯文在 `src/en/*.txt`，與中文來源**逐行對齊**：改了中文，要同步改同一行。介面字串在 `src/en/ui.tsv`，小智提示詞在 `src/en/sys.txt`。
- 經文用 World English Bible，資料放 `/home/claude/web`（或 `WEB321`），取自 321互動聖經的 `bible.en.*.json`（存成 `law.json` 等）。

貴格會新埔教會・國度321空中團契
