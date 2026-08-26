import argparse,json
from pathlib import Path
from .core import guard

def main():
 p=argparse.ArgumentParser(); p.add_argument('output',type=Path); p.add_argument('schema',type=Path); a=p.parse_args()
 result=guard(a.output.read_text(encoding='utf-8'),json.loads(a.schema.read_text(encoding='utf-8')))
 print(json.dumps(result,indent=2,ensure_ascii=False))
 raise SystemExit(0 if result['valid'] else 2)
if __name__=='__main__': main()
