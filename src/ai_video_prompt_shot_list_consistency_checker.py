import argparse, re, pathlib
REQ=['subject','camera','duration','style','audio']
def blocks(text):
    parts=re.split(r'\n\s*-{3,}\s*\n|\n\s*##\s+', text); return [p.strip() for p in parts if p.strip()]
def main(argv=None):
    ap=argparse.ArgumentParser(description='Check AI video prompts for shot-list consistency before generation spend.')
    ap.add_argument('shotlist'); args=ap.parse_args(argv)
    text=pathlib.Path(args.shotlist).read_text(encoding='utf-8'); bad=[]
    for n,b in enumerate(blocks(text),1):
        low=b.lower(); miss=[k for k in REQ if k not in low]
        dur=re.findall(r'(\d+)\s*(?:s|sec|seconds)', low); 
        if miss: bad.append((n,'missing '+','.join(miss)))
        if dur and int(dur[0])>12: bad.append((n,'duration over 12s may raise cost'))
    print(f'shots={len(blocks(text))} findings={len(bad)}')
    for n,msg in bad: print(f'shot {n}: {msg}')
    return 1 if bad else 0
if __name__=='__main__': raise SystemExit(main())
