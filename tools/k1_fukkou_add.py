"""福高過去問を data/library-k1.json に足す。
python3 tools/k1_fukkou_add.py file名 "タイトル" "note" 考査（1chukan 1kimatsu 2chukan 2kimatsu gakunen） 年度
common.json の nyushi「fukkou」の tests に回がなければ、先に足しておく。"""
import json, re, sys, datetime
from pathlib import Path
p = Path(__file__).resolve().parent.parent / "data/library-k1.json"
s = p.read_text(); d = json.loads(s); f, title, note, kind, year = sys.argv[1:6]
d["updated"] = datetime.date.today().isoformat()
base = {"step": f"k1-fukkou-{kind}", "pages": 2, "note": note, "test": f"fk-r{year}-{kind}"}
d["items"] += [{"file": f + ".pdf", "title": title, **base},
               {"file": f + "_ans.pdf", "title": title + "こたえ", **base, "ans": True}]
ind = len(re.search(r'\n( +)"', s)[1])
p.write_text(json.dumps(d, ensure_ascii=False, indent=ind) + ("\n" if s.endswith("\n") else ""))
