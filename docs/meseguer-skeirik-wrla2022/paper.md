# On Ground Convergence and Completeness of Conditional Equational Program Hierarchies

José Meseguer and Stephen Skeirik

K. Bae (Ed.): WRLA 2022, LNCS 13252, pp. 191–211, 2022.
https://doi.org/10.1007/978-3-031-12441-9_10

**Abstract.** Both complete definition of functions by equations and determinism (i.e., evaluation to a unique result), are fundamental correctness properties of equational programs. But for expressive functional languages supporting conditional equations, types and subtypes and rewriting modulo axioms, proof methods for verifying such properties under general conditions are currently quite limited. This work proposes a hierarchical proof methodology where both properties are simultaneously verified in a hierarchical manner under termination assumptions.

## 1 Introduction

Equational programs define functions by means of equations. Such programs may be faulty in various ways. A common problem is *lack of complete definition*, that is, for a specific concrete input the program cannot be evaluated to concrete data. This is called lack of *sufficient completeness*. Maude [7] color codes unevaluated function symbols in the result of an evaluation to alert the user when this happens. A more subtle problem is *lack of determinism*. For any input, a terminating equational program should evaluate to a *unique result*. Lack of determinism may not be detected at runtime, since a functional expression will evaluate to *some* result following a given evaluation strategy that *assumes* such determinism.

These two properties, completeness and determinism, are fundamental for program correcteness and are assumed when proving many other properties, for example by inductive theorem proving. For expressive equational languages supporting conditional equations, types and subtypes and rewriting modulo axioms like associativity and/or commutativity and/or identity such as OBJ [19], CafeOBJ [15] and Maude [7], decision procedures ensuring these properties only exist for restricted program classes of *unconditional*, terminating programs not involving associative but noncommutative axioms. For them: (i) joinability of critical pairs (see, e.g., [9]) ensures determinism; and (ii) equational tree automata methods can check sufficient completeness if lefthand sides of equational definitions are left-linear [25]. Even under those restrictions, checking (i) is only a *sufficient* condition for determinism. This is because only a weaker condition, namely, *ground joinability* of critical pairs is needed, since an equational program only executes *concrete* inputs, i.e., ground terms. There are many perfectly fine equational programs whose critical pairs are ground joinable but not joinable. For a good example, see the equational definition of finitary set theory in [12]. Alas, ground joinability of critical pairs is an *undecidable* property [28]. Checking completeness and determinism of function definitions becomes much harder for *conditional* specifications, where both checks are undecidable. But this does not make the need to ensure these fundamental properties any less pressing.

Ground joinability of critical pairs is called *ground confluence*, and, under the assumption of operational termination, *ground convergence*. As further discussed in Sect. 4, a lot of work has been done on proof methods for both sufficient completeness, e.g., [5, 8, 22–25, 27, 29, 30, 39, 42, 44] and ground confluence, e.g., [1, 3, 4, 12, 14, 16, 17, 28, 41, 46]. However, for *equational order-sorted conditional programs modulo axioms*, the only prior work we are aware of is that in [39] and [12]. This paper develops new proof methods for both completeness and ground convergence of such programs. For ground convergence it further advances the ideas in [12]. Two key features of our proof methodology are that: (i) sufficient completeness and ground convergence proofs help and depend on each other; and (ii) the proof methods are *hierarchical* and therefore incremental: proofs are obtained by climbing up a tower of theory inclusions.

## 2 Preliminaries

We assume familiarity with the notions of an order-sorted signature $\Sigma$ on a poset of sorts $(S, \leq)$, an order-sorted $\Sigma$-algebra $A$, and the term $\Sigma$-algebras $T_\Sigma$ and $T_\Sigma(X)$ for $X$ an $S$-sorted set of variables. We also assume familiarity with the notions of: (i) $\Sigma$-homomorphism $h : A \to B$ between $\Sigma$-algebras $A$ and $B$, so that $\Sigma$-algebras and $\Sigma$-homomorphisms form a category $\mathbf{OSAlg}_\Sigma$; (ii) order-sorted (i.e., sort-preserving) substitution $\theta$, its domain $\mathit{dom}(\theta)$ and range $\mathit{ran}(\theta)$, and its application $t\theta$ to a term $t$; (iii) *preregular* order-sorted signature $\Sigma$, i.e., a signature such that each term $t$ has a least sort, denoted $ls(t)$; (iv) the set $\widehat{S} = S/(\geq \cup \leq)^+$ of *connected components* of a poset $(S, \leq)$ viewed as a DAG; and (v) for $A$ a $\Sigma$-algebra, the set $A^s$ of its elements of sort $s \in S$, and the set $A_{[s]} = \bigcup_{s' \in [s]} A^{s'}$ of all elements in a connected component $[s] \in \widehat{S}$. We furthermore assume that all signatures $\Sigma$ have *non-empty sorts*, i.e., $T_{\Sigma,s} \neq \emptyset$ for each $s \in S$. $[A \to B]$ denotes the $S$-*sorted functions* from $A$ to $B$. These notions are explained in [18, 36]. The material below is adapted from [34, 37].

**Order-Sorted Algebra and $E$-Unification.** An OS *equational theory* is a pair $\mathcal{T} = (\Sigma, E)$, with $E$ a set of (possibly conditional) $\Sigma$-equations. $\mathbf{OSAlg}_{(\Sigma,E)}$ denotes the full subcategory of $\mathbf{OSAlg}_\Sigma$ with objects those $A \in \mathbf{OSAlg}_\Sigma$ such that $A \models E$, called the $(\Sigma,E)$-*algebras*. $\mathbf{OSAlg}_{(\Sigma,E)}$ has an *initial algebra* $T_{\Sigma/E}$ [36]. If $\mathcal{E} = (\Sigma, E)$, $T_{\mathcal{E}}$ abbreviates $T_{\Sigma/E}$. For $\Sigma$ an OS-signature, $\mathit{Form}(\Sigma)$ denotes the set of its first-order formulas, whose atoms are $\Sigma$-equations. Given $\mathcal{T} = (\Sigma, E)$ and $\varphi \in \mathit{Form}(\Sigma)$, we call $\varphi$ *$\mathcal{T}$-valid*, written $E \models \varphi$, iff $A \models \varphi$ for all $A \in \mathbf{OSAlg}_{(\Sigma,E)}$. We call $\varphi$ *$\mathcal{T}$-satisfiable* iff there exists $A \in \mathbf{OSAlg}_{(\Sigma,E)}$ with $\varphi$ satisfiable in $A$; that is, there exists an *assignment* $a$, i.e., an $S$-sorted function $a \in [fv(\varphi) \to A]$ with $fv(\varphi)$ the free variables of $\varphi$, such that $A, a \models \varphi$. Note that $\varphi$ is *$\mathcal{T}$-valid* iff $\neg\varphi$ is *$\mathcal{T}$-unsatisfiable*. The inference system in [36] is *sound and complete* for OS equational deduction, i.e., for any OS equational theory $(\Sigma, E)$, and $\Sigma$-equation $u = v$ we have an equivalence $E \vdash u = v \Leftrightarrow E \models u = v$. Deducibility $E \vdash u = v$ is abbreviated as $u =_E v$, called *$E$-equality*. An *$E$-unifier* of a system of $\Sigma$-equations, i.e., of a conjunction $\phi = u_1 = v_1 \wedge \dots \wedge u_n = v_n$ of $\Sigma$-equations, is a substitution $\sigma$ such that $u_i\sigma =_E v_i\sigma$, $1 \leq i \leq n$. An *$E$-unification algorithm* for $(\Sigma, E)$ is an algorithm generating a *complete set* of *$E$-unifiers* $\mathit{Unif}_E(\phi)$ for any system of $\Sigma$-equations $\phi$, where “complete” means that for any *$E$-unifier* $\sigma$ of $\phi$ there is a $\tau \in \mathit{Unif}_E(\phi)$ and a substitution $\rho$ such that $\sigma =_E (\tau\rho)|_{\mathit{dom}(\sigma) \cup \mathit{dom}(\tau)}$, where $=_E$ here means that for any variable $x$ we have $x\sigma =_E x(\tau\rho)|_{\mathit{dom}(\sigma) \cup \mathit{dom}(\tau)}$. The algorithm is *finitary* if it always terminates with a *finite set* $\mathit{Unif}_E(\phi)$ for any $\phi$. Given a set of equations $B$ used for deduction modulo $B$, a preregular OS signature $\Sigma$ is called *$B$-preregular*[^1] iff for each $u = v \in B$ and substitutions $\rho$, $ls(u\rho) = ls(v\rho)$.

**Convergent Theories and Sufficient Completeness.** Given an order-sorted equational theory $\mathcal{E} = (\Sigma, E \cup B)$, where $B$ is a collection of associativity and/or commutativity and/or identity axioms and $\Sigma$ is *$B$-preregular*, we can associate to it a corresponding *rewrite theory* [35] $\vec{\mathcal{E}} = (\Sigma, B, \vec{E})$ by orienting the equations $E$ as left-to-right rewrite rules. That is, each $(u = v) \in E$ is transformed into a rewrite rule $u \to v$. For simplicity we recall here the case of unconditional equations. Since in this work we will consider *conditional* theories $\vec{\mathcal{E}}$, we refer to [32] for full details on the general definition of convergent theory. The main purpose of the rewrite theory $\vec{\mathcal{E}}$ is to reduce the complex bidirectional reasoning with equations to the much simpler unidirectional reasoning with rules under suitable assumptions. We assume familiarity with the notion of subterm $t|_p$ of $t$ at a term position $p$ and of term replacement $t[w]_p$ of $t|_p$ by $w$ at position $p$ (see, e.g., [9]). The rewrite relation $t \to_{\vec{E},B} t'$ holds iff there is a subterm $t|_p$ of $t$, a rule $(u \to v) \in \vec{E}$ and a substitution $\theta$ such that $u\theta =_B t|_p$, and $t' = t[v\theta]_p$. We denote by $\to^*_{\vec{E},B}$ the reflexive-transitive closure of $\to_{\vec{E},B}$. For $\vec{\mathcal{E}}$ unconditional, the convergence requirements are as follows (see [32] for $\vec{\mathcal{E}}$ conditional): (i) $vars(v) \subseteq vars(u)$; (ii) *sort-decreasingness*: for each substitution $\theta$, $ls(u\theta) \geq ls(v\theta)$; (iii) *strict $B$-coherence*: if $t_1 \to_{\vec{E},B} t'_1$ and $t_1 =_B t_2$ then there exists $t_2 \to_{\vec{E},B} t'_2$ with $t'_1 =_B t'_2$; (iv) *confluence* (resp. *ground confluence*) modulo $B$: for each term $t$ (resp. ground term $t$) if $t \to^*_{\vec{E},B} v_1$ and $t \to^*_{\vec{E},B} v_2$, then there exist rewrite sequences $v_1 \to^*_{\vec{E},B} w_1$ and $v_2 \to^*_{\vec{E},B} w_2$ such that $w_1 =_B w_2$; (v) *termination*: the relation $\to_{\vec{E},B}$ is well-founded (for $\vec{\mathcal{E}}$ conditional, we require *operational termination* [32]). If $\vec{\mathcal{E}}$ satisfies conditions (i)–(v) (resp. the same, but (iv) weakened to ground confluence modulo $B$), then it is called *convergent* (resp. *ground convergent*). The key point is that then, given a term (resp. ground term) $t$, all terminating rewrite sequences $t \to^*_{\vec{E},B} w$ end in a term $w$, denoted $t!_{\vec{\mathcal{E}}}$, that is unique up to $B$-equality, and is called $t$'s *canonical form*. Ground convergence implies three major results: (1) for any ground terms $t, t'$ we have $t =_{E \cup B} t'$ iff $t!_{\vec{\mathcal{E}}} =_B t'!_{\vec{\mathcal{E}}}$, (2) the $B$-equivalence classes of canonical forms are the elements of the *canonical term algebra* $C_{\Sigma/E,B}$, where for each $f : s_1 \dots s_n \to s$ in $\Sigma$ and $B$-equivalence classes of canonical terms $[t_1], \dots, [t_n]$ with $ls(t_i) \leq s_i$ the operation $f_{C_{\Sigma/E,B}}$ is defined by the identity $f_{C_{\Sigma/E,B}}([t_1], \dots, [t_n]) = [f(t_1, \dots, t_n)!_{\vec{\mathcal{E}}}]$, and (3) we have an isomorphism $T_{\mathcal{E}} \cong C_{\Sigma/E,B}$.

A ground convergent rewrite theory $\vec{\mathcal{E}} = (\Sigma, B, \vec{E})$ is called *sufficiently complete* with respect to a subsignature $\Omega$, whose operators are then called *constructors*, iff for each ground $\Sigma$-term $t$, $t!_{\vec{\mathcal{E}}} \in T_\Omega$. Furthermore, for $\vec{\mathcal{E}} = (\Sigma, B, \vec{E})$ sufficiently complete w.r.t. $\Omega$, a ground convergent rewrite subtheory $(\Omega, B_\Omega, \vec{E}_\Omega) \subseteq (\Sigma, B, \vec{E})$ is called a *constructor subspecification* iff $T_{\mathcal{E}}|_{\Omega} \cong T_{\Omega/E_\Omega \cup B_\Omega}$. If $\vec{E}_\Omega = \emptyset$, then $\Omega$ is called a signature of *free constructors modulo axioms* $B_\Omega$. Note that $\vec{\mathcal{E}} = (\Sigma, B, \vec{E})$ is sufficiently complete with respect to $\Omega$ iff each ground $\Sigma$-term $f(u_1, \dots, u_n)$ with $f \in \Sigma \setminus \Omega$ and $u_i \in T_\Omega$, $1 \leq i \leq n$, is $\vec{E},B$-*reducible*, i.e., $f(u_1, \dots, u_n) \to_{\vec{E},B} t$ for some $t \in T_\Sigma$.

**Generator Sets.** Generator sets generalize standard structural induction on the constructors of a sort. They are particularly useful for inductive reasoning when constructors obey structural axioms $B$ including associativity and/or associativity-commutativity for which structural induction may be ill-suited.

A *generator set* for a sort $s$ is a set of constructor terms of sort $s$ or smaller such that any ground constructor term of sort $s$ is a ground substitution instance of one of the patterns in the generator set. Here is the general definition (identity axioms are not needed thanks to the theory transformation $\mathcal{E} \mapsto \mathcal{E}^U$ in [10]):

**Definition 1.** For an order-sorted signature of constructors $\Omega$—which may satisfy axioms $B$ of associativity and/or commutativity—and $s$ a sort in $\Omega$, a *$B$-generator set* for sort $s$ is a finite set of terms $\{u_1, \dots, u_k\} \subseteq T_\Omega(X)^s$ such that

$$T_{\Omega/B,s} = \bigcup_{1 \leq i \leq k} \{[u_i\rho] \in T_{\Omega/B,s} \mid \rho \in [X \to T_\Omega]\}.$$

**Checking the Correctness of Generator Sets.** How do we *know* that a proposed generator set $\{u_1, \dots, u_k\}$ is truly one modulo axioms $B$ for a given sort $s$ and constructors $\Omega$? Assuming that the terms $u_1, \dots, u_k$ are all *linear*, i.e., have no repeated variables—which is the usual case for generator sets—this check can be reduced to an automatic *sufficient completeness check* with Maude's Sufficient Completeness Checker (SCC) tool [25], which is based on tree automata decision procedures modulo axioms $B$. The reduction is extremely simple: define a new unary predicate $s : s \to \mathit{Bool}$ with equations $s(u_i) = \mathit{true}$, $1 \leq i \leq k$. Then, $\{u_1, \dots, u_k\}$ is a correct generator set for sort $s$ modulo $B$ for the constructor signature $\Omega$ iff the predicate $s$ is sufficiently complete, which can be automatically checked by the SCC tool. Furthermore, if $\{u_1, \dots, u_k\}$ is *not* a generator set for sort $s$, the SCC tool will output a useful counterexample.

## 3 Proving Ground Convergence and Sufficient Completeness Hierarchically

**Basic Assumptions About $\mathcal{E}$.** We assume throughout a conditional equational theory $\mathcal{E} = (\Sigma, E \cup U \cup B)$ such that: (i) $\Sigma$ decomposes as a disjoint union $\Sigma = \Delta \uplus \Omega$, where $\Omega$ are the—intended but not yet proved to be—constructor symbols, that furthermore are free modulo $B$, and $\Delta$ are the intended defined symbols. (ii) $B$ is any combination of associativity and/or commutativity axioms,[^2] but any binary $f \in \Delta$ may not satisfy any axioms except commutativity.[^3] (iii) $\vec{U}$ are sort-decreasing unit axiom rules of the form $c(e, x) \to x$ or $c(x, e) \to x$, where $c$ is a constructor name and $e$ is an $\Omega$-term. However, $c(x, e)$ is not an $\Omega$-term because some of $c$'s type declarations do not belong to $\Omega$ (see Example 1). This makes it possible for constructors to be free modulo $B$ in spite of such unit rules. (iv) $\vec{E} = \bigcup_{f \in \Delta} \vec{E}_f$, where for each $f \in \Delta$, its associated rewrite rules $\vec{E}_f$ are sort-decreasing and have the form $\vec{E}_f = \{[i] : f(\vec{u}_i) \to r_i\ \mathbf{if}\ \Gamma_i\}_{i \in I}$ such that: (a) the $\vec{u}_i$ are $\Omega$-terms; and (b) for each $i \in I$, $\Gamma_i = \bigwedge_{j \in J} w_j = w'_j$ and $vars(f(\vec{u}_i)) \supseteq vars(r_i) \cup vars(\Gamma_i)$. (v) There is a $B$-compatible recursive path order (RPO) $>$ (see [9]) such that for each $i \in I$, $f(\vec{u}_i) > r_i$, and $f(\vec{u}_i) > w_j, w'_j$, $j \in J$, which makes the rules $\vec{E} \cup \vec{U}$ operationally terminating modulo $B$. (vi) The rules $\vec{E} \cup \vec{U}$ are strictly $B$-coherent.

The main goal of this paper is to develop hierarchical methods to prove that a theory $\mathcal{E}$ enjoying properties (i)–(vi) above is ground convergent. As it turns out, such hierarchical methods will also allow us to prove that $\mathcal{E}$ is sufficiently complete with respect to its hypothesized constructor signature $\Omega$. As we shall see, hierarchical proofs of ground convergence and of sufficient completeness will help each other. Since the rules in $\mathcal{E}$ can be conditional, they are generally outside the scope of equational tree-automata methods for checking sufficient completeness supported by tools like Maude's Sufficient Completeness Checker (SCC) [25], which assume unconditional and left-linear rules: new proof methods are needed. Sufficient completeness is important both for program correcteness and because it allows constructor-based inductive reasoning.

**Calling Graph and Theory Hierarchies.** We assume that all function symbols in $\Delta$ are *subsort-overloaded*, i.e., for any $f : s_1 \dots s_n \to s$ and $f : s'_1 \dots s'_n \to s'$ we have $[s] = [s']$, and $[s_i] = [s'_i]$, $1 \leq i \leq n$. This can always be achieved by renaming $\Delta$. Let $F_\Delta$ be the set of *names* for the function symbols in $\Delta$, disregarding their typing. The *calling relation* is a binary relation $C$ on $F_\Delta$, where for each $f, g \in F_\Delta$, $(f, g) \in C$ iff there exists a rule $f(\vec{u}_i) \to r_i\ \mathbf{if}\ \Gamma_i$ in $\vec{E}_f$ such that the function symbol $g$ occurs in either $r_i$ or in $\Gamma_i$. Let $C^*$ denote the reflexive-transitive closure of $C$, and $\equiv_C$ the equivalence relation on $F_\Delta$ defined by the equivalence: $f \equiv_C g$ iff $f\,C^*\,g$ and $g\,C^*\,f$. Then, the quotient set $F_\Delta/{\equiv_C}$ has a partial order defined by the equivalence $[f] \geq [g] \Leftrightarrow f\,C^*\,g$.

The hierarchical method we propose is based on a *hierarchy of theory inclusions* chosen as follows. Given our theory $\mathcal{E}$ we: (i) identify a subtheory $\mathcal{E}_0$ having subsignature $\Delta_0 \uplus \Omega$ containing all the subsort-overloaded typings of any $f \in \Delta_0$ and having rules $\vec{U} \cup \vec{E}_0$, with $\vec{E}_0 = \bigcup_{f \in \Delta_0} \vec{E}_f$, and axioms $B_0 = B_{\Delta_0 \uplus \Omega} = \bigcup_{f \in \Delta_0 \uplus \Omega} B_f$, where $B_f$ are the associative and/or commutative axioms, if any, for $f$ in $B$, and such that $\mathcal{E}_0 \cup \vec{U}$ is sufficiently complete with respect to $\Omega$ and ground convergent. Of course, we should choose $\mathcal{E}_0$ as big as possible: in the worse case we may have $\vec{E}_0 = \emptyset$ and keep only $\vec{U}$. We furthermore assume that we can find a sequence of theory inclusions:

$$\mathcal{E}_0 \subset \mathcal{E}_1 \subset \dots \subset \mathcal{E}_{n-1} \subset \mathcal{E}_n$$

such that: (a) $\mathcal{E}_n = \mathcal{E}$, (b) each $\mathcal{E}_k$ has signature $\Delta_k \uplus \Omega$ containing all subsort-overloaded typings of any $f \in \Delta_k$ and having axioms $B_k = B_{\Delta_k \uplus \Omega}$ and, besides $\vec{U}$, rules $\vec{E}_k = \bigcup_{f \in \Delta_k} \vec{E}_f$, where for each $k \geq 1$ and each rule $[i] : f(\vec{u}_i) \to r_i\ \mathbf{if}\ \Gamma_i$ in $\vec{E}_f$, the condition $\Gamma_i$ is a conjunction of $\mathcal{E}_{k-1}$-equalities, (c) for each $0 \leq k < k+1 \leq n$, there exists a function symbol $g \in F_{\Delta_{k+1}} \setminus F_{\Delta_k}$ such that $F_{\Delta_{k+1}} = F_{\Delta_k} \uplus [g]$; that is, we add all the symbols in a new $\equiv_C$-equivalence class $[g]$ to climb up each step in the theory hierarchy. Let us see an example.

*Example 1* (Multisets of Natural Numbers). As a running example we use a theory of *multisets of natural numbers* with number equality ${}_{.}=.$ and multiset membership ${\in}$ predicates, multiset difference ${\setminus}$, intersection ${\cap}$ and union ${}_{,}$. Its Maude specification (with self-explanatory syntax for $(\Sigma, E \cup U \cup B)$) is:

```
fmod MULTISET-ALGEBRA is
  protecting TRUTH-VALUE .
  sorts Nat Mult .
  subsort Nat < NeMult < Mult .
  op 0 : -> Nat [ctor] .
  op s : Nat -> Nat [ctor] .
  op mt : -> Mult [ctor] .                                    *** empty multiset
  op _,_ : Mult Mult -> Mult [assoc comm] .                   *** multiset union
  op _,_ : NeMult NeMult -> NeMult [ctor assoc comm] .        *** multiset union
  op _.=._ : Nat Nat -> Bool [comm] .                         *** nats equality
  op _in_ : Nat Mult -> Bool .                                *** membership
  op _\_ : Mult Mult -> Mult .                                *** difference
  op _/\_ : Mult Mult -> Mult .                               *** intersection
  vars n m k : Nat .
  vars U V W : Mult .
  eq U,mt = U .                                               *** unit equation
  eq n .=. n = true .
  eq 0 .=. s(n) = false .
  ceq s(n) .=. s(m) = false if n .=. m = false .
  eq n in mt = false .
  eq n in n = true .
  ceq n in m = false if (n .=. m) = false .
  eq n in (n,U) = true .
  ceq n in (m,U) = false
    if (n .=. m) = false /\ (n in U) = false .
  eq mt \ U = mt .
  eq U \ mt = U .
  eq m \ m = mt .
  ceq m \ n = m if n .=. m = false .
  eq (m,U) \ m = U .
  ceq (m,U) \ n = m,(U \ n) if n .=. m = false .
  eq U \ (n,V) = (U \ n) \ V .
  eq mt /\ V = mt .
  ceq n /\ V = n if (n in V) = true .
  ceq n /\ V = mt if (n in V) = false .
  ceq (n,U) /\ V = n,(U /\ (V \ n)) if (n in V) = true .
  ceq (n,U) /\ V = U /\ V if (n in V) = false .
endfm
```

Its calling graph is described in Fig. 1.

![Fig. 1. Calling graph of multiset operations](fig1-calling-graph.png)

Let $\mathcal{E}$ denote the above theory of multisets of natural numbers, with the defined operations ${}_{.}=.$, ${\in}$, ${\setminus}$, and ${\cap}$, and the usual Boolean operations. Its *constructors* $\Omega$ are: $0$, $s$, $\top$ and $\bot$, $\emptyset$, and the union operator ${}_{,}$ for nonempty multisets. $\mathcal{E}$ satisfies properties (i)–(vi). Furthermore, we have a tower of theories:

$$\vec{\mathcal{E}}_{.=.,\in} \subset \vec{\mathcal{E}}_{.=.,\in,\_\setminus\_} \subset \vec{\mathcal{E}}$$

where each theory contains the Boolean values, plus the constructors, plus the mentioned operations, plus the rules defining such operations. $\vec{\mathcal{E}}_{.=.,\in}$ is both convergent and sufficiently complete, so we just have two steps to climb up the tower to prove $\mathcal{E}$ both ground convergent and sufficiently complete.

**The Hierarchical Proof Method.** All now boils down to finding proof methods to *climb up the theory hierarchy one step at a time*. We then repeat this method $n$ times, with $n$ the length of the chain of theory inclusions. That is, we focus on a single theory inclusion $\mathcal{E}_0 \subset \mathcal{E}$, where $\mathcal{E}_0$ has already been proved ground convergent and sufficiently complete with respect to the constructor signature $\Omega$, and then prove that $\mathcal{E}$ is also ground convergent and sufficiently complete as follows. First of all, we define a new theory $\mathcal{E}^\Delta$, with the same rules $\vec{E} \cup \vec{U}$ as in $\mathcal{E}$, and having also a theory inclusion $\mathcal{E}_0 \subset \mathcal{E}^\Delta$, but where, if $\Sigma_0$ and $\Sigma$ are the respective signatures of $\mathcal{E}_0$ and $\mathcal{E}$, and $\Delta = \Sigma \setminus \Sigma_0$, then $\mathcal{E}^\Delta$ has a signature $\Sigma^\Delta$ that extends $\Sigma_0$ by: (i) adding to each connected component $[s] \in \widehat{S}$ of the poset of sorts $(S, \leq)$ of $\Sigma_0$ $[s]$ itself as a new “kind” top sort, i.e., $\forall s' \in [s],\ s' < [s]$, and (ii) lifting to the kind levels the $f \in \Sigma$. That is, we extend $\Sigma_0$ by adding to $\Sigma^\Delta$ a function symbol $f : [s_1] \dots [s_n] \to [s]$ for each $f : s_1 \dots s_n \to s$, $n \geq 1$, in $\Sigma$. In $\mathcal{E}^\Delta$ the axioms $B$ are lifted to kinds. For example, for the theory inclusion $\vec{\mathcal{E}}_{.=.,\in,\_\setminus\_} \subset \mathcal{E}$ in our running example, $\Sigma_0$, $\Sigma$ and $\Sigma^\Delta$ can be depicted as follows (subsort inclusions in vertical lines):

![Signatures $\Sigma_0$, $\Sigma$, and $\Sigma^\Delta$](fig-signatures.png)

Note that $\Sigma^\Delta$ *adds no new terms* to the original sorts $S$, i.e., $T_{\Sigma^\Delta}(X)^s = T_{\Sigma_0}(X)^s$, $s \in S$. The hierarchical proof methodology then proceeds as follows:

1. We first prove that $\mathcal{E}^\Delta$ is ground convergent.
2. We then prove that for any $f \in \Delta$, typing $f : s_1, \dots, s_n \to s$ maximal in the subsort order, and ground constructor substitution $\rho$, $f(x_1, \dots, x_n)\rho$, with $x_i$ of sort $s_i$, $1 \leq i \leq n$, can be rewritten with some rule in $\mathcal{E}^\Delta$.
3. By Theorem 1, (1) and (2) actually *prove* that $\mathcal{E}$ is both ground convergent and sufficiently complete with respect to $\Omega$.

All we now need to do is to give a sound inference system that will allow us to carry out the proofs for (1) and (2), and then prove Theorem 1. The inference system for proving (1) and (2) works in the context of the theory inclusion $\mathcal{E}_0 \subset \mathcal{E}^\Delta$, where $\mathcal{E}_0$ has equations $U \uplus E_0 \uplus B_0$. Properties are specified as *constrained properties* of the form $p \mid \varphi$, where $p$ is a *property* and $\varphi$ is a conjunction of $\Sigma_0$-equations. Semantically, $p \mid \varphi$ describes the set $[[p \mid \varphi]]$ of *ground constructor instances* of property $p$ that satisfy $\varphi$. More precisely:

$$[[p \mid \varphi]] = \{p\theta \mid \theta \in [X \to T_\Omega] \wedge \mathcal{E}_0 \vdash \varphi\theta\}.$$

The hierarchical inference system uses two kinds of constrained properties:

1. For proving that all instances of a term $f(x_1, \dots, x_n)$ by a ground substitution $\rho$ are $\vec{E}_f,B$-*reducible*, where $f \in \Delta$, we use constrained properties of the form $\mathit{red}(f(u_1, \dots, u_n)) \mid \varphi$, where the $u_i$ are $\Omega$-terms. By definition, $\mathit{red}(f(u_1, \dots, u_n)) \mid \varphi$ *holds* iff for each ground constructor substitution $\rho$ such that $\varphi\rho$ holds in $\mathcal{E}_0$, the term $f(u_1, \dots, u_n)\rho$ is $\vec{E}_f,B$-*reducible*.

2. For proving the *ground joinability* of a conditional critical pair[^4] (CCP) of the form $\varphi \Rightarrow t = t'$ for the theory $\mathcal{E}^\Delta$, we represent this property as the constrained property $t \downarrow t' \mid \varphi$ and think of $\downarrow$ as a binary predicate. We always assume that sorts of all variables in $t \downarrow t' \mid \varphi$ are in $S$ and $\varphi$ is a conjunction of $\mathcal{E}_0$-equalities, which will always be the case for any CCP of $\mathcal{E}^\Delta$. By definition, $t \downarrow t' \mid \varphi$ holds iff for each ground constructor substitution[^5] $\rho$ such that $\mathcal{E}_0 \vdash \varphi\rho$ there exist $u, v$ such that $t\rho \to^*_{\vec{\mathcal{E}}^\Delta} u =_B v \leftarrow^*_{\vec{\mathcal{E}}^\Delta} t'\rho$.

**The Shared Hierarchical Inference System.** We first introduce the inference rules applicable to *both* joinability and reducibility goals, i.e., goals either of the form (i) $t \downarrow t' \mid \varphi$, with $t, t'$ $\Sigma^\Delta$-terms; or of the form (ii) $\mathit{red}(f(u_1, \dots, u_n)) \mid \varphi$, with $f \in \Delta$ and the $u_i$ $\Omega$-terms. The key feature shared by both kinds of goals is that their constraint $\varphi$ is a conjunction of $\Sigma_0$-equations. By assumption, $\mathcal{E}_0$ is ground convergent, sufficiently complete with respect to $\Omega$, and the constructors $\Omega$ are free modulo $B_0$, with $B_0$ associative and/or commutative axioms.

In the shared inference system we assume constrained terms $p \mid \varphi$ of the form (i) or (ii). The shared inference rules are the following:

#### Narrowing the Condition (NA)

$$\frac{\{(p \mid \Gamma_i \wedge \varphi[r_i]_p)\alpha_{i,j}\}_{i \in I,\, \alpha_{i,j} \in \mathit{Unif}_B(f(\vec{v})=f(\vec{u}_i))}}{p \mid \varphi[f(\vec{v})]_p}$$

where the $\vec{v}$ are $\Omega$-terms, $f \in \Sigma_0 \setminus \Omega$ is defined by rules $\{[i] : f(\vec{u}_i) \to r_i\ \mathbf{if}\ \Gamma_i\}_{i \in I}$ whose variables are always assumed disjoint of those in $p \mid \varphi$, and where $\mathit{Unif}_B(f(\vec{v}) = f(\vec{u}_i))$ denotes the set of $B$-unifiers of the equation $f(\vec{v}) = f(\vec{u}_i)$.

#### Unification (UN)

$$\frac{\{(p \mid \varphi)\theta\}_{\theta \in \mathit{Unif}_{U \cup E_0 \cup B_0}(\psi)}}{p \mid \varphi \wedge \psi}$$

where $\wedge$ is assumed AC, and $\psi$ is a set of $\Sigma_0$-equations such that $\psi$ has a finite set of most general $U \cup E_0 \cup B_0$-unifiers. This is guaranteed to happen if either $\psi$ is a conjunction of $\Omega$-equations or, more generally, a conjunction of equations in a protected subtheory of $\mathcal{E}_0$ that has the finite variant property [13].

#### Equality Simplification (ES)

$$\frac{p \mid \varphi!_{\vec{\mathcal{E}}_0^=}}{p \mid \varphi}$$

where $\varphi!_{\vec{\mathcal{E}}_0^=}$ denotes the canonical form of $\varphi$ in the ground convergent theory $\mathcal{E}_0^=$ extending $\mathcal{E}_0$ with *equality predicates* defined in [21], which allows formula simplifications such as, e.g., $(\top = \bot \wedge \psi)!_{\vec{\mathcal{E}}_0^=} = \bot$, and $(0 = s(u) \wedge \psi)!_{\vec{\mathcal{E}}_0^=} = \bot$.

#### Case (CA)

$$\frac{\{(p \mid \varphi)\{x \mapsto v_i\}\}_{i \in I}}{p \mid \varphi}$$

with $x \in vars(p)$ a variable of sort $s$ and $\{v_i\}_{i \in I}$ a *generator set* for sort $s$ in $\Omega$, where all variables in $\{v_i\}_{i \in I}$ are assumed fresh.

#### Split (SP)

$$\frac{\{p \mid \varphi \wedge \psi_i\}_{i \in I}}{p \mid \varphi}$$

where $T_{\Sigma_0/E_0 \cup B_0} \models \bigvee_{i \in I} \psi_i$ and $vars(\bigvee_{i \in I} \psi_i) \subseteq vars(p \mid \varphi)$.

#### Generalization (GN)

$$\frac{p' \mid \psi}{p \mid \varphi}$$

where $\exists\theta.\ p'\theta =_B p$, and $T_{\Sigma_0/E_0 \cup U \cup B_0} \models \varphi \Rightarrow (\psi\theta)$.

#### Empty Goal ($\bot$)

$$\overline{p \mid \bot}$$

**Ground Joinability Inference System.** The goals to be proved are those associated to the conditional critical pairs in $\mathcal{E}^\Delta$ that are not in $\mathcal{E}_0$. The additional inference rules include: (i) constrained versions of the ground joinability rules in [12] (not needed for our running example); and (ii) the following two rules:

#### Join (JN)

$$u \downarrow v \mid \varphi \qquad \text{if} \qquad u =_B v$$

#### Contextual Rewriting (CR)

$$\frac{w \downarrow w' \mid \varphi \qquad \overline{u} \to^*_{\vec{\mathcal{E}}^\Delta \cup \vec{\overline{\varphi}}} \overline{w} \qquad \overline{v} \to^*_{\vec{\mathcal{E}}^\Delta \cup \vec{\overline{\varphi}}} \overline{w}'}{u \downarrow v \mid \varphi}$$

where (i) $\overline{t}$ denotes the ground term obtained by replacing the variables in $t$ by corresponding *fresh constants*, (ii) $\overline{\varphi}$ is the *rewrite condition* associated to $\varphi$ as explained in [11] (for example a condition $x \in U = \top \wedge x * y = 0$ yields the rewrite condition $x \in U \to \top \wedge x * y \to 0$), and (iii) $\vec{\overline{\varphi}}$ denotes the set of ground rewrite rules $\overline{u}_1 \to \overline{u}_2$ such that $\overline{u}_1 \to \overline{u}_2$ is a conjunct in $\overline{\varphi}$.

*Example 2.* For the theory inclusion $\vec{\mathcal{E}}_{.=.,\in,\_\setminus\_} \subset \mathcal{E}$ in our running example, the ground joinability goals associated to the theory $\mathcal{E}^\Delta$ are:

$$y,(x \cap (V \setminus y)) \downarrow x,(y \cap (V \setminus x)) \mid y \in V = \top \wedge x \in V = \top$$

$$y,((x,W) \cap (V \setminus y)) \downarrow x,((y,W) \cap (V \setminus x)) \mid y \in V = \top \wedge x \in V = \top$$

corresponding to the only two CCPs not already proved joinable for $\mathcal{E}_0$ that cannot be proved joinable by Maude's Church-Rosser Checker tool. The proof of the first goal is shown below; we leave proving the second goal as an exercise. Note that, due to width constraints, the proof is broken up into named fragments. As is usual for proof trees, we place the root of the proof tree, fragment $P_0$, at the bottom and the remaining proof branch fragments ascending vertically.

$$
P_{2,3}=\frac{
\dfrac{x,(x \cap ((x,W) \setminus x)) \downarrow x,(x \cap ((x,W) \setminus x)) \mid \top}{y,(x \cap ((y,W) \setminus y)) \downarrow x,(y \cap ((y,W) \setminus x)) \mid x\,{.=.}\,y = \top}\ \mathrm{NA}
}{\mathrm{JN}}
$$

$$
P_{2,2}=\frac{
\dfrac{
\dfrac{y,x \downarrow x,y \mid \top}{y,(x \cap ((y,x) \setminus y)) \downarrow x,(y \cap ((y,x) \setminus x)) \mid \top}\ \mathrm{CR}
}{y,(x \cap ((y,m) \setminus y)) \downarrow x,(y \cap ((y,m) \setminus x)) \mid x\,{.=.}\,m = \top}\ \mathrm{NA}
}{\mathrm{JN}}
$$

$$
P_{2,1}=\frac{
\dfrac{
\dfrac{y,x \downarrow x,y \mid \top}{y,(x \cap ((y,x,W') \setminus y)) \downarrow x,(y \cap ((y,x,W') \setminus x)) \mid \top}\ \mathrm{CR}
}{y,(x \cap ((y,m,W') \setminus y)) \downarrow x,(y \cap ((y,m,W') \setminus x)) \mid x\,{.=.}\,m = \top}\ \mathrm{NA}
}{\mathrm{JN}}
$$

$$
P_2=\frac{P_{2,1}\quad P_{2,2}\quad P_{2,3}}{y,(x \cap ((y,W) \setminus y)) \downarrow x,(y \cap ((y,W) \setminus x)) \mid x \in (y,W) = \top}\ \mathrm{NA}
$$

and then NA again:

$$
\dfrac{P_2}{y,(x \cap ((z',W) \setminus y)) \downarrow x,(y \cap ((z',W) \setminus x)) \mid y\,{.=.}\,z' = \top \wedge x \in (z',W) = \top}\ \mathrm{NA}
$$

$$
P_1=\frac{
\dfrac{
\dfrac{
\dfrac{y,(y \cap (y \setminus y)) \downarrow y,(y \cap (y \setminus y)) \mid \top}{y,(x \cap (y \setminus y)) \downarrow x,(y \cap (y \setminus x)) \mid x\,{.=.}\,y = \top}\ \mathrm{NA}
}{y,(x \cap (y \setminus y)) \downarrow x,(y \cap (y \setminus x)) \mid x \in y = \top}\ \mathrm{NA}
}{y,(x \cap (z \setminus y)) \downarrow x,(y \cap (z \setminus x)) \mid y\,{.=.}\,z = \top \wedge x \in z = \top}\ \mathrm{NA}
}{\mathrm{JN}}
$$

$$
P_0=\frac{P_1 \quad P_2}{y,(x \cap (V \setminus y)) \downarrow x,(y \cap (V \setminus x)) \mid y \in V = \top \wedge x \in V = \top}\ \mathrm{NA}
$$

**Ground Reducibility Inference System.** To show $\mathcal{E}^\Delta$ sufficiently complete with respect to $\Omega$ we need to prove goals of the form $\mathit{red}(f(x_1, \dots, x_n)) \mid \top$, with $f \in \Delta$, $f : s_1 \dots s_n \to s$ a maximal typing for $f$ in $\mathcal{E}$, and $x_i$ of sort $s_i$, $1 \leq i \leq n$. The inference rules that can be applied to prove such goals include all the shared rules plus the rule:

#### Rewrite (RW)

$$\mathit{red}(f(\vec{v})) \mid \psi$$

where $f \in \Delta$ and there is a rule $(f(\vec{u}) \to r\ \mathbf{if}\ \Gamma) \in \vec{E}_f$ and a substitution $\theta$ such that $f(\vec{v}) =_B f(\vec{u})\theta$ and $T_{\Sigma_0/E_0 \cup U \cup B_0} \models \psi \Rightarrow (\Gamma\theta)$.

*Example 3.* In our running example we leave as an exercise for the reader the proofs of ground convergence and sufficient completeness for the first theory inclusion $\vec{\mathcal{E}}_{.=.,\in} \subset \vec{\mathcal{E}}_{.=.,\in,\_\setminus\_}$ as well as the RPO-modulo-based proof of operational termination of $\mathcal{E}$ (for which the MTA tool [20] can be used), and prove in detail both properties for the second theory inclusion $\vec{\mathcal{E}}_{.=.,\in,\_\setminus\_} \subset \mathcal{E}$. The proof of sufficient completeness needs to prove the single goal $\mathit{red}(U \cap V) \mid \top$, with $U, V$ of sort $\mathit{MSet}$. Using the generating set $\{\emptyset, x, (y,W)\}$ for sort $\mathit{MSet}$, we get the proof tree:

$$
P_3=\frac{
\dfrac{\mathit{red}((y,W) \cap V) \mid y \in V = \top}{\mathit{red}((y,W) \cap V) \mid \top}\ \mathrm{RW}
\quad
\dfrac{\mathit{red}((y,W) \cap V) \mid y \in V = \bot}{\mathit{red}((y,W) \cap V) \mid \top}\ \mathrm{RW}
}{\mathrm{SP}}
$$

$$
P_2=\frac{
\dfrac{\mathit{red}(x \cap V) \mid x \in V = \top}{\mathit{red}(x \cap V) \mid \top}\ \mathrm{RW}
\quad
\dfrac{\mathit{red}(x \cap V) \mid x \in V = \bot}{\mathit{red}(x \cap V) \mid \top}\ \mathrm{RW}
}{\mathrm{SP}}
$$

$$
P_1=\overline{\mathit{red}(\emptyset \cap V) \mid \top}^{\mathrm{RW}}
$$

$$
P_0=\frac{P_1 \quad P_2 \quad P_3}{\mathit{red}(U \cap V) \mid \top}\ \mathrm{CA}
$$

Therefore, assuming that the remaining proof obligations left as exercises for the reader have already been discharged, we have proved for our running example that: (1) the theory $\mathcal{E}^\Delta$ for multisets of natural numbers is ground convergent, and (2) all instances of the term $U \cap V$ by a ground constructor substitution $\rho$ are $\mathcal{E}^\Delta$-reducible, i.e., $\mathcal{E}^\Delta$ is sufficiently complete with respect to $\Omega$. Thanks to our methodology, we can conclude that (3) $\mathcal{E}$ itself is also ground convergent and sufficiently complete with respect to $\Omega$, thus illustrating the entire hierarchical methodology. Fact (3) is a consequence of the following general theorem, whose proof can be found in Appendix A:

**Theorem 1.** *Under the already-stated assumptions on a theory inclusion $\mathcal{E}_0 \subset \mathcal{E}$, if $\mathcal{E}^\Delta$ is ground convergent and sufficiently complete with respect to $\Omega$, then $\mathcal{E}$ is also ground convergent and sufficiently complete with respect to $\Omega$.*

Of course, the *correctness* of the hierarchical proof methodology crucially depends on the soundness of its inference system, i.e., on the following theorem, whose proof can also be found in Appendix A:

**Theorem 2** (Soundness Theorem). *Under the stated assumptions for the theory inclusion $\mathcal{E}_0 \subset \mathcal{E}^\Delta$ and for the joinability and reducibility goals, if the inference system proves a joinability goal of the form $t \downarrow t' \mid \varphi$, then $t \downarrow t' \mid \varphi$ holds in $\mathcal{E}^\Delta$. Likewise, if the inference system proves a reducibility goal of the form $\mathit{red}(f(u_1, \dots, u_n)) \mid \varphi$, then $\mathit{red}(f(u_1, \dots, u_n)) \mid \varphi$ holds in $\mathcal{E}^\Delta$.*

## 4 Related Work and Conclusions

Research on sufficient completeness goes back to Guttag's thesis in the 1970's and includes, e.g., [5, 8, 22–25, 27, 29, 30, 38, 39, 42, 44].

Early papers on methods to prove ground confluence appeared in the 1980s, including [46] and [41]. Subsequent work includes, e.g., [1, 3, 4, 12, 14, 16, 17, 28]. Since confluence implies ground confluence, work on methods and tools to prove confluence, e.g., [2, 26, 39, 43, 45] is also relevant. However, there are many ground confluent specifications that are not confluent.

Both sufficient completeness (even for unconditional theories as soon as a symbol is associative or associative-commutative) and ground confluence (again, even for conditional theories) are *undecidable* properties (see, respectively, [29] and [28]). This is not surprising, since both are *inductive* properties.

On sufficient completeness, two papers most closely related to this work, because both deal with order-sorted theories, are [39] and [4]. The work in [39] provides some useful methods for proving sufficient completeness of order-sorted CafeOBJ specifications and shares with our work the feature of exploiting module hierarchies; however, the methods used in [39] do not seem to support rewriting modulo axioms. The work in [4] shares a number of important ideas with the present work, including: (i) it supports conditional order-sorted theories; and (ii) it emphasizes that proofs of sufficient completeness and of ground confluence help each other, and, like us, it provides an inference system to prove both properties. Differences from [4] include that it does not support rewriting modulo axioms and that—as in the SPIKE prover [6], whose implementation it extends—instantiation of variables by terms in a generating set are favored over unification and narrowing-based approaches like ours. In that sense, our work also bears some loose similarities to an extensive body of work on ground confluence proof methods originating in the “inductionless induction” approach to inductive theorem proving, including [1, 3, 14, 16, 17], all of which use narrowing and unification in their inference rules. However, besides the fact that the inference systems in that body of work are quite different from ours, none of that work supports order-sorted theories or rewriting modulo axioms. The work on ground confluence that is most closely related to ours is the one in [12]. In fact, the present work should be seen as further progress along the lines initiated in [12]. Specifically: (i) as pointed out in Sect. 3, our inference rules for ground confluence include and extend those in [12]; and (ii) our hierarchical methods for proving ground confluence of conditional order-sorted theories extend and complement those presented in [12]. A key improvement in terms of greater applicability is that the theory inclusions $\mathcal{E}_0 \subset \mathcal{E}$ allowed in [12] had to obey the fairly restrictive assumption that some chosen sorts in $\mathcal{E}_0$ could not have any extra terms in $\mathcal{E}$. Our use of the theory inclusion $\mathcal{E}_0 \subset \mathcal{E}^\Delta$, for which that assumption holds by construction, completely obviates this restriction.

In conclusion, we have presented a new hierarchical methodology to prove conditional equational programs sufficiently complete and ground convergent. We have illustrated how the inference system works with the help of a running example. More inference rules can be added. For example, the **Unfeasibility** rule in [11] is an obvious addition. Also, a tool combining the inference systems in [12, 33] and in this work would allow further experimentation and would be quite useful in many verification efforts, not just for Maude, but also for the less general cases of many-sorted or unsorted equational programs in any language.

**Acknowledgements.** We cordially thank the anonymous referees for their very helpful suggestions, that have helped us improve the manuscript.

## A Proofs

### Proof of the Soundness Theorem 2

*Proof.* For each inference rule we must show that if the premises of the rule hold, then the conclusion follows. We do so for each inference rule. Recall that in all applications, i.e., to prove either a ground joinability or a ground reducibility property in $\mathcal{E}^\Delta$, the meaning of $p \mid \varphi$ holding is that it does so for all its ground constructor substitutions $\rho$ such that $\varphi\rho$ holds in $\mathcal{E}_0$.

**Shared Inference Rules.** Except for rule **GN**, all these rules correspond to *equivalences*. That is, the premises hold iff the conclusion does. Let us consider each inference rule.

- **NA.** For any ground constructor substitution $\rho$, at position $p$ in $\varphi$ the term $f(\vec{v}\rho)$ has constructor term arguments. Therefore, by sufficient completeness of $\mathcal{E}_0$, there is a rewrite rule in $\vec{E}_0^f$, say rule $[i]$ whose lefthand side $f(\vec{u}_i)$ is $B$-matched by $f(\vec{v}\rho)$ with a ground constructor substitution $\gamma$, i.e., $f(\vec{v})\rho =_B f(\vec{u}_i)\gamma$, and whose condition instance $\Gamma_i\gamma$ holds in $\mathcal{E}_0$. Therefore, we can rewrite $f(\vec{v}\rho)$ to the instance $r_i\gamma$ of its righthand side. Therefore, there is a $B$-unifier $\alpha_{i,j}$ of the equation $f(\vec{v}) = f(\vec{u}_i)$ and a ground constructor substitution $\delta$ such that $\rho \uplus \gamma = \alpha_{i,j}\delta$. Therefore $\varphi\rho$ holds in $\mathcal{E}_0$ iff $(\Gamma_i \cup \varphi[r_i]_p)\alpha_{i,j}\delta$ does, and of course $u\rho =_B u\alpha_{i,j}\delta$. In brief, the equivalence summarizes symbolically (by narrowing) all the possible ways in which all ground constructor instances of condition $\varphi$ can be rewritten in one step at position $p$.

- **UN.** If $(\varphi \wedge \psi)\rho$ holds in $\mathcal{E}_0$, then $\psi\rho$ does, i.e., $\rho$ is a $U \cup E_0 \cup B_0$-unifier of $\psi$. Therefore, there must be a $U \cup E_0 \cup B_0$-unifier $\theta$ of $\psi$ and a ground constructor substitution $\gamma$ such that $\rho =_{U \cup E_0 \cup B_0} \theta\gamma$. The equivalence follows naturally from this fact.

- **ES.** The main result about equality predicates in [21] is that for any Boolean formula $\varphi$ and ground constructor substitution $\rho$, $\varphi\rho$ holds in ground convergent $\mathcal{E}_0$ iff $\varphi!_{\mathcal{E}_0^=}\rho$ does. In particular, this equivalence holds when $\varphi$ is a conjunction of equalities.

- **CA.** The equivalence follows from the definition of a generating set for the sort $s$ of $x$, since for any ground constructor substitution $\rho$, $\rho(x)$ must be such that $\rho(x) =_B v_i\gamma$ for some $v_i$ in such a set and ground constructor substitution $\gamma$.

- **SP.** The equivalence between the premises and the conclusion follows from the semantic equivalence $T_{\Sigma_0/E_0 \cup B_0} \models \varphi \Leftrightarrow \bigvee_{i \in I} \psi_i \wedge \varphi$, plus the Boolean equivalence $(A \vee B) \Rightarrow C \equiv (A \Rightarrow C) \wedge (B \Rightarrow C)$.

- **GN.** This is the only shared rule that is not an equivalence, i.e., where the premise implies the consequence but need not be equivalent to it. The property $p'\rho$ must hold (i.e., $p'\rho$'s ground reducibility, or $p'\rho$'s ground joinability, depending on $p$) whenever $\psi\rho$ does. In particular, if $\varphi\gamma$ holds, then $\psi\theta\gamma$ does, and therefore $p'\theta\gamma$ does. That is, $p'\theta \mid \varphi$ holds. But $p'\theta =_B p$. The result then follows from the fact that for either ground reducibility or ground joinability properties $q, q'$ such that $q =_B q'$, $q \mid \varphi$ holds iff $q' \mid \varphi$ does. This follows in either case from the assumption that the rules $\vec{U} \cup \vec{E}$ are strictly $B$-coherent.

- **$\bot$.** Since no ground substitution can satisfy $\bot$, $u \mid \bot$ holds trivially.

**Ground Joinability Inference System.** The proof of the constrained version of the ground confluence inference rules in [12] follows easily from that of the unconstrained inference rules in [12]. The soundness of rule **JN** holds trivially from the very notion of joinability. A proof of soundness for the **CR** inference rule can be found in [11].

**Ground Reducibility Inference System.** The only inference rule is **RW**. Suppose that $\psi\rho$ holds in $\mathcal{E}_0$. Then, $\Gamma\theta\rho$ does; and by the rule's assumptions $f(\vec{v})\rho$ is reducible, as desired.

This finishes the proof of the Soundness Theorem. $\square$

### Proof of Theorem 1

*Proof.* First of all, note that, considering $T_\Sigma(X)$ and $T_{\Sigma^\Delta}(X)$ as *sets*, i.e., disregarding sorts, we have an inclusion $T_\Sigma(X) \subseteq T_{\Sigma^\Delta}(X)$. Also, for each $s \in S$ we have a set equality $T_{\Sigma_0,s}(X) = T_{\Sigma^\Delta,s}(X)$. In particular, $T_\Sigma \subseteq T_{\Sigma^\Delta}$, and $T_{\Sigma_0,s} = T_{\Sigma^\Delta,s}$ for each $s \in S$.

Second, $\mathcal{E}$ and $\mathcal{E}^\Delta$ have the exact same CCP's. To begin with, in both cases the rules not in $\mathcal{E}_0$ are the same, namely $\vec{E}_\Delta$. Furthermore, in both cases, the only CCP's that do not come from $\mathcal{E}_0$ can be of only two kinds: (i) between a unit rule in $\vec{U}$ and a rule in $\vec{E}_f$ for some $f \in \Delta$, where the unit rule's lefthand side unifies with a constructor subterm of the lefthand side of one of $f$'s constructor arguments; or (ii) between two, not necessarily different, rules in $\vec{E}_f$ for some $f \in \Delta$. In case (i), the unifier generating the CCP must be a constructor unifier so that the resulting CCP is the same in both $\vec{\mathcal{E}}$ and $\vec{\mathcal{E}}^\Delta$, and its condition is a $\Sigma_0$-condition. In case (ii), the CCP comes from two—not necessarily different, but variable-renamed if $i = j$ to ensure disjoint variables—rules $[i] : f(\vec{u}_i) \to r_i\ \mathbf{if}\ \Gamma_i$ and $[j] : f(\vec{u}_j) \to r_j\ \mathbf{if}\ \Gamma_j$ and its associated order-sorted unifier (in either $\vec{\mathcal{E}}$ or $\vec{\mathcal{E}}^\Delta$) solves the equation $f(\vec{u}_i) = f(\vec{u}_j)$. We claim that the order-sorted unifiers of the equation $f(\vec{u}_i) = f(\vec{u}_j)$ are the same in $\vec{\mathcal{E}}$ and in $\vec{\mathcal{E}}^\Delta$. Recall that, by assumption, $B_f$ is either empty or a commutativity axiom. If $B_f = \emptyset$, then $\alpha$ is a unifier of $f(\vec{u}_i) = f(\vec{u}_j)$ iff it is a unifier of the system of equations $u_{i,1} = u_{j,1} \wedge \dots \wedge u_{i,k} = u_{j,k}$, where $k$ is the number of arguments of $f$. If $f$ is commutative, the only difference is that in $\vec{\mathcal{E}}$ the axiom $f(x_1, x_2) = f(x_2, x_1)$ is such that $x_1, x_2$ have sort $s$ for $f : s\, s \to s_0$ the maximal typing of $f$, whereas in $\vec{\mathcal{E}}^\Delta$ $x_1, x_2$ have kind $[s]$. This, however, makes no difference, since, by the **Decomposition** inference rule for a commutative symbol of order-sorted unification (see [31] and [7] §15.1), $\alpha$ is a unifier of $f(u_{i,1}, u_{i,2}) = f(u_{j,1}, u_{j,2})$ iff it is a unifier of the disjunction of systems of equations $(u_{i,1} = u_{j,1} \wedge u_{i,2} = u_{j,2}) \vee (u_{i,1} = u_{j,2} \wedge u_{i,2} = u_{j,1})$. Therefore, the CCPs are the same and the unifiers are constructor unifiers, so that the CCP's condition is a $\Sigma_0$-condition.

Third, for ground terms we have proper inclusions of rewrite relations,

$$\to_{\vec{\mathcal{E}}_0} \subset \to_{\vec{\mathcal{E}}^\Delta} \subset \to_{\vec{\mathcal{E}}} \subset T_{\Sigma^\Delta} \times T_{\Sigma^\Delta}.$$

The first inclusion is proper because there are terms in $T_\Sigma \setminus T_{\Sigma_0}$ that can be rewritten with $\to_{\vec{\mathcal{E}}^\Delta}$. The second inclusion is proper because, by the definition of $\Sigma^\Delta$, a rule in the theory $\vec{\mathcal{E}}_\Delta$, say, $[i] : f(\vec{u}_i) \to r_i\ \mathbf{if}\ \Gamma_i$, can only be enabled to rewrite a term $f(\vec{v})$ if the terms $\vec{v}$ are $\Sigma_0$-terms. That is, $\to_{\vec{\mathcal{E}}^\Delta}$ performs rewritings exactly like $\to_{\vec{\mathcal{E}}}$, but only in a “weakly innermost” manner (“weakly” because the $\Sigma_0$-terms $\vec{v}$ need not be constructors).

Fourth, for any $t \in T_\Sigma$, $t!_{\vec{\mathcal{E}}^\Delta}$ is a constructor term. Suppose not, i.e., there is a $t \in T_\Sigma$ such that $t!_{\vec{\mathcal{E}}^\Delta}$ is not a constructor term. But since we have an inclusion of rewrite relations $\to_{\vec{\mathcal{E}}_0} \subset \to_{\vec{\mathcal{E}}^\Delta}$ and $\vec{\mathcal{E}}_0$ is sufficiently complete, this means that $t!_{\vec{\mathcal{E}}^\Delta}$ must contain a subterm of minimal size of the form $f(\vec{v})$ with $f \in \Delta$ and the terms $\vec{v}$ constructor terms. But this is impossible, since all such terms have been proved $\vec{\mathcal{E}}^\Delta$-reducible.

Fifth, for any $t \in T_\Sigma$, if $t \to^*_{\vec{\mathcal{E}}} v$ and $v$ is in $\vec{\mathcal{E}}$-canonical form, then $v$ is a constructor term. This follows from the containments of rewrite relations $\to_{\vec{\mathcal{E}}_0} \subset \to_{\vec{\mathcal{E}}^\Delta} \subset \to_{\vec{\mathcal{E}}}$, the fourth property above, and the sufficient completeness of $\vec{\mathcal{E}}_0$.

Finally, we are now ready to prove that $\vec{\mathcal{E}}$ is ground convergent. Note that, by the fifth property above, $\vec{\mathcal{E}}$ is then also sufficiently complete with respect to $\Omega$. Since we have the containment of ground rewrite relations $\to_{\vec{\mathcal{E}}^\Delta} \subset \to_{\vec{\mathcal{E}}}$, the ground convergence of $\vec{\mathcal{E}}$ will follow from the fourth and fifth properties above if we can prove that for each $t \in T_\Sigma$ and each ground constructor term $v$ such that $t \to^*_{\vec{\mathcal{E}}} v$ we have $v =_B t!_{\vec{\mathcal{E}}^\Delta}$.

**Lemma 1.** *For each $t \in T_\Sigma$, if $t \to^*_{\vec{\mathcal{E}}} u$ and $u$ is a constructor term, then $u =_{B_\Omega} t!_{\vec{\mathcal{E}}^\Delta}$.*

*Proof.* Suppose not. Let us choose a term $t \in T_\Sigma$ such that: (i) $t \to^*_{\vec{\mathcal{E}}} u$, $u$ is a constructor term, and $u \neq_{B_\Omega} t!_{\vec{\mathcal{E}}^\Delta}$, and (ii) for $>$ the RPO order modulo proving $\vec{\mathcal{E}}$ operationally terminating, $t$ is a minimal element among the set of terms in $T_\Sigma$ such that (i) holds. This can only happen if $t$ is not a constructor term. Therefore, we have $t \to_{\vec{\mathcal{E}}} t' \to^*_{\vec{\mathcal{E}}} u$. Note that $t > t'$. Therefore, by the minimality assumption for $t$, we must have $u =_{B_\Omega} t'!_{\vec{\mathcal{E}}^\Delta}$. Let us now consider the one-step rewrite $t \to_{\vec{\mathcal{E}}} t'$. This means that there is a rule $f(\vec{u}) \to r\ \mathbf{if}\ \Gamma$ in $\vec{U} \cup \vec{E}$ with the $\vec{u}$ constructor terms (rules in $\vec{U}$, though unconditional, also have this form), a ground substitution $\alpha$ and a term position $p$ such that $t|_p =_B f(\vec{u})\alpha$, $\Gamma\alpha$ holds in $\vec{\mathcal{E}}$, and $t' = t[r\alpha]_p$. Since $>$ is a $B$-compatible RPO order and all rules are assumed $>$-operationally-terminating, for each equality $w = w'$ in $\Gamma$ we must have $t > w\alpha, w'\alpha$. Therefore, by the minimality hypothesis on $t$, we must have $(w\alpha)!_{\vec{\mathcal{E}}^\Delta} =_{B_\Omega} (w\alpha)!_{\vec{\mathcal{E}}} =_{B_\Omega} (w'\alpha)!_{\vec{\mathcal{E}}} =_{B_\Omega} (w'\alpha)!_{\vec{\mathcal{E}}^\Delta}$, so that $\Gamma\alpha$ also holds in $\vec{\mathcal{E}}^\Delta$ and, for the same reason, $\Gamma\rho$ holds in $\vec{\mathcal{E}}^\Delta$ for the constructor substitution $\rho = \alpha!_{\vec{\mathcal{E}}^\Delta}$ obtained by normalizing each $\alpha(x)$ with $x$ in the domain of $\alpha$. Therefore, we have a rewrite $t[f(\vec{u})\rho]_p \to_{\vec{\mathcal{E}}^\Delta} t[r\rho]_p$. Furthermore, $t =_B t[f(\vec{u})\alpha]_p$, and we have rewrite sequences $t[f(\vec{u})\alpha]_p \to^*_{\vec{\mathcal{E}}^\Delta} t[f(\vec{u})\rho]_p$, and $t[r\alpha]_p \to^*_{\vec{\mathcal{E}}^\Delta} t[r\rho]_p$, and since $t > t' = t[r\alpha]_p$, we must have $u =_{B_\Omega} t[r\rho]_p!_{\vec{\mathcal{E}}^\Delta}$. In summary, we have the sequence of rewrites in $\vec{\mathcal{E}}^\Delta$,

$$t[f(\vec{u})\alpha]_p \to^*_{\vec{\mathcal{E}}^\Delta} t[f(\vec{u})\rho]_p \to_{\vec{\mathcal{E}}^\Delta} t[r\rho]_p \to^*_{\vec{\mathcal{E}}^\Delta} t[r\rho]_p!_{\vec{\mathcal{E}}^\Delta}$$

with $u =_{B_\Omega} t[r\rho]_p!_{\vec{\mathcal{E}}^\Delta}$. But by $t =_B t[f(\vec{u})\alpha]_p$ and the convergence of $\vec{\mathcal{E}}^\Delta$ we also must have $t!_{\vec{\mathcal{E}}^\Delta} =_{B_\Omega} t[r\rho]_p!_{\vec{\mathcal{E}}^\Delta} =_{B_\Omega} u$, contradicting the assumption $u \neq_{B_\Omega} t!_{\vec{\mathcal{E}}^\Delta}$, as desired. $\square$

This finishes the proof of Theorem 1. $\square$

## References

1. Aoto, T., Toyama, Y.: Ground confluence prover based on rewriting induction. In: 1st International Conference on Formal Structures for Computation and Deduction, FSCD 2016. LIPIcs, vol. 52, pp. 33:1–33:12. Schloss Dagstuhl - Leibniz-Zentrum für Informatik (2016)
2. Aoto, T., Yoshida, J., Toyama, Y.: Proving confluence of term rewriting systems automatically. In: Treinen, R. (ed.) RTA 2009. LNCS, vol. 5595, pp. 93–102. Springer, Heidelberg (2009). https://doi.org/10.1007/978-3-642-02348-4_7
3. Becker, K.: Proving ground confluence and inductive validity in constructor based equational specifications. In: Gaudel, M.-C., Jouannaud, J.-P. (eds.) CAAP 1993. LNCS, vol. 668, pp. 46–60. Springer, Heidelberg (1993). https://doi.org/10.1007/3-540-56610-4_55
4. Bouhoula, A.: Simultaneous checking of completeness and ground confluence for algebraic specifications. ACM Trans. Comput. Log. **10**(3), 20:1–20:33 (2009)
5. Bouhoula, A., Jouannaud, J.P.: Automata-driven automated induction. Inf. Comput. **169**(1), 1–22 (2001)
6. Bouhoula, A., Rusinowitch, M.: Implicit induction in conditional theories. J. Autom. Reason. **14**(2), 189–235 (1995). https://doi.org/10.1007/BF00881856
7. Clavel, M., et al.: All About Maude - A High-Performance Logical Framework. LNCS, vol. 4350. Springer, Heidelberg (2007). https://doi.org/10.1007/978-3-540-71999-1
8. Comon, H.: Sufficient completeness, term rewriting systems and “anti-unification”. In: Siekmann, J.H. (ed.) CADE 1986. LNCS, vol. 230, pp. 128–140. Springer, Heidelberg (1986). https://doi.org/10.1007/3-540-16780-3_85
9. Dershowitz, N., Jouannaud, J.P.: Rewrite systems. In: van Leeuwen, J. (ed.) Handbook of Theoretical Computer Science, vol. B, pp. 243–320. North-Holland (1990)
10. Durán, F., Lucas, S., Meseguer, J.: Termination modulo combinations of equational theories. In: Ghilardi, S., Sebastiani, R. (eds.) FroCoS 2009. LNCS (LNAI), vol. 5749, pp. 246–262. Springer, Heidelberg (2009). https://doi.org/10.1007/978-3-642-04222-5_15
11. Durán, F., Meseguer, J.: On the Church-Rosser and coherence properties of conditional order-sorted rewrite theories. J. Algebraic Log. Program. **81**, 816–850 (2012)
12. Durán, F., Meseguer, J., Rocha, C.: Ground confluence of order-sorted conditional specifications modulo axioms. J. Log. Algebraic Methods Program. **111**, 100513 (2020)
13. Escobar, S., Sasse, R., Meseguer, J.: Folding variant narrowing and optimal variant termination. J. Algebraic Log. Program. **81**, 898–928 (2012)
14. Fribourg, L.: A strong restriction of the inductive completion procedure. J. Symb. Comput. **8**(3), 253–276 (1989)
15. Futatsugi, K., Diaconescu, R.: CafeOBJ Report. World Scientific, Singapore (1998)
16. Ganzinger, H.: Ground term confluence in parametric conditional equational specifications. In: Brandenburg, F.J., Vidal-Naquet, G., Wirsing, M. (eds.) STACS 1987. LNCS, vol. 247, pp. 286–298. Springer, Heidelberg (1987). https://doi.org/10.1007/BFb0039613
17. Göbel, R.: Ground confluence. In: Lescanne, P. (ed.) RTA 1987. LNCS, vol. 256, pp. 156–167. Springer, Heidelberg (1987). https://doi.org/10.1007/3-540-17220-3_14
18. Goguen, J., Meseguer, J.: Order-sorted algebra I: equational deduction for multiple inheritance, overloading, exceptions and partial operations. Theoret. Comput. Sci. **105**, 217–273 (1992)
19. Goguen, J., Winkler, T., Meseguer, J., Futatsugi, K., Jouannaud, J.P.: Introducing OBJ. In: Software Engineering with OBJ: Algebraic Specification in Action, pp. 3–167. Kluwer (2000)
20. Gutiérrez, R., Meseguer, J., Skeirik, S.: The Maude termination assistant. In: Preproceedings of WRLA (2018)
21. Gutiérrez, R., Meseguer, J., Rocha, C.: Order-sorted equality enrichments modulo axioms. Sci. Comput. Program. **99**, 235–261 (2015)
22. Guttag, J.V., Horning, J.J.: The algebraic specification of abstract data types. Acta Inform. **10**, 27–52 (1978)
23. Hendrix, J., Clavel, M., Meseguer, J.: A sufficient completeness reasoning tool for partial specifications. In: Giesl, J. (ed.) RTA 2005. LNCS, vol. 3467, pp. 165–174. Springer, Heidelberg (2005). https://doi.org/10.1007/978-3-540-32033-3_13
24. Hendrix, J., Meseguer, J.: On the completeness of context-sensitive order-sorted specifications. In: Baader, F. (ed.) RTA 2007. LNCS, vol. 4533, pp. 229–245. Springer, Heidelberg (2007). https://doi.org/10.1007/978-3-540-73449-9_18
25. Hendrix, J., Meseguer, J., Ohsaki, H.: A sufficient completeness checker for linear order-sorted specifications modulo axioms. In: Furbach, U., Shankar, N. (eds.) IJCAR 2006. LNCS (LNAI), vol. 4130, pp. 151–155. Springer, Heidelberg (2006). https://doi.org/10.1007/11814771_14
26. Hirokawa, N., Klein, D.: Saigawa: a confluence tool. In: Proceedings of 1st International Workshop on Confluence (IWC 2012), p. 57 (2011). http://cl-informatik.uibk.ac.at/iwc/iwc2012.pdf
27. Jouannaud, J.P., Kounalis, E.: Automatic proofs by induction in theories without constructors. Inf. Comput. **82**(1), 1–33 (1989)
28. Kapur, D., Narendran, P., Otto, F.: On ground-confluence of term rewriting systems. Inf. Comput. **86**(1), 14–31 (1990)
29. Kapur, D., Narendran, P., Rosenkrantz, D.J., Zhang, H.: Sufficient-completeness, ground-reducibility and their complexity. Int. J. Biometeorol. **36**(4), 311–350 (1991). https://doi.org/10.1007/BF01212959
30. Kikuchi, K., Aoto, T.: Simple derivation systems for proving sufficient completeness of non-terminating term rewriting systems. In: 41st IARCS Annual Conference on Foundations of Software Technology and Theoretical Computer Science, FSTTCS 2021. LIPIcs, vol. 213, pp. 49:1–49:15. Schloss Dagstuhl - Leibniz-Zentrum für Informatik (2021)
31. Kirchner, C.: Order-sorted equational unification. Technical report 954. INRIA Lorraine & LORIA, Nancy, France, December 1988
32. Lucas, S., Meseguer, J.: Normal forms and normal theories in conditional rewriting. J. Log. Algebr. Meth. Program. **85**(1), 67–97 (2016)
33. Meseguer, J.: Checking sufficient completeness by inductive theorem proving. In: Bae, K. (ed.) WRLA 2022. LNCS, vol. 13252, pp. 171–190. Springer, Cham (2022)
34. Meseguer, J., Skeirik, S.: Inductive reasoning with equality predicates, contextual rewriting and variant-based simplification. In: Escobar, S., Martí-Oliet, N. (eds.) WRLA 2020. LNCS, vol. 12328, pp. 114–135. Springer, Cham (2020). https://doi.org/10.1007/978-3-030-63595-4_7
35. Meseguer, J.: Conditional rewriting logic as a unified model of concurrency. Theoret. Comput. Sci. **96**(1), 73–155 (1992)
36. Meseguer, J.: Membership algebra as a logical framework for equational specification. In: Presicce, F.P. (ed.) WADT 1997. LNCS, vol. 1376, pp. 18–61. Springer, Heidelberg (1998). https://doi.org/10.1007/3-540-64299-4_26
37. Meseguer, J.: Variant-based satisfiability in initial algebras. Sci. Comput. Program. **154**, 3–41 (2018)
38. Meseguer, J., Skeirik, S.: Equational formulas and pattern operations in initial order-sorted algebras. Formal Aspects Comput. **29**(3), 423–452 (2017). https://doi.org/10.1007/s00165-017-0415-5
39. Nakamura, M., Ogata, K., Futatsugi, K.: Incremental proofs of termination, confluence and sufficient completeness of OBJ specifications. In: Iida, S., Meseguer, J., Ogata, K. (eds.) Specification, Algebra, and Software. LNCS, vol. 8373, pp. 92–109. Springer, Heidelberg (2014). https://doi.org/10.1007/978-3-642-54624-2_5
40. Peterson, G.E., Stickel, M.E.: Complete sets of reductions for some equational theories. J. Assoc. Comput. Mach. **28**(2), 233–264 (1981)
41. Plaisted, D.A.: A logic for conditional term rewriting systems. In: Kaplan, S., Jouannaud, J.-P. (eds.) CTRS 1987. LNCS, vol. 308, pp. 212–227. Springer, Heidelberg (1988). https://doi.org/10.1007/3-540-19242-5_16
42. Shiraishi, T., Kikuchi, K., Aoto, T.: A proof method for local sufficient completeness of term rewriting systems. In: Cerone, A., Ölveczky, P.C. (eds.) ICTAC 2021. LNCS, vol. 12819, pp. 386–404. Springer, Cham (2021). https://doi.org/10.1007/978-3-030-85315-0_22
43. Sternagel, T., Middeldorp, A.: Conditional confluence (system description). In: Dowek, G. (ed.) RTA 2014. LNCS, vol. 8560, pp. 456–465. Springer, Cham (2014). https://doi.org/10.1007/978-3-319-08918-8_31
44. Thiel, J.J.: Stop losing sleep over incomplete data type specification. In: Kennedy, K. (ed.) Proceedings of Eleventh Symposium on Principles of Programming Languages. Association for Computing Machinery (1984)
45. Zankl, H., Felgenhauer, B., Middeldorp, A.: CSI – a confluence tool. In: Bjørner, N., Sofronie-Stokkermans, V. (eds.) CADE 2011. LNCS (LNAI), vol. 6803, pp. 499–505. Springer, Heidelberg (2011). https://doi.org/10.1007/978-3-642-22438-6_38
46. Zhang, H., Remy, J.-L.: Contextual rewriting. In: Jouannaud, J.-P. (ed.) RTA 1985. LNCS, vol. 202, pp. 46–62. Springer, Heidelberg (1985). https://doi.org/10.1007/3-540-15976-2_2

[^1]: If $B = B_0 \uplus U$, with $B_0$ associativity and/or commutativity axioms, and $U$ identity axioms, the *$B$-preregularity* notion can be *broadened* by requiring only that: (i) $\Sigma$ is *$B_0$-preregular* in the standard sense that $ls(u\rho) = ls(v\rho)$ for all $u = v \in B_0$ and substitutions $\rho$; and (ii) the axioms $U$ oriented as rules $\vec{U}$ are *sort-decreasing* in the sense explained below.

[^2]: Furthermore, for any $f$ that is commutative we always assume a top typing $f : s\, s \to s_0$ with all other typings of the form $f : s'\, s' \to s'_0$, with $s \leq s'$, $s_0 \leq s'_0$. Regarding the absence of unit element axioms, they are precisely the equations $U$, that will be used as rules $\vec{U}$ (see, e.g., Example 1). The point is that, for both confluence and termination purposes, if $\vec{\mathcal{G}}$ has axioms $B \uplus U$, with $B$ associative and/or commutative axioms and $U$ unit element axioms, then the axioms $U$ can be eliminated by turning them into rules $\vec{U}$ thanks to the semantics-preserving theory transformation $\vec{\mathcal{G}} \mapsto \vec{\mathcal{G}}^U$ defined in [10], so that the axioms of the semantically equivalent $\vec{\mathcal{G}}^U$ are just $B$. Therefore, our results apply as well to theories $\vec{\mathcal{G}}$ with axioms $B \uplus U$ such that $\vec{\mathcal{G}}^U$ has the properties (i)–(vi) listed in what follows.

[^3]: Since axioms $B$ are primarily used to specify constructor data structures, in actual practice, limiting axioms for defined symbols to just commutativity is a mild restriction. Furthermore, this restriction can be removed *a posteriori* in the following sense. After $\vec{\mathcal{E}}$ has been shown ground convergent and sufficiently complete, if we can prove by inductive theorem proving that the initial algebra $T_{\mathcal{E}}$ does satisfy additional associativity and/or commutativity axioms for some binary $f \in \Delta$, then we can add to $\vec{\mathcal{E}}$: (a) those extra axioms for $f$, and (b) the $A$-, resp. AC-extensions (see [40]) of the rules $\vec{E}_f$ in the sense of (iv) below (to ensure $B$-coherence). One can then show that the theory thus extended is also ground convergent and sufficiently complete if its rules remain operationally terminating modulo the extended axioms. For example, in the MULTISET-ALGEBRA module of Example 1, we can prove the associativity and commutativity of the intersection operator $\cap$ as inductive theorems and then add those properties as axioms of $\cap$ (the AC-extensions of $\vec{E}_\cap$ do not need to be added explicitly: they are added automatically by Maude).

[^4]: For a detailed definition of CCPs in an order-sorted setting see [11].

[^5]: The ground joinability of the CCP $\varphi \Rightarrow t = t'$ is normally stated as the joinability $t\alpha \downarrow t'\alpha$ for all ground substitutions $\alpha$ such that $\mathcal{E}_0 \vdash \varphi\alpha$. However, since, by ground convergence and sufficient completeness of $\vec{\mathcal{E}}_0$ and the sort of all variables being in $S$, any such $\alpha$ can be normalized to a ground constructor substitution $\alpha!_{\vec{\mathcal{E}}_0}$, it can easily be shown that the CCP is ground joinable iff the property $t \downarrow t' \mid \varphi$ holds.
