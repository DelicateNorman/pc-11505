"""Finite diagnostics for the gap proof. Python 3 standard library."""
from itertools import product
from collections import Counter
from math import comb
from fractions import Fraction as Q
import random

def need(x):
    if not x:raise ArithmeticError('consistency check failed')

# Stack bits encode one or zero sleep attempts in each run, then a jump.
def emit(m,bits):
    if not m:return 0
    return m-((bits>>(m-1))&1)

def grid():
    # For two sites, k<=3, the entering threshold cannot exceed 5.
    count=bad_sign=bad_coin=bad_clamp=0
    for a,b in product(range(3),repeat=2):
        for l,r in product(range(32),range(16)):
            tab=[emit(b+emit(a+i,l),r) for i in range(6)]
            need(tab==sorted(tab))
            def dual(k,style=''):
                for eta,bits in [(b,r),(a,l)]:
                    if k<=0:return 0
                    flip=(bits>>(k if style=='next' else k-1))&1
                    k+=(-flip if style=='sign' else flip)-eta
                return max(k,0)
            for k in [1,2,3]:
                pos=next(i for i,v in enumerate(tab) if v>=k)
                need(dual(k)==pos)
                need((dual(k)>dual(k-1))==(k-1 in tab))
                bad_sign+=dual(k,'sign')!=pos
                bad_coin+=dual(k,'next')!=pos
                # Killing an upper path when the lower one dies is not valid.
                bad_clamp+=(dual(k-1)==0 and dual(k)>0)
                count+=1
    print('ranged two-site thresholds',count)
    print('wrong sign, wrong coin and paired killing disagreements',bad_sign,bad_coin,bad_clamp)
    need(min(bad_sign,bad_coin,bad_clamp)>0)

def reflection():
    # Full recursions for the joint survival and endpoint probabilities.
    b=Counter({1:1})
    for n in range(1,161):
        c=Counter()
        for j,v in b.items():
            c[j+1]+=v
            if j>1:c[j-1]+=v
        b=c
        for j in range(1,n+2):
            true=0 if (n+j-1)%2 else comb(n,(n+j-1)//2)-comb(n,(n+j+1)//2)
            need(b[j]==true)
    print('simple-walk reflection rows',n)

def sums():
    # Conditional on unequal coins the two signs have exactly equal mass.
    for p in (Q(1,100),Q(1,2),Q(9,10),Q(999,1000)):
        joint=Counter()
        for a,b in product((0,1),repeat=2):
            joint[a+b,b-a]+=p**(a+b)*(1-p)**(2-a-b)
        need(joint[1,1]==joint[1,-1]>0)
        need(sum(v for (n,g),v in joint.items() if g)==2*p*(1-p))
        s=p*(2-p)
        need(s**2-p**2>0)
        need(sum((1+g)*v for (n,g),v in joint.items())==1)
    print('exact coin and covariance controls',4)

def pending():
    # Arbitrary partial topplings, then stop external input and stabilize.
    # The original stacks, not fresh stacks, determine the terminal value.
    rng=random.Random(11505)
    tests=disagree=0
    for size in range(1,11):
        for _ in range(150):
            orig=[rng.randrange(4) for _ in range(size)]
            stacks=[]
            for _ in range(size):
                row=[]
                for _ in range(sum(orig)+12): row.extend([0]*rng.randrange(4)+[1])
                stacks.append(row)
            def final(extra):
                for row,m in zip(stacks,orig):
                    q=0
                    for mark in row:
                        if not extra+m-q or (extra+m-q==1 and mark==0):break
                        q+=mark
                    extra=q
                return extra
            x=orig[:]
            pos=[0]*size;incoming=out=0
            def add(j):x[j]=abs(x[j])+1
            def use(j):
                nonlocal out
                mark=stacks[j][pos[j]]
                pos[j]+=1
                if mark:
                    x[j]-=1
                    if j+1<size:add(j+1)
                    else:out+=1
                elif x[j]==1:x[j]=-1
            for _ in range(rng.randrange(50)):
                opts=[j for j in range(size) if x[j]>0]
                if incoming<10:opts.append(-1)
                if not opts:break
                j=rng.choice(opts)
                if j==-1:add(0);incoming+=1
                else:use(j)
            target=final(incoming)
            disagree+=(target!=out+sum(map(abs,x)))
            while any(z>0 for z in x):
                use(rng.choice([j for j in range(size) if x[j]>0]))
            need(out==target)
            tests+=1
    print('partial-history continuations',tests,'incorrect all-mass exits rejected',disagree)
    need(disagree>0)

if __name__=='__main__':
    grid();reflection();sums();pending()
