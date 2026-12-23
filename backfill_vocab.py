"""替單字庫（docs/data/vocab.json）裡還沒有「相似詞 / 相反詞」的舊單字補資料，並重新產生網站。

用法：python backfill_vocab.py [--max 150]
每次最多補 --max 個單字（預設 150），分批呼叫 Gemini；補不完的下次再補。需要環境變數 GEMINI_API_KEY。
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import List

import yaml
from pydantic import BaseModel

ROOT = Path(__file__).parent
VOCAB = ROOT / "docs" / "data" / "vocab.json"
BATCH = 50


class Rel(BaseModel):
    word: str
    synonyms: List[str]   # 1–2 個
    antonyms: List[str]   # 0–2 個；沒有明確反義詞就給空陣列


class RelBatch(BaseModel):
    items: List[Rel]


def ask(client, types, model: str, batch: list[dict]) -> dict[str, Rel]:
    lines = "\n".join(f'- {x["w"]} ({x.get("pos", "")}): {x.get("def", "")}' for x in batch)
    prompt = (
        "For each English word below (with part of speech and a simple definition), give the most common 1–2 synonyms "
        "and the most common 1–2 antonyms, matching the given meaning. Use simple, common words (A2–B2). "
        "If a word has no clear antonym, return an empty list for antonyms. Return every word exactly as given.\n\n" + lines
    )
    resp = client.models.generate_content(
        model=model, contents=prompt,
        config=types.GenerateContentConfig(response_mime_type="application/json", response_schema=RelBatch, temperature=0.2),
    )
    parsed = resp.parsed if isinstance(resp.parsed, RelBatch) else RelBatch.model_validate_json(resp.text)
    return {r.word.strip().lower(): r for r in parsed.items}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max", type=int, default=150)
    args = ap.parse_args()

    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        print("[WARN] 未設定 GEMINI_API_KEY，略過補資料", file=sys.stderr)
        return 0
    words = json.loads(VOCAB.read_text(encoding="utf-8"))
    todo = [x for x in words if "ant" not in x][: args.max]
    print(f"[INFO] 還沒有相反詞資料的單字：{sum('ant' not in x for x in words)} 個，本次處理 {len(todo)} 個")
    if not todo:
        return 0

    from google import genai
    from google.genai import types

    cfg = yaml.safe_load((ROOT / "config.yaml").read_text(encoding="utf-8"))
    model = cfg["gemini"]["model"]
    client = genai.Client(api_key=key, http_options=types.HttpOptions(timeout=120_000))

    done = 0
    for i in range(0, len(todo), BATCH):
        batch = todo[i:i + BATCH]
        try:
            got = ask(client, types, model, batch)
        except Exception as ex:  # noqa: BLE001
            print(f"[WARN] 第 {i // BATCH + 1} 批失敗：{ex}", file=sys.stderr)
            continue
        for x in batch:
            r = got.get(x["w"].strip().lower())
            if not r:
                continue
            if not x.get("syn"):
                x["syn"] = [s.strip() for s in r.synonyms[:2] if s.strip()]
            x["ant"] = [s.strip() for s in r.antonyms[:2] if s.strip()]
            done += 1
        print(f"[INFO] 已處理 {min(i + BATCH, len(todo))}/{len(todo)}")
    if done:
        VOCAB.write_text(json.dumps(words, ensure_ascii=False, indent=0), encoding="utf-8")
        import site_gen
        site_gen.rebuild_all()
    print(f"[INFO] 補上 {done} 個單字")
    return 0


if __name__ == "__main__":
    sys.exit(main())
