#!/usr/bin/env python3
"""assembler - Assembler for stack-based VM."""
import sys
OP={"push":0,"pop":1,"add":2,"sub":3,"mul":4,"div":5,"mod":6,
"dup":7,"swap":8,"over":9,"rot":10,"jmp":11,"jz":12,"jnz":13,
"eq":14,"lt":15,"gt":16,"not":17,"and":18,"or":19,
"print":20,"halt":21,"store":22,"load":23,"call":24,"ret":25}
def assemble(source):
    lines=[l.strip() for l in source.split("\n") if l.strip() and not l.strip().startswith(";")]
    labels={}; code=[]
    # First pass: find labels
    addr=0
    for line in lines:
        if line.endswith(":"): labels[line[:-1]]=addr
        else:
            parts=line.split()
            addr+=1
            if parts[0].lower() in ("push","jmp","jz","jnz","store","load","call"): addr+=1
    # Second pass: emit bytecode
    for line in lines:
        if line.endswith(":"): continue
        parts=line.split()
        mnemonic=parts[0].lower()
        if mnemonic not in OP: print(f"Unknown: {mnemonic}"); continue
        code.append(OP[mnemonic])
        if len(parts)>1:
            arg=parts[1]
            if arg in labels: code.append(labels[arg])
            else: code.append(int(arg))
    return code
if __name__=="__main__":
    if len(sys.argv)>1:
        with open(sys.argv[1]) as f: source=f.read()
    else:
        source="""
; Fibonacci(10)
push 0
store 0
push 1
store 1
push 10
store 2
loop:
load 0
load 1
add
store 3
load 1
store 0
load 3
store 1
load 2
push 1
sub
store 2
load 2
push 0
gt
jnz loop
load 1
print
halt
"""
    code=assemble(source)
    print(f"Bytecode ({len(code)} bytes): {code}")
    # Run it
    from importlib import import_module
    try:
        sys.path.insert(0,f"{sys.path[0]}/../vm_impl")
        exec(open(f"{sys.path[0]}/../vm_impl/vm_impl.py").read())
    except: pass
