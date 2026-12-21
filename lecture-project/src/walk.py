import os as _os
ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import sys; sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from scripts import LECTURES
def walk(lec):
    """줄마다 (slide kind, kw, reveal, who, text, say, chap) 목록."""
    out=[]; kind=kw=None; rv=0; chap=""
    for it in lec["script"]:
        if it[0]=="slide":
            kind,kw=it[1],it[2]; rv=0
            if kind=="chapter": chap=f"{kw['n']}장 · {kw['title']}"
            if kind in("cover","toc"): chap=""
            if kind=="summary": chap="정리"
        elif it[0]=="reveal": rv=it[1]
        else: out.append((kind,kw,rv,it[1],it[2],it[3],chap))
    return out
