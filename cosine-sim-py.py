#!/usr/bin/env python3
"""Cosine similarity between text documents."""
import re,math,argparse,collections
def vectorize(text): return collections.Counter(re.findall(r'\b\w+\b',text.lower()))
def cosine(a,b):
    keys=set(a)|set(b)
    dot=sum(a.get(k,0)*b.get(k,0) for k in keys)
    na=math.sqrt(sum(v**2 for v in a.values()));nb=math.sqrt(sum(v**2 for v in b.values()))
    return dot/(na*nb) if na and nb else 0
def main():
    p=argparse.ArgumentParser();p.add_argument("file1");p.add_argument("file2")
    a=p.parse_args()
    sim=cosine(vectorize(open(a.file1).read()),vectorize(open(a.file2).read()))
    print(f"Cosine similarity: {sim:.4f}")
if __name__=="__main__": main()
