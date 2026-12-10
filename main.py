"""Validate fictional workflow checkpoint chains using sequence numbers, SHA-256 links and canonical JSON payload digests; detect missing or altered records."""
import hashlib,json
def digest(row):
    return hashlib.sha256(json.dumps(row,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode()).hexdigest()
def run(rows):
    if not isinstance(rows,list): raise ValueError('list')
    prev='0'*64; errors=[]
    for n,row in enumerate(rows,1):
        if not isinstance(row,dict) or set(row)!={'seq','previous','payload','digest'}: raise ValueError('schema')
        core={k:row[k] for k in ('seq','previous','payload')}
        if type(row['seq']) is not int or row['seq']!=n: errors.append([n,'sequence'])
        if row['previous']!=prev: errors.append([n,'link'])
        if row['digest']!=digest(core): errors.append([n,'digest'])
        if not isinstance(row['digest'],str): raise ValueError('digest type')
        prev=row['digest']
    return {'records':len(rows),'valid':not errors,'findings':errors}


if __name__ == '__main__':
    import argparse,json
    from pathlib import Path
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    args=parser.parse_args()
    try:
        if not args.input.is_file(): raise ValueError('regular file required')
        with args.input.open('rb') as f: raw=f.read(2000001)
        if len(raw)>2000000: raise ValueError('input too large')
        print(json.dumps(run(json.loads(raw)),indent=2,allow_nan=False))
    except (ValueError,TypeError,KeyError,OverflowError,RecursionError,OSError) as exc:
        parser.exit(2,f'Invalid input: {type(exc).__name__}\n')
