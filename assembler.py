#!/usr/bin/env python3
"""Simple assembler: mnemonics to bytecode."""
import sys
OPS={'NOP':0,'PUSH':1,'POP':2,'ADD':3,'SUB':4,'MUL':5,'DIV':6,
     'DUP':7,'SWAP':8,'PRINT':9,'HALT':10,'JMP':11,'JZ':12,'JNZ':13,
     'LOAD':14,'STORE':15,'CALL':16,'RET':17,'CMP':18}
HAS_ARG={'PUSH','JMP','JZ','JNZ','LOAD','STORE','CALL'}
def assemble(lines):
    labels={}; code=[]; pc=0
    # First pass: collect labels
    for line in lines:
        line=line.split(';')[0].strip()
        if not line: continue
        if line.endswith(':'): labels[line[:-1]]=pc; continue
        parts=line.split(); pc+=1
        if parts[0].upper() in HAS_ARG: pc+=1
    # Second pass: emit
    for line in lines:
        line=line.split(';')[0].strip()
        if not line or line.endswith(':'): continue
        parts=line.split(); op=parts[0].upper()
        code.append(OPS.get(op,0))
        if op in HAS_ARG:
            arg=parts[1] if len(parts)>1 else '0'
            code.append(labels.get(arg,int(arg)))
    return code
lines=open(sys.argv[1]).readlines() if len(sys.argv)>1 else sys.stdin.readlines()
bytecode=assemble(lines)
print(f"Bytecode ({len(bytecode)} bytes): {bytecode}")
