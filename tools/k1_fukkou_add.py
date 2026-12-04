"""福高過去問を data/library-k1.json に足す。python3 tools/k1_fukkou_add.py file名 "タイトル" "note"（今年度の分より前に、足した順で入る）"""
import json, re, sys, datetime
from pathlib import Path
p = Path(__file__).resolve().parent.parent / "data/library-k1.json"
s = p.read_text(); d = json.loads(s); f, title, note = sys.argv[1:4]
d["updated"] = datetime.date.today().isoformat() if len(sys.argv) < 5 else sys.argv[4]
i = next(i for i, it in enumerate(d["items"]) if it["file"].startswith("k1_fukkou_r8"))
new = [{"file": f + ".pdf", "step": "k1-fukkou-teiki", "title": title, "pages": 2, "note": note},
       {"file": f + "_ans.pdf", "step": "k1-fukkou-teiki", "title": title + "こたえ", "pages": 2, "note": note, "ans": True}]
d["items"][i:i] = new
ind = len(re.search(r'\n( +)"', s)[1])
p.write_text(json.dumps(d, ensure_ascii=False, indent=ind) + ("\n" if s.endswith("\n") else ""))
