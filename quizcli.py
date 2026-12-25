#!/usr/bin/env python3
"""quizcli - aplikasi kuis terminal dari file JSON dengan acak urutan dan simpan skor."""

import argparse
import json
import os
import random
from datetime import datetime
from typing import Callable, Dict, List, Optional


def load_questions(path: str) -> List[Dict]:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list):
        raise ValueError("File soal harus berupa array JSON")
    return data


def save_score(score_file: str, player: str, score: int, total: int) -> List[Dict]:
    history: List[Dict] = []
    if os.path.exists(score_file):
        with open(score_file, "r", encoding="utf-8") as f:
            history = json.load(f)
    history.append(
        {
            "player": player,
            "score": score,
            "total": total,
            "percent": round((score / total) * 100.0, 1) if total > 0 else 0.0,
            "timestamp": datetime.now().isoformat(timespec="seconds"),
        }
    )
    with open(score_file, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2, ensure_ascii=False)
    return history


def run_quiz(
    questions: List[Dict],
    input_fn: Callable[[str], str] = input,
    print_fn: Callable[[str], None] = print,
    seed: Optional[int] = None,
) -> int:
    rng = random.Random(seed)
    pool = list(questions)
    rng.shuffle(pool)

    score = 0
    for idx, q in enumerate(pool, start=1):
        print_fn(f"\n[{idx}/{len(pool)}] {q['question']}")
        options = list(q["options"])
        for i, opt in enumerate(options, start=1):
            print_fn(f"  {i}. {opt}")
        ans_raw = input_fn("Jawaban (nomor): ").strip()
        try:
            ans_idx = int(ans_raw) - 1
            chosen = options[ans_idx]
        except (ValueError, IndexError):
            chosen = None

        if chosen == q["answer"]:
            print_fn("  Benar!")
            score += 1
        else:
            print_fn(f"  Salah. Jawaban benar: {q['answer']}")
    return score


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Aplikasi kuis terminal.")
    parser.add_argument("questions", help="Path file JSON soal")
    parser.add_argument("--player", default="Pemain", help="Nama pemain")
    parser.add_argument("--scores", default="skor.json", help="File penyimpanan skor")
    parser.add_argument("--seed", type=int, default=None, help="Seed pengacakan soal")
    args = parser.parse_args(argv)

    questions = load_questions(args.questions)
    score = run_quiz(questions, seed=args.seed)
    save_score(args.scores, args.player, score, len(questions))
    print(f"\nSkor akhir {args.player}: {score}/{len(questions)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
