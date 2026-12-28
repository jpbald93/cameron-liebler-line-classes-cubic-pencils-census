**Eq (1)**
Let $q$ be a prime power with $q\not\equiv1\pmod3$. A *Cameron–Liebler line class* with parameter $x$ in $\mathrm{PG}(3,q)$ is a set $\mathcal{L}$ of lines whose characteristic vector $\mathbf{1}_{\mathcal{L}}$ lies in the row space of the point–line incidence matrix of $\mathrm{PG}(3,q)$. Equivalently, there exists a real-valued function $c$ on the points of $\mathrm{PG}(3,q)$ such that
$$
\mathbf{1}_{\mathcal{L}}(\ell)=\sum_{Q\in\ell}c(Q)\quad\text{for every line }\ell,\qquad \sum_{Q}c(Q)=x.\tag{1}
$$

**Proposition 1.1**
Let $q$ be a prime power with $q\not\equiv1\pmod3$, $F=\mathbb{F}_q$, $E=\mathbb{F}_{q^3}$, $\mathrm{N}$ be the norm of $E/F$, and $\mathrm{PG}(3,q)=\mathrm{PG}(E\oplus F)$ with the point $P=\langle(0,1)\rangle$, the plane $\pi=\{t=0\}$, and $\Omega$ the set of lines that miss $P$ and are not in $\pi$. For a line $\ell\in\Omega$ through $\langle(v_0,1)\rangle$ with direction $d$, let $U_\ell(\lambda)=\mathrm{N}(v_0+\lambda d)$. For a polynomial $f(s,r)$ over $F$, let $R_f(u)=\#\{(s,r)\in F^2:f(s,r)=u\}$ and, for a cubic $U$, let $N_U(f)=\sum_{\lambda\in F}R_f(U(\lambda))=\#\{(s,r,\lambda)\in F^3:f(s,r)=U(\lambda)\}$. 

Suppose $f$ is two-valued, meaning that $N_U(f)$ takes exactly two values $v_1<v_2$ as $U$ runs over the cubics without a root in $F$, and put $D=v_2-v_1$. Define a real function $c$ on the points of $\mathrm{PG}(3,q)$ by setting $c(\langle(v,1)\rangle)=(v_2/q-R_f(\mathrm{N} v))/D$ for $v\ne0$, $c(\langle(v,0)\rangle)=0$, and choosing $c(P)$ so that the lines through $P$ have sum $\sum_{Q\in\ell}c(Q)=0$. Then:
1. For every line $\ell$ in $\mathrm{PG}(3,q)$, the sum $\sum_{Q\in\ell}c(Q)$ is $0$ or $1$, and for every $\ell\in\Omega$,
$$
\sum_{Q\in\ell}c(Q)=\frac{v_2-N_{U_\ell}(f)}{D}\qquad(\ell\in\Omega).
$$
2. The lines with sum $1$ form a Cameron–Liebler line class contained in $\Omega$, namely $\{\ell\in\Omega:N_{U_\ell}(f)=v_1\}$, with parameter
$$
x=\frac{(q+1)\big((q-1)v_2+q(R_f(0)-q^2)\big)}{D}.
$$
3. The lines of $\Omega$ with $N_{U_\ell}(f)=v_2$ form the complementary class in $\Omega$, with parameter $q^2-1-x$.
4. If $f$ is one-valued (meaning $N_U(f)$ is constant as $U$ runs over the cubics without a root in $F$), it gives the empty class or $\Omega$.

**Theorem 1.2**
Let $q\in\{23,27,29,32,41,47,53,59\}$, $F=\mathbb{F}_q$ (also denoted $F_q$), and retain the definitions of $\Omega$, $R_f$, $D$, the classes (E), (F), (E$_2$), shifts (images under $(v,t)\mapsto(bv,t)$), and the normal forms of types T1–T5 from Lemma 2.1. Every two-valued cubic polynomial over $F_q$ gives (via Proposition 1.1) one of the classes of (E), (F), (E$_2$), a shift of one, or the complement in $\Omega$ of one. More precisely, in the normal forms of Lemma 2.1, the two-valued polynomials are distributed as shown in Table 1 and as follows, where $n=q-1$ except that $n=13$ for $q=27$ (where $R_f(-u)=R_f(u)$):
1. For $q$ odd, the class (E) comes from $3n$ normal forms with three rational points at infinity (type T1), and its twist, the complementary class in $\Omega$, comes from $n$ normal forms with one rational point at infinity (type T2), all with $D=2q$.
2. For $q\equiv2\pmod3$, the norm pencil (F) comes from $n$ normal forms with no rational point at infinity (type T3), with $D=3q$.
3. For $q=32$, the supersingular class comes from $3n=93$ normal forms of type T1 and its complement from $n=31$ of type T2, with $D=2q$; the ordinary class and its complement come from the T4 and T5 normal forms ($30752$ of type T4 and $984064$ of type T5 in all), with $D=2q$; and the norm pencil comes from $n=31$ normal forms of type T3, with $D=3q$.
In Table 1, the bracketed counts of normal forms by type are totals over a class and its complement in $\Omega$.

**Table 1**
For $q\in\{5,8,9,11,17,23,27,29,32,41,47,53,59\}$, let "normal forms" be the number of normal forms of Lemma 2.1 tested, and "two-valued" be the number of them that are two-valued. A class and its complement in $\Omega$ come from the same polynomials; complements are listed by their parameter only, and the bracketed counts of normal forms by type (where T1–T5 are the types of Lemma 2.1) are totals over the pair (for $q\equiv1\pmod4$ the complement has the same parameter as the class). The census values are:
$$
\begin{array}{r|r|r|l}
q & \text{normal forms} & \text{two-valued} & \text{classes: parameter (shifts)} \\
\hline
5 & 5625 & 528 & 12\ (4) \\
8 & 77824 & 5026 & 27\ (7),\ 36\ (7) \\
9 & 557685 & 392 & 40\ (4) \\
11 & 219615 & 450 & 48\ (10),\ 72\ (10) \\
17 & 1753941 & 120 & 108\ (16)\ [\mathrm{T3}: 16];\ 144\ (16)\ [\mathrm{T1}: 48,\ \mathrm{T2}: 16+32];\ 144\ (4)\ [\mathrm{T2}: 8];\ 180\ (16) \\
23 & 7555707 & 110 & 192\ (22)\ [\mathrm{T3}: 22];\ 240\ (22)\ [\mathrm{T1}: 66,\ \mathrm{T2}: 22];\ 288;\ 336 \\
27 & 389546253 & 52 & 336\ (13)\ [\mathrm{T1}: 39,\ \mathrm{T2}: 13];\ 392 \\
29 & 23340273 & 140 & 300\ (28)\ [\mathrm{T3}: 28];\ 420\ (28)\ [\mathrm{T1}: 84,\ \mathrm{T2}: 28];\ 420\ (28);\ 540 \\
32 & 70254592 & 1014971 & 363\ (31)\ [\mathrm{T3}: 31];\ 495\ (31)\ [\mathrm{T1}: 93,\ \mathrm{T2}: 31];\ 495\ (31)\ [\mathrm{T4}: 30752,\ \mathrm{T5}: 984064];\ 528,\ 528;\ 660 \\
41 & 127159245 & 200 & 588\ (40)\ [\mathrm{T3}: 40];\ 840\ (40)\ [\mathrm{T1}: 120,\ \mathrm{T2}: 40];\ 840\ (40);\ 1092 \\
47 & 248863731 & 230 & 768\ (46)\ [\mathrm{T3}: 46];\ 1056\ (46)\ [\mathrm{T1}: 138,\ \mathrm{T2}: 46];\ 1152;\ 1440 \\
53 & 449757417 & 260 & 972\ (52)\ [\mathrm{T3}: 52];\ 1404\ (52)\ [\mathrm{T1}: 156,\ \mathrm{T2}: 52];\ 1404\ (52);\ 1836 \\
59 & 763393743 & 290 & 1200\ (58)\ [\mathrm{T3}: 58];\ 1680\ (58)\ [\mathrm{T1}: 174,\ \mathrm{T2}: 58];\ 1800;\ 2280
\end{array}
$$

**Theorem 1.3**
Let $q\in\{5,8,9,11,17\}$. Every two-valued cubic polynomial over $F=\mathbb{F}_q$ gives a Cameron–Liebler line class that is in the census of all classes invariant under the cyclic group of order $q^2+q+1$ of maps $(v,t)\mapsto(av,t)$ with $\mathrm{N} a=1$ ("with this group in"), but there are more two-valued polynomials than the list (E), (F), (E$_2$) gives (as shown in Table 1). In particular:
1. For $q=17$:
   - the class of the first kind (with parameter $144$, four shifts) comes from the eight polynomials $s(s^2+3r^2)+br$ with $b$ a non-square in $F$, for which the two values of $N_U(f)$ are $q^2$ and $q^2+q$;
   - the class of type (E) comes, besides the $64$ normal forms with $D=2q$, from $32$ normal forms with one rational point at infinity and $D=q$.
2. For $q=5$ and $q=9$, the single class found is the class of the first kind.
3. For $q=8$ and $q=11$, a single pair of classes is found, because the parameters of (E)/(E$_2$) and (F) coincide there.

**Conjecture 1.4**
For every prime power $q\ge23$ with $q\not\equiv1\pmod3$, every two-valued cubic polynomial over $F_q$ gives, up to affine substitutions and scalar multiples, only the classes of (E) and its twist for $q$ odd, of (F) for $q\equiv2\pmod3$, and for $q$ even the classes of the two pencils of (E$_2$) or their twists; that is, at the level of classes, the list of Theorem 1.2 is complete.

**Remark 1.5**
Let $q\le53$ be a prime power as in Table 1.
1. The Cameron–Liebler line classes invariant under the cyclic group of order $q^2+q+1$ of maps $(v,t)\mapsto(av,t)$ with $\mathrm{N} a=1$ ("with this group") for $q\le53$ are those of Table 1 together with the first-kind class $\mathcal{L}_z$ for $q=29,41,53$ (for $q=5,9,17$, the first-kind class is already one of the classes of Table 1).
2. For $q=29,41,53$, the first-kind class $\mathcal{L}_z$ does not appear in Table 1, and therefore it is not given by any cubic polynomial in the sense of Proposition 1.1, whereas for $q=5,9,17$ it is.
3. For $q=29,41,53$, the two classes with parameter $(q^2-1)/2$ in Table 1 are the two orbits of the second kind (with orbit sizes $28\leftrightarrow28$, $40\leftrightarrow40$, $52\leftrightarrow52$ respectively); they are complements of each other in $\Omega$, and each is the image of a shift of the other under a correlation (which has been checked for all lines at $q=5,11,17,23,29,41,53$ and $q=9,27$).
4. At $q=17$, the two classes with parameter $144$ are $\mathcal{L}_z$ (four shifts) and the class of (E) (sixteen shifts); the class of (E) is the orbit of length $16$, the second kind, and the complement in $\Omega$ of each of the two classes is a shift of it.
5. At $q=5$ and $q=9$, there is a single class with parameter $(q^2-1)/2$, namely $\mathcal{L}_z$, whose complement in $\Omega$ is a shift of it.

**Remark 1.6**
Let $q=32$. The class of the ordinary type of (E$_2$) comes from $30752+984064$ normal forms of the types T4 and T5 of Lemma 2.1, where the cubic form has a repeated factor; these were not sorted into affine classes, and in characteristic $2$ the normal forms of these two types are far from unique. The supersingular class of (E$_2$) comes from $93$ normal forms of type T1 and $31$ of type T2 with $D=2q$, and the norm pencil (F) comes from $31$ normal forms of type T3 with $D=3q$, as for odd $q$.

**Lemma 2.1**
Let $F=\mathbb{F}_q$ with $q$ a prime power such that $q\not\equiv1\pmod3$. Every cubic polynomial $f(s,r)$ over $F$ is, after an affine substitution of $(s,r)$ and multiplication by a scalar, of the normal form
$$
f=f_3+f_2+as+br+d,
$$
where $a,b,d\in F$, $f_3$ is one of the cubic forms
$$
\mathrm{T1}\colon sr(s+r),\quad \mathrm{T2}\colon s\,n(s,r),\quad \mathrm{T3}\colon m(s,r),\quad \mathrm{T4}\colon s^2r,\quad \mathrm{T5}\colon s^3,
$$
with $n(s,r)$ a fixed irreducible quadratic form over $F$ and $m(s,r)$ a fixed irreducible cubic form over $F$, and $f_2(s,r)$ lies in a fixed complement, in the space of quadratic forms over $F$, of the span of the partial derivatives $\partial f_3/\partial s$ and $\partial f_3/\partial r$.

**Lemma 2.2**
Let $F=\mathbb{F}_q$ with $q$ a prime power such that $q\not\equiv1\pmod3$, $f(s,r)$ be a polynomial over $F$, and $U(\lambda)$ be a cubic polynomial over $F$. The quantity $N_U(f)=\sum_{\lambda\in F}R_f(U(\lambda))$ does not change if $U(\lambda)$ is replaced by $U(\kappa\lambda+\kappa')$ (for $\kappa,\kappa'\in F$, $\kappa\ne 0$). Every cubic $U(\lambda)$ is brought by such a substitution to the form $\lambda^3+a\lambda+b$ (with $a,b\in F$) if $3\nmid q$, and to the form $\lambda^3+a\lambda^2+c$ with $a\ne0$ or $\lambda^3+b\lambda+c$ (with $a,b,c\in F$) if $3\mid q$.

---

### Ambiguities
1. **Notation $f\in F$**: The text writes "For a polynomial $f\in F$ put $R_f(u)=\#\{(s,r)\in F^2:f(s,r)=u\}$", where $f\in F$ is a shorthand for $f\in F[s,r]$.
2. **"Cubic" $U(\lambda)$ and Lemma 2.2**: The text defines $U_\ell(\lambda)=\mathrm{N}(v_0+\lambda d)$ and refers to $U$ as a "cubic". Since $\mathrm{N}(v_0+\lambda d)=\mathrm{N}(d)\lambda^3+\dots$, $U(\lambda)$ has leading coefficient $\mathrm{N}(d)$, which need not be $1$. In Lemma 2.2, substituting $\lambda\mapsto\kappa\lambda+\kappa'$ changes the leading coefficient by $\kappa^3$. For $U$ to be brought to a *monic* cubic form solely by $\lambda\mapsto\kappa\lambda+\kappa'$, the leading coefficient of $U$ must be a cube in $F$ (which holds for all non-zero elements when $q\not\equiv1\pmod3$), and $\kappa$ must be non-zero, though the condition $\kappa\ne0$ is not explicitly written in Lemma 2.2.
3. **Explicit polynomial in (F)**: For the norm pencil (F), the text defines $R_f(u)$ as the number of elements of $E$ of trace $1$ and norm $u+1/27$, without writing an explicit bivariate polynomial $f(s,r)$ in coordinates.
4. **Incomplete reference in Theorem 1.3**: Theorem 1.3 contains the phrase "in the census of all classes with this group in", where the citation or object of the preposition "in" is omitted in the text.
5. **Undefined terms in Theorem 1.3 and Remark 1.5**: The terms "class of the first kind", "$\mathcal{L}_z$", and "orbits of the second kind" are used in Theorem 1.3 and Remark 1.5 without being defined in the text.
6. **Choice of complements and forms in Lemma 2.1**: The exact number of "normal forms" in Table 1 depends on the specific choices of the fixed forms $n, m$, the fixed complement for $f_2$, and whether $d$ (the constant term) or scalar multiples are varied or fixed during the count, which is not fully specified in Lemma 2.1.