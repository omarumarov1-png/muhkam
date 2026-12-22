# -*- coding: utf-8 -*-
"""Audio guard: every sentence a lesson can speak must have a recording.

For every course registered in app.js: each text the app speaks (same
collector the generators use) needs a manifest entry, and every manifest
entry's file must exist. Exit 1 on any gap, so a course can't ship with
silent sentences again. Courses with no TTS voice anywhere are listed in
NO_AUDIO (the app then simply skips their listening exercises).

  python3 scripts/check-audio.py            # all courses
  python3 scripts/check-audio.py tajik      # one course
Fix gaps with scripts/course-tools/gen_missing_audio.py or gen_missing_voicebox.py.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "course-tools"))
from gen_missing_audio import course_texts, ROOT  # noqa: E402

NO_AUDIO = {"kabardian"}  # no Kabardian voice exists in MMS, Edge, Voicebox or on devices


def main():
    src = open(os.path.join(ROOT, "app.js"), encoding="utf-8").read()
    regs = re.findall(r'\{ id: "(\w+)", file: "[^"]+"(?:, audioManifest: "([^"]+)")?', src)
    only = set(sys.argv[1:])
    bad = 0
    for cid, man in regs:
        if only and cid not in only:
            continue
        if cid in NO_AUDIO:
            print(f"  {cid:10} no voice exists -- listening exercises are skipped in the app")
            continue
        if not man:
            print(f"✗ {cid:10} has no audioManifest in app.js"); bad += 1; continue
        mpath = os.path.join(ROOT, man)
        if not os.path.exists(mpath):
            print(f"✗ {cid:10} {man} does not exist"); bad += 1; continue
        m = json.load(open(mpath, encoding="utf-8"))
        texts = course_texts(cid)
        missing = sorted(t for t in texts if t not in m)
        d = os.path.dirname(mpath)
        nofile = sorted(t for t in texts if t in m and not os.path.exists(os.path.join(d, m[t]["file"])))
        if missing or nofile:
            bad += 1
            print(f"✗ {cid:10} {len(texts)} sentences: {len(missing)} not recorded, {len(nofile)} recordings missing on disk")
            for t in (missing + nofile)[:3]:
                print("      ", t)
        else:
            print(f"✓ {cid:10} {len(texts)} sentences, all recorded")
    if bad:
        print(f"\n{bad} course(s) would play silent sentences.")
        sys.exit(1)


if __name__ == "__main__":
    main()
