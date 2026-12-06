// SCRIPT: KIMI_POLYUTILS_01
// GF(2)[x] helpers: division, gcd, Rabin irreducibility, primitivity of x.
static int deg64(uint64_t a){ int d=-1; while(a){ a>>=1; d++; } return d; }
static uint64_t polymod(uint64_t a, uint64_t p){
    int dp = deg64(p);
    while(a && deg64(a) >= dp) a ^= p << (deg64(a)-dp);
    return a;
}
static uint64_t polygcd(uint64_t a, uint64_t b){
    while(b){ uint64_t r = polymod(a,b); a=b; b=r; }
    return a;
}
static uint64_t poly_sqmod(uint64_t a, uint64_t p){
    // (a)^2 mod p, computed by squaring bits then reducing
    uint64_t r = 0;
    for(int j=0;j<32;j++) if((a>>j)&1) r ^= (uint64_t)1 << (2*j); // may exceed 63 bits for deg>31; degrees <=30 fine
    return polymod(r,p);
}
static uint64_t clmul(uint64_t a, uint64_t b){ uint64_t r=0; while(b){ if(b&1) r^=a; b>>=1; a<<=1; } return r; }
static uint64_t poly_mulmod(uint64_t a, uint64_t b, uint64_t p){ return polymod(clmul(a,b), p); }
static uint64_t poly_powmod_x(uint64_t e, uint64_t p){
    // x^e mod p
    int dp = deg64(p);
    uint64_t r = 1, b = 2; // b = x
    while(e){ if(e&1) r = polymod(clmul(r,b), p); b = polymod(clmul(b,b),p); e >>= 1; }
    return r;
}
static int is_irreducible(uint64_t p, int n, const uint64_t *prime_divs_n, int npn){
    // Rabin: x^{2^n} = x mod p, and gcd(x^{2^{n/r}} - x, p) = 1 for primes r|n
    if(poly_powmod_x(((uint64_t)1<<n), p) != 2) return 0;
    for(int i=0;i<npn;i++){
        uint64_t e = ((uint64_t)1) << (n / (int)prime_divs_n[i]);
        uint64_t h = poly_powmod_x(e, p) ^ 2;
        uint64_t g = polygcd(h, p);
        if(deg64(g) != 0) return 0;
    }
    return 1;
}
