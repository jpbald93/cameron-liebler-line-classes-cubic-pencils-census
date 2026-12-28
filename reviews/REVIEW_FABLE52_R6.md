**Verdict: minor revision** — I found no false numbered statement and the census numbers reproduce from the supplied logs, but the abstract and one sentence of §2 are wrong as worded, and the verification apparatus disagrees with itself in several places.

**F1 (minor) — header, §3.1, records.** The revision pin is inconsistent.
- The header pins the text in `records/frozen_revision_r6.txt`; §3.1 says "the final text is r5" with "rounds 1–5"; `VERIFICATION.md` and `SUPPLEMENT_ERRATA.md` pin r5; `VERIFICATION.md` §4–5 records only rounds r1–r3 ("round 3 on r3 (final)").
- `LAYER14.md` audits r1, `LAYER15_CLAIMS.md` audits r2, and their reconciliation sections speak of "r3/r4 edits", so no layer record demonstrably covers the text under review.
- `LAYER13_BLIND.md` marks the Theorem 1.2 row "identical (the restatement follows the revised text)" for a sentence its own reconciliation calls superseded.
- "Four model families of three vendors": `VERIFICATION.md` lists two models of one vendor among the four.

Fix: use one revision label everywhere, state which revision each layer and review round actually covered, and re-run the reconciliations on the pinned text.

**F2 (minor) — Abstract.** "have, together with their complements in $\Omega$, the parameters $(q^2-1)/2$, $(q+1)(q-3)/2$, $(q+1)(q-2)/2$ and $(q+1)^2/3$" is false. The complements have parameters $q^2-1-x$ (288 and 336 at $q=23$; 528 and 660 at $q=32$, all in Table 1). Fix: delete "together with their complements in $\Omega$", or add "(their complements have $q^2-1-x$)".

**F3 (minor) — §2, Towards a proof.** "a line times a conic has leading form of type T1, T2 or T4" omits T5: $s(s^2+r)$ is a line times a parabola with leading form $s^3$. The conclusion for the odd $q$ of Theorem 1.2 survives, because T5 has 0 two-valued forms there, but the stated reason is incomplete. At $q=32$, T5 forms do carry the ordinary class. Fix: write "T1, T2, T4 or T5 (T5 has no two-valued form for these $q$)".

**F4 (minor) — `STATEMENT_SHEET.md`, `LAYER14.md` vs §3.3/§3.5.** The sheet says of Lemma 2.2 "`indep_cls.c` does not use it (all monic cubics) and agrees"; LAYER14 row 12 says it "avoids the lemma". The paper (§3.3, §3.5) and the source say the opposite: `indep_cls.c` restricts to monic cubics and canonicalises under translations, so it uses the invariance. The sheet therefore overclaims an independent check of Lemma 2.2. Fix: correct both records to match §3.5, where the only check of the monic reduction is the all-lines geometry on representatives at $q\le23$.

**F5 (minor) — §2 Check (2), Theorem 1.3, Remark 1.5.** The comparison with [B26e, Table 2] has no deposited record.
- §2 correctly calls it "not a program check", but the sheet's second Check (2) row and LAYER14 row 13 cite `check_numbers.py`. That script holds only a hard-coded copy of the paper's own Table 1 and no [B26e] data.
- Three claims rest on this unscripted comparison with an unreviewed preprint: "has the parameter and the number of shifts of a class in that census" (Theorem 1.3); "the base classes … are those of Table 1 together with … $\mathcal{L}_z$" (Remark 1.5); and the non-representation at $q=29,41,53$.

Fix: deposit the [B26e] Table 2 rows (parameter, orbit sizes) for $q\le53$, compare by script, and remove the duplicate, misattributed sheet row.

**F6 (minor) — §3.3, `indep_exact.py`.** Three statements about this script exceed what it does.
- "the complement acts as an involution on the union of direct and complementary orbits": the code tests `comp.get(comp[v]) == v` only when `comp[v]` is itself a direct vector, so complement-added orbits are skipped. `VERIFICATION.md` says "on the direct orbits". The property is true by construction anyway.
- "recomputes the canonical vector of every T line": it takes $v_1,v_2$ from the `cls.c` T line and recomputes only $R$.
- Its docstring claims a class-size comparison with the independent enumeration; the code only prints the sizes.

Fix: reword §3.3 to what is tested and correct the docstring.

**F7 (minor) — §3.3/§3.5, `indep_geom.py`.** Two listed checks are tautologies.
- "the lines of sum $qD$ are exactly $\{N_{U_\ell}(f)=v_1\}$": both sides are sums of the same $R(\mathrm{N}\cdot)$ over the same $q$ affine points (the code even parametrises by $\lambda^3$).
- "the class is invariant under a generator of the norm-1 group": the code tests $w(gv)=w(v)$, which holds because $\mathrm{N}(gv)=\mathrm{N}(v)$.

The real content is: all line sums lie in $\{0,qD\}$ (so non-monic $U_\ell$ give only $v_1,v_2$), the count is $x(q^2+q+1)$, and lines through $P$ sum to 0. Fix: say so. Also, `VERIFICATION.md` calls these "own finite fields" while the script uses `find_cls_mod`, as §3.3 correctly says.

**F8 (minor) — Proposition 1.1, one-valued case.** The proposition and proof are correct; I re-derived the line sums, $c(P)=-S$, the total $(q^2+q)S=x$, the complement, and checked $x=240$ at $q=23$. Two wording points:
- The one-valued material sits outside the statement, and the proof's "Conversely, a one-valued $f$ has $c\equiv0$" is not a converse of anything stated.
- Since $c\equiv0$, a one-valued $f$ yields only the zero weight; the class $\Omega$ comes from the added constant $1/q$, not from $f$. The abstract's "a one-valued $f$ gives only the trivial classes" blurs this.

Fix: add a part (b) to the statement: "if $f$ is one-valued with value $v$ then $R_f(u)=v/q$ for $u\ne0$ and the weight is $0$". The $q=5$ log confirms it (15/5=3, 20/5=4, 25/5=5).

**F9 (informational) — §3.3/§3.5, independence.** The paper discloses the shared design and same-assistant authorship. Three further overlaps should be stated:
- `indep_cls.c` picks $n$ and $m$ by the same search order as `cls.c`.
- It groups classes by the same FNV fingerprint (exactness comes only from `indep_exact.py`, `indep_exact32.c` and `indep_fp32.c`).
- Its "own" modulus coincides with that of `cls.c` at $q=8$ and $32$, and it is said to differ only at $q=9$.

Lemma 2.1's $f_3$ reduction is "checked by no program". A cheap check exists: enumerate all $5^{10}$ cubic polynomials at $q=5$ (and $8^{10}$ at $q=8$) with no normal form and compare the class set and counts.

**F10 (informational) — Theorem 1.2 and (E).** "its twist, the complementary class in $\Omega$" is verified in the deposit only up to shift (canonical vectors). The literal statement has a two-line proof worth printing: for $s\ne0$ the fibre counts are $1\pm\eta((g(s)-u)/s)$, so $R_E(u)+R_{\rm tw}(u)=2(q-1)$ for $u\ne0$, and with $v_2=q^2$, $D=2q$ this gives $c_E+c_{\rm tw}=1/q$. Consistent with the logs: $R(0)$ sums to $4q-2$ (43+47 at $q=23$).

**F11 (informational) — prose vs code.**
- §2 says "`cls.c` compares it by a 64-bit fingerprint, and two polynomials are put in the same class"; `cls.c` only prints the fingerprints and `cluster.py` does the grouping.
- The §2 running-time list omits $q=32$.
- §3.5 repeats "both programs test monic $U$ only" within one sentence; `REPRO.md` §9 has a duplicated line.
- `REPRO.md` §2 keeps a local `out_25_types45_fresh.txt`, which several scripts read by relative path, while §3.5 says the T4/T5 lines "are not shipped". State whether the file is in the deposit.

**F12 (informational) — deposit hygiene.** `indep_geom_23_27.log` (superseded, ends in a traceback) contains an absolute path with an agent identifier (`/home/work/.genteam/agents/agent_…`). Remove the log.

**F13 (informational) — Acknowledgements, references.**
- The AI paragraph names "the Lean proofs and the Python checking scripts" but not the C programs, which §3.3 says the assistant wrote, including `cls.c`.
- "checked each numbered statement against its informal counterpart" has no referent in a paper with no formal statements.
- [GL21] is dated 2022.
- The reference list is not in a consistent order.

**Categories with no issue found.**

- **(A)** Checked:
  - the known examples: values and parameters of (E), (F), (E$_2$) against the pencil logs at all thirteen $q$;
  - Theorem 1.2: every bullet, $n=13$ at $q=27$ (period 13 means $g^{13}=-1$);
  - Theorem 1.3: $s^2+3r^2$ is the first irreducible quadratic at $q=17$, the eight non-squares, the $64+32$ split, the parameter coincidences at $q=5,8,11$, and the invariance of $D/q$;
  - Conjecture 1.4: stated as a conjecture, class-level, and its even-$q$ clause matches what $q=32$ verifies;
  - Remark 1.5 against the fingerprint and shift logs;
  - Remark 1.6: the identity $H=O(r/s+s,s^2)$, the bijection, $R_H=R_O+1-q\mathbf 1_{u=0}$ and $N_U(H)=N_U(O)+q$ re-derived;
  - Lemma 2.1: transitivity for each Galois type, rationality of repeated roots, complement dimensions in characteristic 2, 3 and others, and the existence argument for $X^3+aX^2+b$;
  - Lemma 2.2, and the list of 13 fields and next fields 71, 81, 83, 89;
  - no issue beyond F2, F3, F8.
- **(B)** Checked: field construction, complement choice, $U$ list (irredundant for $p\ne3$, 48/468 vs 32/260 in characteristic 3), early stop, $d$-translation, flag, $W=2520(v_2-qR)/D$, canonical form, period, parameter formula, the `cluster.py` doubling, `MAXQ`; Table 1 against `census_summary.txt`, the `indep_q*` logs and the fullquad logs (13200, 90776, 54450). No issue beyond F11.
- **(C)** Checked: 21/21 hashes, the 56 smoke-test lines (count re-derived), twelve byte-identical outputs plus the $q=32$ composite, the scope of the geometry check (including the accidental second first-kind representative at $q=17$, correctly disclosed), the pencil and shift-only logs, and the §3.5 list. §3.6 is honest. No issue beyond F4–F7.
- **(D)** Checked: ten printed items (Proposition 1.1, Theorems 1.2 and 1.3, Conjecture 1.4, Remarks 1.5 and 1.6, Lemmas 2.1 and 2.2, equation (1), Table 1), no duplicate numbers; all section, subsection, statement and table references resolve; the gate's stale labels 1.5/1.6/1.7 are explained in §4. Every number I checked agrees with `NUMBERS.md`. No issue beyond F1, F4, F5.
- **(E)** Checked: 2 EXISTS-FULL rows cited, 6 EXISTS-PARTIAL rows claimed only in their new parts, and Lemmas 2.1 and 2.2 not claimed; search counts match `SCOUT.md`; coverage limits are stated; the first-kind wording is restricted to "cubic-surface families" and Remark 1.5 is careful. No issue.
- **(F)** Checked: the abstract is about 320 words by my estimate (near the upper limit) with no citations; every reference is cited and vice versa; no host names or version tokens in the paper; British spelling. No issue beyond F2, F13.
- **(G)** Checked: the Theorem 1.2 bullet, Remark 1.6 and Table 1 agree ($30752=2\cdot15376$, $984064=2\cdot492032$, both orientations directly attained). Ordinary → T4/T5 (`b8d3e7`) and supersingular → T1 (`0c02a0`) are supported by `indep_pencils.log`, and the T1/T2 complement pairing by `indep_fp32_q32.log`. No issue.
- **(H)** Checked: §5 states plainly what is computed and what is proved, that Conjecture 1.4 is unproved, that there is no Lean core, the dependence on unreviewed preprints, and that names are identified by parameter and shift count only. No issue.