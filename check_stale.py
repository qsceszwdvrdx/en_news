#!/usr/bin/env python3
"""每日檢查：列出超過 N 天的檔案（依檔名日期判斷），刪除過期的語音檔與過舊的新聞紀錄。

- 檢查範圍：news/、news_en/、anki/、docs/（網頁、data、audio）、logs/
- 超過 stale.days 天：刪除 docs/audio/YYYY-MM-DD/ 語音，其他只列報告。
- 超過 stale.delete_news_days 天：刪除該日的所有新聞紀錄（logs 執行記錄保留），並更新 README 與網站。
  單字會保留在永久單字庫 docs/data/vocab.json（不在刪除範圍內）。
- 報告輸出到 logs/stale-files.md。
"""
from __future__ import annotations

import json
import re
import shutil
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import yaml

ROOT = Path(__file__).parent
DATE_RE = re.compile(r"(\d{4}-\d{2}-\d{2})")


def human(n: int) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.0f} {unit}" if unit == "B" else f"{n:.1f} {unit}"
        n /= 1024
    return f"{n} B"


def size_of(p: Path) -> int:
    return p.stat().st_size if p.is_file() else sum(f.stat().st_size for f in p.rglob("*") if f.is_file())


def file_date(p: Path) -> date | None:
    m = DATE_RE.search(p.name)
    try:
        return datetime.strptime(m.group(1), "%Y-%m-%d").date() if m else None
    except ValueError:
        return None


# (類別, 資料夾, glob) —— audio 以「日期資料夾」為單位
TARGETS = [
    ("日報（中文）", "news", "*.md"),
    ("日報（英文）", "news_en", "*.md"),
    ("Anki", "anki", "*.csv"),
    ("網頁", "docs", "2*.html"),
    ("網頁資料", "docs/data", "*.json"),
    ("語音", "docs/audio", "*"),
    ("執行記錄", "logs", "2*.json"),
]


def main() -> int:
    cfg = yaml.safe_load((ROOT / "config.yaml").read_text(encoding="utf-8"))
    sc = cfg.get("stale", {})
    days = int(sc.get("days", 7))
    delete_audio = bool(sc.get("delete_audio", True))
    tz = timezone(timedelta(hours=cfg.get("timezone_offset", 8)))
    today = datetime.now(tz).date()
    cutoff = today - timedelta(days=days)  # 日期早於 cutoff 視為過期

    found = []  # (類別, path, date, size)
    for label, folder, pattern in TARGETS:
        base = ROOT / folder
        if not base.is_dir():
            continue
        for p in sorted(base.glob(pattern)):
            d = file_date(p)
            if d and d < cutoff:
                found.append((label, p, d, size_of(p)))

    deleted, errors = [], []
    audio_dates = set()

    # ---- 刪除超過 delete_news_days 天的新聞紀錄（日報、Anki、網頁、資料、語音；執行記錄 logs 保留）----
    news_days = int(sc.get("delete_news_days", 0) or 0)
    removed_news, removed_dates = [], set()
    if news_days > 0:
        news_cutoff = today - timedelta(days=news_days)
        for label, folder, pattern in TARGETS:
            if folder == "logs":
                continue
            base = (ROOT / folder).resolve()
            if not base.is_dir():
                continue
            for p in sorted(base.glob(pattern)):
                d = file_date(p)
                if not d or d >= news_cutoff:
                    continue
                # 安全檢查：名稱必須以日期開頭，且直接位於該資料夾底下
                if p.resolve().parent != base or not re.match(r"\d{4}-\d{2}-\d{2}(\.|$)", p.name):
                    errors.append(f"略過不安全的路徑: {p}")
                    continue
                try:
                    size = size_of(p)
                    shutil.rmtree(p) if p.is_dir() else p.unlink()
                    removed_news.append((label, p, d, size))
                    removed_dates.add(d.isoformat())
                except Exception as e:  # noqa: BLE001
                    errors.append(f"刪除 {p} 失敗: {e}")
        removed_paths = {p for _, p, _, _ in removed_news}
        found = [f for f in found if f[1] not in removed_paths]
        if removed_dates:
            readme = ROOT / "README.md"
            if readme.exists():  # 從 README 歷史清單拿掉已刪除的日期
                kept = [ln for ln in readme.read_text(encoding="utf-8").splitlines()
                        if not any(ln.startswith(f"- {ds}：") for ds in removed_dates)]
                readme.write_text("\n".join(kept) + "\n", encoding="utf-8")
    if delete_audio:
        audio_root = (ROOT / "docs" / "audio").resolve()
        for label, p, d, size in found:
            if label != "語音" or not p.is_dir():
                continue
            target = p.resolve()
            # 安全檢查：必須是 docs/audio/ 底下、名稱為日期的資料夾
            if target.parent != audio_root or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", target.name):
                errors.append(f"略過不安全的路徑: {p}")
                continue
            try:
                shutil.rmtree(target)
                deleted.append((p.name, size))
                audio_dates.add(p.name)
            except Exception as e:  # noqa: BLE001
                errors.append(f"刪除 {p.name} 失敗: {e}")

    # 音檔刪除後，網頁資料不再引用 mp3（改用瀏覽器內建朗讀），並重建網站
    if audio_dates or removed_dates:
        for ds in audio_dates:
            f = ROOT / "docs" / "data" / f"{ds}.json"
            if f.exists():
                data = json.loads(f.read_text(encoding="utf-8"))
                data["audio"] = {}
                f.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
        try:
            sys.path.insert(0, str(ROOT))
            import site_gen
            site_gen.rebuild_all()
        except Exception as e:  # noqa: BLE001
            errors.append(f"重建網站失敗: {e}")

    # ---- 報告 ----
    deleted_names = {n for n, _ in deleted}
    lines = [
        "# 過期檔案檢查", "",
        f"- 檢查時間（台灣）：{datetime.now(tz).strftime('%Y-%m-%d %H:%M')}",
        f"- 規則：檔名日期早於 {cutoff}（超過 {days} 天）視為過期",
        f"- 自動刪除過期語音：{'開啟' if delete_audio else '關閉'}",
        f"- 過期項目：{len(found)} 個；本次已刪除語音資料夾：{len(deleted)} 個"
        f"（釋出 {human(sum(s for _, s in deleted))}）",
        f"- 刪除新聞紀錄：{f'超過 {news_days} 天（早於 {today - timedelta(days=news_days)}）' if news_days > 0 else '關閉'}"
        f"；本次刪除 {len(removed_news)} 個（{', '.join(sorted(removed_dates)) or '無'}）", "",
    ]
    if removed_news:
        lines += ["## 已刪除的新聞紀錄", "", "| 類別 | 路徑 | 日期 | 大小 |", "| --- | --- | --- | --- |",
                  *[f"| {lb} | `{p.relative_to(ROOT).as_posix()}` | {d} | {human(s)} |" for lb, p, d, s in removed_news], "",
                  "## 其他過期項目", ""]
    if found:
        lines += ["| 類別 | 路徑 | 日期 | 大小 | 處理 |", "| --- | --- | --- | --- | --- |"]
        for label, p, d, size in found:
            rel = p.relative_to(ROOT).as_posix()
            action = "🗑️ 已刪除" if (label == "語音" and p.name in deleted_names) else "僅列出"
            lines.append(f"| {label} | `{rel}` | {d} | {human(size)} | {action} |")
    else:
        lines.append("沒有超過期限的檔案。")
    if errors:
        lines += ["", "## 錯誤", *[f"- {e}" for e in errors]]
    (ROOT / "logs").mkdir(exist_ok=True)
    (ROOT / "logs" / "stale-files.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"[INFO] 過期檔案 {len(found)} 個，已刪除語音 {len(deleted)} 個")
    for e in errors:
        print(f"[WARN] {e}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
