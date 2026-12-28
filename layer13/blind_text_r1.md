# Mathematical text (definitions and numbered statements only; no proofs)

Throughout $q$ is a prime power with $q\not\equiv1\pmod3$, $F=\mathbb{F}_q$, $E=\mathbb{F}_{q^3}$, $\mathrm{N}$ is the norm of $E/F$, and $\mathrm{PG}(3,q)=\mathrm{PG}(E\oplus F)$ with the point $P=\langle(0,1)\rangle$ and the plane $\pi=\{t=0\}$. The maps $(v,t)\mapsto(av,t)$ with $\mathrm{N} a=1$ form a cyclic group of order $q^2+q+1$; $\Omega$ is the set of lines that miss $P$ and are not in $\pi$. A line $\ell$ of $\Omega$ through $\langle(v_0,1)\rangle$ with direction $d$ has the cubic $U_\ell(\lambda)=\mathrm{N}(v_0+\lambda d)$, which has no root in $F$, and every cubic without a root occurs.

A *Cameron–Liebler line class* with parameter $x$ in $\mathrm{PG}(3,q)$ is a set $\mathcal{L}$ of lines whose characteristic vector lies in the row space of the point–line incidence matrix; equivalently there is a real function $c$ on the points with

$$
\mathbf 1_{\mathcal{L}}(\ell)=\sum_{Q\in\ell}c(Q)\quad\text{for every line }\ell,\qquad \sum_{Q}c(Q)=x.\tag{1}
$$

For a polynomial $f\in F$ put $R_f(u)=\#\{(s,r)\in F^2:f(s,r)=u\}$ and, for a cubic $U$,

$$
N_U(f)=\sum_{\lambda\in F}R_f(U(\lambda))=\#\{(s,r,\lambda)\in F^3:f(s,r)=U(\lambda)\}.
$$

We call $f$ *two-valued* if $N_U(f)$ takes exactly two values $v_1<v_2$ as $U$ runs over the cubics without a root in $F$, and *one-valued* if it is constant. The cubic polynomials $f$ with this property are the subject of the paper.

**Proposition 1.1.** Let $f$ be two-valued with values $v_1<v_2$ and $D=v_2-v_1$. Put $c(\langle(v,1)\rangle)=(v_2/q-R_f(\mathrm{N} v))/D$ for $v\ne0$, $c(\langle(v,0)\rangle)=0$, and choose $c(P)$ so that the lines through $P$ have sum $0$. Then every line has sum $0$ or $1$, and

$$
\sum_{Q\in\ell}c(Q)=\frac{v_2-N_{U_\ell}(f)}{D}\qquad(\ell\in\Omega).
$$

The lines with sum $1$ form a Cameron–Liebler line class contained in $\Omega$, namely $\{\ell\in\Omega:N_{U_\ell}(f)=v_1\}$, with parameter

$$
x=\frac{(q+1)\big((q-1)v_2+q(R_f(0)-q^2)\big)}{D}.
$$

The lines of $\Omega$ with $N_{U_\ell}(f)=v_2$ form the complementary class in $\Omega$, with parameter $q^2-1-x$. A one-valued $f$ gives the empty class or $\Omega$.

Affine substitutions of $(s,r)$ do not change $R_f$. Replacing $f$ by $y_0f$ replaces the class by a *shift* (its image under a map $(v,t)\mapsto(bv,t)$), and a field automorphism applied to the coefficients gives an equivalent class. Adding a constant to $f$ is not an equivalence: it changes which values of $U$ matter. We ask for all two-valued $f$ of degree $3$, up to affine substitutions; scalar multiples are listed together.

The known examples are the following; $\nu$ is a non-square and $g$ a cubic permutation polynomial of $F$ with $g(0)=0$, which up to the equivalences is $s^3-3s^2+3s$ for $3\nmid q$ and $s^3+c_0s$ with $-c_0$ a non-square for $3\mid q$.

- **(E)** $q$ odd: $f=g(s)-sr^2$, a line times a conic; the two values are $q^2-2q$, $q^2$, and $x=(q^2-1)/2$ or $(q+1)(q-3)/2$ for $q\equiv1,3\pmod4$. The twist $g(s)-\nu sr^2$ gives the complementary class in $\Omega$.
- **(F)** $q\equiv2\pmod3$: the norm pencil, with $R_f(u)$ the number of elements of $E$ of trace $1$ and norm $u+1/27$; the two values are $q^2-2q$, $q^2+q$, and $x=(q+1)^2/3$.
- **(E$_2$)** $q=2^k$, $k$ odd: $f=r(s^2+s+r)$ (ordinary type) and $f=s(r^2+sr+1)$ (supersingular type), both with $x=(q+1)(q-2)/2$.

**Theorem 1.2** (census; computation). Let $q\in\{23,27,29,32,41,47,53,59\}$. Every two-valued cubic polynomial over $F_q$ gives one of the classes of (E), (F), (E$_2$), a shift of one, or the complement in $\Omega$ of one. More precisely, in the normal forms of Lemma 2.1 the two-valued polynomials are as in Table 1:

- for $q$ odd the class (E) comes from $3n$ normal forms with three rational points at infinity (type T1) and its twist, the complementary class in $\Omega$, from $n$ normal forms with one rational point at infinity (type T2), all with $D=2q$;
- for $q\equiv2\pmod3$ the norm pencil (F) comes from $n$ normal forms with no rational point at infinity (type T3), with $D=3q$;
- for $q=32$ the supersingular class comes from $3n=93$ normal forms of type T1 and its complement from $n=31$ of type T2, with $D=2q$; the ordinary class and its complement come from the T4 and T5 normal forms ($30752$ T4 and $984064$ T5 in all), with $D=2q$; and the norm pencil from $n=31$ normal forms of type T3, with $D=3q$.

Here $n=q-1$, except that $n=13$ for $q=27$, where $R_f(-u)=R_f(u)$. In Table 1 the bracketed counts of normal forms by type are totals over a class and its complement in $\Omega$.

| $q$ | normal forms | two-valued | classes: parameter (shifts)  |
|---|---|---|---|
| 5 | 5625 | 528 | 12 (4) |
| 8 | 77824 | 5026 | 27 (7), 36 (7) |
| 9 | 557685 | 392 | 40 (4) |
| 11 | 219615 | 450 | 48 (10), 72 (10) |
| 17 | 1753941 | 120 | 108 (16) [T3: 16]; 144 (16) [T1: 48, T2: 16+32]; 144 (4) [T2: 8]; 180 (16) |
| 23 | 7555707 | 110 | 192 (22) [T3: 22]; 240 (22) [T1: 66, T2: 22]; 288; 336 |
| 27 | 389546253 | 52 | 336 (13) [T1: 39, T2: 13]; 392 |
| 29 | 23340273 | 140 | 300 (28) [T3: 28]; 420 (28) [T1: 84, T2: 28]; 420 (28); 540 |
| 32 | 70254592 | 1014971 | 363 (31) [T3: 31]; 495 (31) [T1: 93, T2: 31]; 495 (31) [T4: 30752, T5: 984064]; 528, 528; 660 |
| 41 | 127159245 | 200 | 588 (40) [T3: 40]; 840 (40) [T1: 120, T2: 40]; 840 (40); 1092 |
| 47 | 248863731 | 230 | 768 (46) [T3: 46]; 1056 (46) [T1: 138, T2: 46]; 1152; 1440 |
| 53 | 449757417 | 260 | 972 (52) [T3: 52]; 1404 (52) [T1: 156, T2: 52]; 1404 (52); 1836 |
| 59 | 763393743 | 290 | 1200 (58) [T3: 58]; 1680 (58) [T1: 174, T2: 58]; 1800; 2280 |

*Table 1.* The census. "Normal forms" is the number of normal forms tested, "two-valued" the number of them that are two-valued. A class and its complement in $\Omega$ come from the same polynomials; complements are listed by their parameter only, and the bracketed counts of normal forms by type are totals over the pair. T1–T5 are the types of Lemma 2.1. For $q\equiv1\pmod4$ the complement has the same parameter as the class.

The counts fit the list exactly: the cubic form $sr(s+r)$ has a symmetry group of order $6$ under which a polynomial of type (E) has three images (the choice of the line), a twist has one normal form, and the norm pencil has one. Thus for $q$ odd with $q\ge23$ there are, per scalar multiple, three (E) normal forms, one twist form and, for $q\equiv2\pmod3$, one norm-pencil form, and nothing else; at $q=27$, where $R_f(-u)=R_f(u)$, there are half as many shifts; at $q=32$ the T4/T5 normal forms of the ordinary class are additional.

**Theorem 1.3** (small fields; computation). For $q\in\{5,8,9,11,17\}$ every two-valued cubic polynomial gives a class that is in the census of all classes with this group in, but there are more two-valued polynomials than the list (E), (F), (E$_2$) gives (Table 1). In particular, for $q=17$:

- the class of the first kind (parameter $144$, four shifts) comes from the eight polynomials $s(s^2+3r^2)+br$ with $b$ a non-square, for which the two values are $q^2$ and $q^2+q$;
- the class of type (E) comes, besides the $64$ normal forms with $D=2q$, from $32$ normal forms with one rational point at infinity and $D=q$.

For $q=5$ and $q=9$ the single class found is the class of the first kind, and for $q=8$ and $q=11$ a single pair of classes is found, because the parameters of (E)/(E$_2$) and (F) coincide there.

**Conjecture 1.4.** For every prime power $q\ge23$ with $q\not\equiv1\pmod3$, every two-valued cubic polynomial over $F_q$ gives, up to affine substitutions and scalar multiples, only the classes of (E) and its twist for $q$ odd, of (F) for $q\equiv2\pmod3$, and for $q$ even the classes of the two pencils of (E$_2$) or their twists; that is, at the level of classes the list of Theorem 1.2 is complete.

The conjecture is stated at the level of classes. At $q=32$ a proof of the polynomial-level statement would in addition require sorting the T4 and T5 normal forms of the ordinary class into affine classes, which was not done (Remark 1.6); at the class level the $q=32$ case is covered by Theorem 1.2. No proof is attempted beyond the reduction to normal forms of §2.

**Remark 1.5** (what the census says about the other known classes). The classes with this group for $q\le53$ are those of Table 1 together with the first-kind class $\mathcal{L}_z$ for $q=29,41,53$ (at $q=5,9,17$ the first-kind class is already one of the classes of Table 1). For $q=29,41,53$ the first-kind class does not appear in Table 1, so it is not given by any cubic polynomial in the sense of Proposition 1.1, although for $q=5,9,17$ it is. For $q=29,41,53$ the two classes with parameter $(q^2-1)/2$ in Table 1 are the two orbits of the second kind (orbit sizes $28\leftrightarrow28$, $40\leftrightarrow40$, $52\leftrightarrow52$); they are complements of each other in $\Omega$, and each is the image of a shift of the other under a correlation (checked for all lines at $q=5,11,17,23,29,41,53$ and $q=9,27$). At $q=17$ the two classes with parameter $144$ are $\mathcal{L}_z$ (four shifts) and the class of (E) (sixteen shifts); the class of (E) is the orbit of length $16$, the second kind, and the complement in $\Omega$ of each of the two classes is a shift of it. At $q=5$ and $q=9$ there is a single class with parameter $(q^2-1)/2$, namely $\mathcal{L}_z$, whose complement in $\Omega$ is a shift of it.

**Remark 1.6** (q even). For $q=32$ the class of the ordinary type comes from $30752+984064$ normal forms of the types T4 and T5, where the cubic form has a repeated factor; these were not sorted into affine classes, and in characteristic $2$ the normal forms of these two types are far from unique. The supersingular class comes from $93$ T1 and $31$ T2 normal forms with $D=2q$, and the norm pencil from $31$ T3 normal forms with $D=3q$, as for odd $q$.

**Lemma 2.1** (normal forms). Every cubic polynomial over $F$ is, after an affine substitution and multiplication by a scalar, of the form $f=f_3+f_2+as+br+d$, where $f_3$ is one of

$$
\mathrm{T1}\colon sr(s+r),\quad \mathrm{T2}\colon s\,n(s,r),\quad \mathrm{T3}\colon m(s,r),\quad \mathrm{T4}\colon s^2r,\quad \mathrm{T5}\colon s^3,
$$

with $n$ a fixed irreducible quadratic form and $m$ a fixed irreducible cubic form, and $f_2$ lies in a fixed complement, in the space of quadratic forms, of the span of $\partial f_3/\partial s$ and $\partial f_3/\partial r$.

**Lemma 2.2.** $N_U(f)$ does not change if $U(\lambda)$ is replaced by $U(\kappa\lambda+\kappa')$. Every cubic is brought by such a substitution to the form $\lambda^3+a\lambda+b$ if $3\nmid q$, and to $\lambda^3+a\lambda^2+c$ with $a\ne0$ or $\lambda^3+b\lambda+c$ if $3\mid q$.