# Ossetian course — sources and licences

| Source | What we used | Licence |
|---|---|---|
| Tatoeba (tatoeba.org) | ~870 sentences by contributors who list Ossetian as their native language (grechka1, Madina12, Snezha_a, MadinaM, Alikovafatima, roomit) — A1–B1+ lessons | CC BY 2.0 FR |
| GATITOS (Google, `google/smol` on Hugging Face) | 88 everyday phrases, professional translations — A1 "Conversation Phrases" | CC BY 4.0 |
| Universal Declaration of Human Rights, official Ossetian translation (OHCHR; text via the UDHR in Unicode project) | articles 1, 3, 6, 9, 12, 13, 17, 24, 26 — three B1+ readings | UN text, free to reproduce |
| Ossetian Wikipedia (via OPUS "wikimedia" os-ru) | six sentences — B1+ readings "The Transkam Road", "The Caucasian Wildcat" | CC BY-SA 4.0 |

Every sentence was reviewed by hand. Sentences whose Russian does not match the Ossetian,
misspellings, and rude or violent content were dropped; we never rewrite someone else's
Ossetian. The English is our own translation of the Ossetian (Russian used only as a guide).

Files: `tatoeba_pairs_all.json` (A1–B1), `tatoeba_pairs_b1p.json` (B1+), `gatitos_phrases.tsv`.
Pipeline: `scripts/ossetian-tools/` — tatoeba_candidates.py → clean_2026_12.py →
restructure_2026_12.py → fix_topics_2026_12.py → extend_2026_12.py → scripts/build-ossetian-course.py.
Raw downloads are not committed: https://downloads.tatoeba.org/exports/per_language/oss/,
https://huggingface.co/datasets/google/smol (gatitos/en_os.jsonl), https://github.com/eric-muller/udhr,
https://opus.nlpl.eu (wikimedia os-ru).
