#!/usr/bin/env python3
"""Shamir's Secret Sharing Scheme over GF(p)."""
import sys,random

PRIME=2**127-1  # Mersenne prime

def make_shares(secret,n,k,prime=PRIME,seed=42):
    rng=random.Random(seed)
    coeffs=[secret]+[rng.randint(1,prime-1) for _ in range(k-1)]
    def eval_poly(x):
        result=0
        for i,c in enumerate(coeffs):result=(result+c*pow(x,i,prime))%prime
        return result
    return[(i,eval_poly(i)) for i in range(1,n+1)]

def recover_secret(shares,prime=PRIME):
    k=len(shares);secret=0
    for i,(xi,yi) in enumerate(shares):
        num=den=1
        for j,(xj,_) in enumerate(shares):
            if i!=j:
                num=(num*(-xj))%prime
                den=(den*(xi-xj))%prime
        secret=(secret+yi*num*pow(den,prime-2,prime))%prime
    return secret

def main():
    if len(sys.argv)>1 and sys.argv[1]=="--test":
        secret=123456789
        shares=make_shares(secret,5,3)  # 5 shares, need 3
        assert len(shares)==5
        # Any 3 shares reconstruct
        assert recover_secret(shares[:3])==secret
        assert recover_secret(shares[1:4])==secret
        assert recover_secret(shares[2:5])==secret
        assert recover_secret([shares[0],shares[2],shares[4]])==secret
        # 2 shares NOT enough (overwhelmingly likely different)
        assert recover_secret(shares[:2])!=secret
        print("All tests passed!")
    else:
        secret=42;shares=make_shares(secret,5,3)
        print(f"Secret: {secret}")
        print(f"Shares: {shares[:3]}")
        print(f"Recovered: {recover_secret(shares[:3])}")
if __name__=="__main__":main()
