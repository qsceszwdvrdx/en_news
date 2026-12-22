"""產生語音（edge-tts）與靜態網站（docs/，供 GitHub Pages 發佈）。"""
from __future__ import annotations

import asyncio
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent
DOCS = ROOT / "docs"


# --------------------------------------------------------------------------
# 語音
# --------------------------------------------------------------------------
async def _synth(sem: asyncio.Semaphore, text: str, out: Path, voice: str, rate: str, report: dict) -> None:
    import edge_tts

    async with sem:
        for attempt in range(3):
            try:
                await asyncio.wait_for(edge_tts.Communicate(text, voice, rate=rate).save(str(out)), timeout=60)
                if out.exists() and out.stat().st_size > 500:
                    report["ok"] += 1
                    return
                raise RuntimeError("empty audio")
            except Exception as e:  # noqa: BLE001
                out.unlink(missing_ok=True)
                if attempt == 2:
                    report["failed"] += 1
                    report["errors"].append(f"{out.name}: {re.sub(r'\\s+', ' ', str(e))[:120]}")
                else:
                    await asyncio.sleep(2 * (attempt + 1))


def build_audio(date_str: str, items: list, tts_cfg: dict) -> tuple[dict, dict]:
    """為每則摘要、每個單字與例句產生 MP3。回傳 (檔案對照表, 報告)。
    對照表只包含「成功產生」的檔案；缺的會在網頁上改用瀏覽器內建朗讀。"""
    report = {"enabled": True, "ok": 0, "failed": 0, "skipped": 0, "errors": []}
    outdir = DOCS / "audio" / date_str
    outdir.mkdir(parents=True, exist_ok=True)
    voice, rate = tts_cfg["voice"], tts_cfg.get("summary_rate", "-10%")

    jobs = []  # (key, text, rate)
    for i, it in enumerate(items, 1):
        jobs.append((f"n{i}-summary", it["summary_en"], rate))
        for j, v in enumerate(it["vocab"], 1):
            jobs.append((f"n{i}-w{j}", v["word"], "-15%"))
            jobs.append((f"n{i}-w{j}-ex", v["sentence_en"], "-5%"))

    async def run():
        sem = asyncio.Semaphore(tts_cfg.get("concurrency", 4))
        tasks = []
        for key, text, r in jobs:
            out = outdir / f"{key}.mp3"
            if out.exists() and out.stat().st_size > 500:
                report["skipped"] += 1
                continue
            tasks.append(_synth(sem, text, out, voice, r, report))
        await asyncio.gather(*tasks)

    try:
        import edge_tts  # noqa: F401
        asyncio.run(run())
    except Exception as e:  # noqa: BLE001
        report["errors"].append(f"tts aborted: {e}")
    files = {k: f"audio/{date_str}/{k}.mp3" for k, _, _ in jobs if (outdir / f"{k}.mp3").exists()}
    report["voice"] = voice
    return files, report


# --------------------------------------------------------------------------
# 網站（介面見 site_ui.py）
# --------------------------------------------------------------------------
def build_site(date_str: str, news: list, result_dict: dict, audio: dict) -> None:
    """寫入 docs/data/DATE.json、docs/DATE.html，並重建 docs/index.html。"""
    (DOCS / "data").mkdir(parents=True, exist_ok=True)
    data = {
        "date": date_str,
        "news": [{"source": a["source"], "link": a["link"]} for a in news],
        "items": result_dict["items"],
        "audio": audio,
    }
    (DOCS / "data" / f"{date_str}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    rebuild_all()


def collect_words(days: list) -> list[dict]:
    """彙整所有日期的單字（依單字去重，保留最新一次的解釋）。days 需為新 -> 舊。"""
    words: dict[str, dict] = {}
    for d in days:
        for i, it in enumerate(d["items"], 1):
            for j, v in enumerate(it["vocab"], 1):
                k = v["word"].strip().lower()
                if k not in words:
                    words[k] = {"w": v["word"].strip(), "pos": v["pos"], "kk": v["kk"], "zh": v["meaning_zh"],
                                "def": v["definition_en"], "ex": v.get("sentence_en", ""), "exzh": v.get("sentence_zh", ""),
                                "a": d.get("audio", {}).get(f"n{i}-w{j}", ""), "d": []}
                words[k]["d"].append([d["date"], i])
    return list(words.values())


def load_learned(prune: bool = False, keep: int = 5) -> tuple[int, list[str]]:
    """讀取最新一份「學過了」清單（docs/learned/*.txt，由網站的「同步到 GitHub」建立）。
    回傳 (更新時間 ms, 單字清單)。prune=True 時只保留最新 keep 份。"""
    files = sorted((DOCS / "learned").glob("*.txt"))
    if not files:
        return 0, []
    if prune:
        for f in files[:-keep]:
            f.unlink(missing_ok=True)
    updated, words = 0, []
    for line in files[-1].read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line.startswith("#"):
            m = re.search(r"updated\s+(\d+)", line)
            if m:
                updated = int(m.group(1))
        elif line:
            words.append(line.lower())
    return updated, sorted(set(words))


def update_vocab_archive(days: list) -> list[dict]:
    """永久單字庫 docs/data/vocab.json：累積所有出現過的單字，新聞被刪除後仍保留。
    目前仍存在的日期以最新資料覆蓋；出現日期取聯集。回傳依最近出現日期排序（新 -> 舊）。"""
    path = DOCS / "data" / "vocab.json"
    arch: dict[str, dict] = {}
    if path.exists():
        try:
            for x in json.loads(path.read_text(encoding="utf-8")):
                arch[x["w"].strip().lower()] = x
        except Exception as ex:  # noqa: BLE001
            print(f"[WARN] 讀取 vocab.json 失敗，將重建: {ex}", file=sys.stderr)
    for x in collect_words(days):
        k = x["w"].strip().lower()
        old = arch.get(k, {})
        arch[k] = {**old, **x, "d": old.get("d", []) + x["d"]}
    for x in arch.values():
        seen, dates = set(), []
        for d in sorted(x.get("d", []), key=lambda d: d[0], reverse=True):
            if d[0] not in seen:
                seen.add(d[0])
                dates.append(d)
        x["d"] = dates
        if x.get("a") and not (DOCS / x["a"]).exists():  # 語音已刪除 -> 改用瀏覽器朗讀
            x["a"] = ""
    words = sorted(arch.values(), key=lambda x: x["d"][0][0] if x["d"] else "", reverse=True)
    path.write_text(json.dumps(words, ensure_ascii=False, indent=0), encoding="utf-8")
    return words


def gist_id() -> str:
    """config.yaml 的 vocab_sync.gist_id（跨裝置同步用的私人 Gist）。"""
    try:
        import yaml
        cfg = yaml.safe_load((ROOT / "config.yaml").read_text(encoding="utf-8")) or {}
        return str((cfg.get("vocab_sync") or {}).get("gist_id") or "").strip()
    except Exception:  # noqa: BLE001
        return ""


def load_gist_states(gid: str) -> dict[str, str]:
    """讀取 Gist 裡的單字狀態 {word: "learned" | "new"}；讀不到回傳空 dict。"""
    import os
    import urllib.request

    url = f"https://api.github.com/gists/{gid}"
    tokens = [t for t in (os.environ.get("GITHUB_TOKEN"),) if t] + [None]  # 先用 Actions 的 token（額度較高），失敗再匿名
    for tok in tokens:
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "en-news-vocab"})
        if tok:
            req.add_header("Authorization", f"Bearer {tok}")
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                g = json.load(r)
            f = (g.get("files") or {}).get("learned.json") or {}
            content = f.get("content") or ""
            if f.get("truncated") and f.get("raw_url"):
                with urllib.request.urlopen(urllib.request.Request(f["raw_url"], headers={"User-Agent": "en-news-vocab"}), timeout=20) as r:
                    content = r.read().decode("utf-8")
            words = json.loads(content or "{}").get("words") or {}
            return {k.strip().lower(): ("learned" if (v or {}).get("s") == "learned" else "new") for k, v in words.items()}
        except Exception as ex:  # noqa: BLE001
            if not tok:
                print(f"[WARN] 讀取 Gist 失敗: {ex}", file=sys.stderr)
    return {}


def rebuild_all() -> None:
    import site_ui

    site_ui.GIST_ID = gist_id()

    days = []
    for f in sorted((DOCS / "data").glob("2*.json"), reverse=True):  # 新 -> 舊
        try:
            days.append(json.loads(f.read_text(encoding="utf-8")))
        except Exception as ex:  # noqa: BLE001
            print(f"[WARN] 讀取 {f.name} 失敗: {ex}", file=sys.stderr)
    for k, d in enumerate(days):
        older = days[k + 1]["date"] if k + 1 < len(days) else None
        newer = days[k - 1]["date"] if k > 0 else None
        (DOCS / f"{d['date']}.html").write_text(site_ui.render_day(d, d.get("audio", {}), older, newer), encoding="utf-8")
    index = [(d["date"], [it["title_en"] for it in d["items"]], sum(len(it["vocab"]) for it in d["items"])) for d in days]
    (DOCS / "index.html").write_text(site_ui.render_index(index), encoding="utf-8")
    words = update_vocab_archive(days)
    (DOCS / "words.html").write_text(site_ui.render_words(words, [d["date"] for d in days]), encoding="utf-8")
    (DOCS / "games.html").write_text(site_ui.render_games(words), encoding="utf-8")
    updated, learned = load_learned(prune=True)
    (DOCS / "data" / "learned.json").write_text(json.dumps({"updated": updated, "words": learned}, ensure_ascii=False),
                                                encoding="utf-8")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")


if __name__ == "__main__":  # python site_gen.py：不重新呼叫 API，只用既有資料重建網站
    rebuild_all()
