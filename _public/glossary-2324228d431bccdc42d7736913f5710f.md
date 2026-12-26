# 📖 Glossary

## Glossary of Logical Terms

### Propositions and Predicates

#### Proposition
**DEF:** A **proposition** is a declarative statement that is either *true* or *false*, but not both.

It makes an assertion about reality and can be evaluated for truth. The linguistic form (English, math symbols, etc.) doesn’t matter; what matters is whether the content has a definite truth value.

**Examples:**
- "The Earth orbits the Sun" is a proposition because it can be evaluated as true.
- "The Moon is made of cheese." (False)
- "2 + 2 = 4" (True)
- "Every even integer greater than 2 is the sum of two primes." (Goldbach's Conjecture: no one yet knows whether it is true or false, but it must be one or the other, so it is a proposition.)

**Non-examples** (these may look like propositions, but they are not):
- "$x + 2 = 5$" - its truth depends on the value of $x$. (See [Propositional Function](#propositional-function).)
- "This sentence is false." - a paradox: if it is true, then it is false, and if it is false, then it is true.
- "$2 + 3$" - an expression with a value, but it makes no claim. In contrast, "$2 + 3 = 6$" is a (false) proposition.
- "Is 7 a prime number?" - a question, not a declarative statement.

---

#### Simple (Non-Compound) Proposition
**DEF:** A **simple proposition** (or **atomic proposition**) is a proposition that contains no logical connectives, so it cannot be broken down into smaller propositions.

Words such as "and" do not always act as logical connectives.

**Examples:**
- "The Earth orbits the Sun" - true
- "The Moon is made of cheese" - false
- "2 + 2 = 4" - true
- "7 is odd" - true. Compare with "7 is not even", which is compound.
- "Alice and Bob are siblings" - here "and" joins two names, not two propositions.

**Non-examples** (these may look like simple propositions, but they are not):
- "7 is not even." - a compound proposition, $\neg p$, where $p$ is "7 is even".
- "Alice and Bob are cadets." - a compound proposition, $p \land q$, where $p$ is "Alice is a cadet" and $q$ is "Bob is a cadet".
- "Neither 4 nor 6 is prime." - a compound proposition, $\neg p \land \neg q$, where $p$ is "4 is prime" and $q$ is "6 is prime".
- "$x$ is even." - not a proposition until $x$ is given a value. It is a [propositional function](#propositional-function).

---

#### Compound Proposition
**DEF:** A **compound proposition** is a proposition formed from **one or more** propositions using logical connectives: **not** ($\neg$), **and** ($\land$), **or** ($\lor$), **if...then** ($\to$), and **if and only if** ($\leftrightarrow$).

Its truth value is determined by the truth values of its component propositions.

**Examples:**
- "The Earth orbits the Sun **and** 2 + 2 = 4" - combines two true propositions using $\land$.
- "If it rains, then the ground gets wet" - implication using $\to$.
- "Either the Moon is made of cheese **or** pigs can fly" - disjunction using $\lor$.
- "7 is **not** even" - negation using $\neg$. It has only one component proposition, "7 is even".
- "Alice **and** Bob are cadets" - conjunction using $\land$. It means "Alice is a cadet" $\land$ "Bob is a cadet".

**Non-examples** (these may look like compound propositions, but they are not):
- "Alice and Bob are siblings." - a simple proposition. Here "and" joins two names, not two propositions; the sentence states a single relation between Alice and Bob.
- "The sum of 2 and 3 is 5." - a simple proposition. Here "and" is part of the phrase "the sum of 2 and 3".
- "$x > 5$ and $x < 10$" - not a proposition until $x$ is given a value. It is a compound [propositional function](#propositional-function).

---

#### Predicate
**DEF:** A **predicate** is a property of a subject or a relation among subjects, such as "is mortal" or "is taller than".

It is written as a function, such as $\text{Mortal}(x)$ or $\text{Taller}(x, y)$, that gives a truth value when applied to specific subjects.


**Examples:**
- In "Socrates is mortal", "is mortal" is the predicate and "Socrates" is the subject. In predicate logic, the predicate is $\text{Mortal}(x)$, and the sentence is $\text{Mortal}(\text{Socrates})$.
- IsTall(x): "x is tall"
- Loves(x, y): "x loves y"
- Prime(n): "n is a prime number"

**Non-examples** (these may look like predicates, but they are not):
- "Socrates" - a subject, not a property or relation.
- "Socrates is mortal" - a complete proposition, $\text{Mortal}(\text{Socrates})$. The predicate is only the "is mortal" part.
- "the mother of $x$" - gives a person, not a truth value, when $x$ is assigned. In contrast, "$x$ is the mother of $y$" expresses a predicate, $\text{Mother}(x, y)$.
- "$x + 2$" - gives a number, not a truth value, when $x$ is assigned. In contrast, "$x > 2$" expresses a predicate, "is greater than 2".

**Predicate vs. proposition:** A predicate is only the property or relation, with the subject left open, so it is neither true nor false by itself. A proposition is a complete statement that is either true or false.

It works like a function in programming: the predicate is `is_prime`, and the proposition is `is_prime(7)`, which evaluates to `True`.

| | Predicate | Proposition |
|---|---|---|
| **What it is** | A property or relation | A complete statement |
| **Example** | "is prime", $\text{Prime}(n)$ | "7 is prime", $\text{Prime}(7)$ |
| **True or false?** | Neither, until it is applied to a subject | Exactly one of the two |

A predicate becomes a proposition in two ways:
- **Apply it to specific subjects:** $\text{Prime}(7)$ is true, and $\text{Prime}(8)$ is false.
- **Quantify its variables:** over the positive integers, $\forall n\,\text{Prime}(n)$ ("every $n$ is prime") is false, and $\exists n\,\text{Prime}(n)$ ("some $n$ is prime") is true.

---

#### Propositional Function

**DEF:** A **propositional function** is a statement containing one or more variables that becomes a **proposition** when every variable is either assigned a value from its **domain** (the set of values it can take) or bound by a quantifier ($\forall$ or $\exists$).

Until then, it is neither true nor false.

**Examples** (the domain is the real numbers):

* $P(x):\; x > 5$ — not a proposition until $x$ is given a value.
* $P(7)$ is the proposition $7 > 5$, which is **true**.
* $P(3)$ is the proposition $3 > 5$, which is **false**.
* $Q(x,y):\; x + y = 10$ — becomes a proposition once values of $x$ and $y$ are specified.
* $Q(3,y):\; 3 + y = 10$ - still a propositional function, because $y$ has no value.
* $x + 0 = x$ - a propositional function even though it is true for every $x$, because $x$ has no value and is not bound by a quantifier.

**Non-examples** (these may look like propositional functions, but they are not):
* $7 > 5$ - already a (true) proposition, because it has no variables. It is $P(7)$.
* $\forall x\,(x > 5)$ - already a (false) proposition, because $x$ is bound by a quantifier.
* $\exists x\,(x > 5)$ - already a (true) proposition, because $x$ is bound by a quantifier.
* $x + 2$ - an expression that gives a number, not a truth value, when $x$ is assigned a value.
* "Is $x$ even?" - a question, even after $x$ is assigned a value.

**Predicate vs. propositional function:** In practice, propositional functions and predicates often look the same ($P(x)$, $Q(x,y)$), but **predicate** emphasizes the meaning (the property/relationship), while **propositional function** emphasizes the form (a function that turns into a proposition when variables are instantiated).

---

### Conditional Statements

#### Conditional Proposition
**DEF:** A **conditional proposition** is a compound proposition of the form "If $p$, then $q$", written $p \to q$. The "if" part, $p$, is the **antecedent** (or **hypothesis**), and the "then" part, $q$, is the **consequent**. It is false only when $p$ is true and $q$ is false; otherwise, it is true.

Asserting $p \to q$ does not assert $p$ or $q$. It says only that if $p$ is true, then $q$ is also true.

| $p$ | $q$ | $p \to q$ |
|:---:|:---:|:---:|
| T | T | T |
| T | F | F |
| F | T | T |
| F | F | T |

**Why is $p \to q$ true when $p$ is false?** Think of a promise: "If you score 90 or above, then you get an A." The promise is broken only if you score 90 or above and do *not* get an A. If you score below 90, the promise is not broken, whatever your grade. When $p$ is false, $p \to q$ is called **vacuously true**.

**Ways to say $p \to q$ ($p$ implies $q$):**

| Phrase | What it emphasizes |
|---|---|
| If $p$, then $q$ | $p$ guarantees $q$ |
| $p$ is **sufficient** for $q$ | $p$ is enough to get $q$ |
| $p$ **only if** $q$ | $p$ can't be true without $q$ |
| $q$ is **necessary** for $p$ | without $q$, there is no $p$ |

The first two read the conditional forward ($p \to q$). The last two are closer to the [contrapositive](#contrapositive), $\neg q \to \neg p$, which is logically equivalent. Note that "$p$ only if $q$" is not the same as "$p$ if $q$", which is $q \to p$.

**Examples:**
- "If it rains, then the ground gets wet." The antecedent is "it rains", and the consequent is "the ground gets wet".
- "If the Moon is made of cheese, then $2 + 2 = 4$." This is vacuously true because the antecedent is false. The two parts are unrelated, but a conditional does not require $p$ to cause $q$.
- "If 7 is prime, then 7 is even." This is false because the antecedent is true and the consequent is false.

**Non-examples** (these may look like conditional propositions, but they are not):
- "If the light is red, stop." - the "then" part is a command, not a proposition.
- "It is raining, so the ground is wet." - an argument. It asserts that it is raining, but a conditional does not assert its antecedent.
- "You get an A if and only if you score 90 or above." - a **biconditional**, $p \leftrightarrow q$, which goes both ways.

---

#### Converse

**DEF:** The **converse** of a conditional proposition $p \to q$ is the statement $q \to p$.

It is formed by **swapping** the antecedent and the consequent.
The converse is **not** logically equivalent to the original statement in general.

**Examples:**

* Original: "If it rains, then the ground gets wet." ($p \to q$)
* Converse: "If the ground gets wet, then it rains." ($q \to p$) — This is not always true (sprinklers, for example).

---

#### Inverse

**DEF:** The **inverse** of a conditional proposition $p \to q$ is the statement $\neg p \to \neg q$.

It is formed by **negating** both the antecedent and the consequent without swapping them.
The inverse is **not** logically equivalent to the original statement in general.

**Examples:**

* Original: "If it rains, then the ground gets wet." ($p \to q$)
* Inverse: "If it does not rain, then the ground does not get wet." ($\neg p \to \neg q$) — Not always true (sprinklers again).

---

#### Contrapositive

**DEF:** The **contrapositive** of a conditional proposition $p \to q$ is the statement $\neg q \to \neg p$.

It is formed by **swapping** and **negating** both the antecedent and the consequent.
The contrapositive **is logically equivalent** to the original statement.

**Examples:**

* Original: "If it rains, then the ground gets wet." ($p \to q$)
* Contrapositive: "If the ground does not get wet, then it did not rain." ($\neg q \to \neg p$) — Always true if the original is true.

**Why does "$p$ only if $q$" mean $p \to q$?** The contrapositive explains it:
1. "$p$ only if $q$" says that $p$ can't be true without $q$.
2. In other words, "if not $q$, then not $p$": $\neg q \to \neg p$.
3. This is the contrapositive of $p \to q$, so it is logically equivalent to "if $p$, then $q$".

For example, let $p$ be "you score 90 or above" and $q$ be "you get an A". These three statements are logically equivalent:
- **$p$ only if $q$:** "You score 90 or above only if you get an A."
- **$\neg q \to \neg p$:** "If you do not get an A, then you did not score 90 or above."
- **$p \to q$:** "If you score 90 or above, then you get an A."

"Only if" does not mean that $q$ happens first or causes $p$. Getting an A does not cause the score; it means only that a score of 90 or above never occurs without an A.

---

#### Comparing the Four Forms

| $p$ | $q$ | Conditional $p \to q$ | Contrapositive $\neg q \to \neg p$ | Converse $q \to p$ | Inverse $\neg p \to \neg q$ |
|:---:|:---:|:---:|:---:|:---:|:---:|
| T | T | T | T | T | T |
| T | F | F | F | T | T |
| F | T | T | T | F | F |
| F | F | T | T | T | T |

- The conditional and its contrapositive have identical columns, so they are **logically equivalent**.
- The converse and the inverse also have identical columns, so they are **logically equivalent** to each other. The inverse is the contrapositive of the converse.
- The conditional is **not** logically equivalent to its converse or its inverse.

---

#### Biconditional Proposition
**DEF:** A **biconditional proposition** is a compound proposition of the form "$p$ if and only if $q$", written $p \leftrightarrow q$. It is true when $p$ and $q$ have the same truth value, and false otherwise.

"If and only if" is often abbreviated **iff**.

| $p$ | $q$ | $p \leftrightarrow q$ |
|:---:|:---:|:---:|
| T | T | T |
| T | F | F |
| F | T | F |
| F | F | T |

It combines a conditional and its [converse](#converse): $p \leftrightarrow q$ is logically equivalent to $(p \to q) \land (q \to p)$. For this reason, it is also stated as "$p$ is **necessary and sufficient** for $q$".

**Examples:**
- "6 is even if and only if 6 is divisible by 2." This is true because both parts are true.
- "7 is even if and only if 7 is divisible by 2." This is true because both parts are false.
- "7 is prime if and only if 7 is even." This is false because the first part is true and the second part is false.

**Non-example** (this may look like a biconditional proposition, but it is not):
- "If 6 is divisible by 4, then 6 is even." - a conditional, which goes only one way. It is true, but its converse, "If 6 is even, then 6 is divisible by 4", is false.

---

### Arguments and Reasoning

#### Argument
**DEF:** An **argument** is a group of propositions in which some (premises) are intended to support another (conclusion).

It's the fundamental structure of reasoning. An argument is **valid** or **invalid**, not true or false. Only propositions are true or false. (See [Validity](#validity-valid).)

An argument is not the same as a conditional ("If $p$, then $q$"). See [Argument vs. Conditional](#argument-vs-conditional) for a comparison.

**Example:**
   - Premise: All birds have feathers.
   - Premise: A sparrow is a bird.
   - Conclusion: Therefore, a sparrow has feathers.

**Example:**
   - Premise: If you study, you will pass.
   - Premise: You studied.
   - Conclusion: Therefore, you will pass.

**Non-examples** (these may look like arguments, but they are not):
- "If it is raining, then the ground is wet." - a conditional. It does not claim that either part is true.
- "It is raining. The ground is wet." - two propositions, but neither is offered as support for the other.
- "The ground is wet because it rained last night." - usually an explanation. It says why something already accepted is true, rather than trying to prove it.

---

#### Premise
**DEF:** A **premise** is a proposition assumed or asserted to be true in an argument in order to support its conclusion.

Do not confuse it with the **antecedent** (or **hypothesis**), which is the "if" part of a conditional. Asserting "If p, then q" does not assert p.

**Example:**
   - Premise: If it rains, then the ground gets wet.
   - Premise: It is raining.
   - Conclusion: Therefore, the ground is wet.

Being a premise is a role in an argument, not a type of statement:
- **A premise can be false.** "All cats are reptiles" can be a premise. The argument can still be valid, but it is not sound.
- **The same proposition can play different roles.** "The ground is wet" is the conclusion above, but it is a premise in this argument: "If the ground is wet, then the game is canceled. The ground is wet. Therefore, the game is canceled."

**Non-examples** (these may look like premises, but they are not):
- "it rains" in "If it rains, then the ground gets wet" - the antecedent. The premise is the whole conditional.
- "Therefore, the ground is wet." - the conclusion, which is the statement being supported.
- "Is it raining?" - a question, not a proposition, so it cannot be a premise.
- "The Earth orbits the Sun." - by itself, just a proposition. It becomes a premise only when it is used to support a conclusion.

**Premise vs. antecedent:** A premise is a whole proposition that an argument claims is true. An antecedent is the "if" part inside a [conditional](#conditional-proposition), and it is only supposed.

| | Premise | Antecedent |
|---|---|---|
| **Part of** | An argument | A conditional |
| **Does the argument or conditional claim it is true?** | Yes, the argument does | No, the conditional does not, although it may be true |
| **Supports or leads to** | The conclusion | The consequent |

An antecedent can be true. In "If $3 > 2$, then $3 > 1$", the antecedent $3 > 2$ is true, but the conditional itself does not claim it. "If $3 > 5$, then $3 > 4$" is also a true conditional, and its antecedent is false. To claim the antecedent, state it separately as a premise:
   - Premise: If $3 > 2$, then $3 > 1$.
   - Premise: $3 > 2$.
   - Conclusion: Therefore, $3 > 1$.

The two valid arguments below share the premise "If it rains, then the ground gets wet" ($p \to q$), whose antecedent is "it rains" ($p$):

| | Argument 1 | Argument 2 |
|---|---|---|
| **Premise 1** | $p \to q$ | $p \to q$ |
| **Premise 2** | It rains. ($p$) | The ground does not get wet. ($\neg q$) |
| **Conclusion** | The ground gets wet. ($q$) | It does not rain. ($\neg p$) |

- In Argument 1, $p$ is both the antecedent and a premise, but only because Premise 2 asserts it separately.
- In Argument 2, $p$ is the antecedent but not a premise. The argument even concludes that $p$ is false.

The two are easy to confuse because "hypothesis" is used for both. To prove "If $n$ is even, then $n^2$ is even", a direct proof starts with "Assume $n$ is even." The antecedent then works as a premise within the proof, but the theorem itself does not claim that $n$ is even.

---

#### Conclusion
**DEF:** A **conclusion** is the proposition that is supported or proven by the premises in an argument.

Do not confuse it with the **consequent**, which is the "then" part of a conditional. Asserting "If p, then q" does not assert q.

**Example:**
   - Premise: All metals conduct electricity.
   - Premise: Copper is a metal.
   - Conclusion: Therefore, copper conducts electricity.

**A conclusion can be false or poorly supported.** In the third example under [Validity](#validity-valid), "Rex is a dog" is still the conclusion, even though the argument is invalid.

**Non-examples** (these may look like conclusions, but they are not):
- "the ground gets wet" in "If it rains, then the ground gets wet" - the consequent. The conditional does not claim that it is true.
- "Copper is a metal." in the argument above - a premise, because it gives support rather than receiving it.
- "Copper conducts electricity." - by itself, just a proposition. It becomes a conclusion only when premises are offered to support it.

---

#### Inference (Reasoning)
**DEF:** **Inference**, or **reasoning**, is the process of drawing a conclusion from premises.

An inference is **valid** if the conclusion necessarily follows from the premises. (See [Validity](#validity-valid).)

**Examples:**
- From "All dogs bark" and "Rex is a dog," we infer "Rex barks."
- From "If the light is red, then cars must stop" and "The light is red," infer "Cars must stop."
- From "All metals conduct electricity" and "Copper is a metal," infer "Copper conducts electricity."

**Valid inference patterns:** In the examples below, $p$ is "it rains" and $q$ is "the ground gets wet".

| Name | Premises | Conclusion | Example |
|---|---|---|---|
| **Modus ponens** | $p \to q$, $p$ | $q$ | It rains, so the ground gets wet. |
| **Modus tollens** | $p \to q$, $\neg q$ | $\neg p$ | The ground does not get wet, so it does not rain. |

**Invalid inference patterns:** These look similar, but the conclusion does not necessarily follow. Sprinklers could make the ground wet without rain.

| Name | Premises | Conclusion | Example |
|---|---|---|---|
| **Affirming the consequent** | $p \to q$, $q$ | $p$ | The ground gets wet, so it rains. |
| **Denying the antecedent** | $p \to q$, $\neg p$ | $\neg q$ | It does not rain, so the ground does not get wet. |

Affirming the consequent mistakes a conditional for its [converse](#converse), $q \to p$. Denying the antecedent mistakes it for its [inverse](#inverse), $\neg p \to \neg q$.

---

#### Validity (Valid)
**DEF:** An argument is **valid** if the conclusion necessarily follows from the premises.

Validity is about form, not the actual truth of the statements. To test an argument, ask: is it impossible for all the premises to be true and the conclusion false? If so, the argument is valid. A single counterexample, in which the premises are true and the conclusion is false, proves that it is invalid.

**DEF:** An argument is **sound** if it is valid and all its premises are true.

In mathematical logic, *sound* also describes a proof system that proves only what logically follows from the premises.

**Examples:**

1.
   - Premise: All cats are animals.
   - Premise: Felix is a cat.
   - Conclusion: Felix is an animal. ✅ Valid

2.
   - Premise: All cats are reptiles.
   - Premise: Felix is a cat.
   - Conclusion: Felix is a reptile. ✅ Valid (though the first premise is false, so the argument is not sound)

3.
   - Premise: Some dogs are brown.
   - Premise: Rex is brown.
   - Conclusion: Rex is a dog. ❌ Invalid (conclusion doesn't logically follow)

4.
   - Premise: All cats are animals.
   - Premise: All dogs are animals.
   - Conclusion: No cats are dogs. ❌ Invalid (every statement is true, but the conclusion doesn't follow from the premises)

A true conclusion does not make an argument valid. To see why example 4 is invalid, replace "dogs" with "pets": "All cats are animals. All pets are animals. Therefore, no cats are pets." The form is the same and the premises are true, but the conclusion is false.

---

#### Argument vs. Conditional
A [conditional](#conditional-proposition) is one proposition that says "*if* $p$, then $q$". An argument is a group of propositions that says "$p$ is true, *therefore* $q$ is true".

| | Conditional | Argument |
|---|---|---|
| **Example** | "If it is raining, then the ground is wet." | "It is raining. Therefore, the ground is wet." |
| **What it is** | One proposition | Two or more propositions |
| **Claims it is raining?** | No | Yes |
| **Claims the ground is wet?** | No | Yes |
| **Judged as** | True or false | Valid or invalid |
| **Typical words** | if, then, only if, implies | therefore, so, since, hence |

A conditional is often a premise in an argument. The argument in the table leaves this premise unstated, so it is not valid by form alone. The full version is valid:
   - Premise: If it is raining, then the ground is wet. ($p \to q$)
   - Premise: It is raining. ($p$)
   - Conclusion: Therefore, the ground is wet. ($q$)

An argument is valid exactly when the conditional "if all the premises are true, then the conclusion is true" holds in every possible case. For the argument above, this conditional is $((p \to q) \land p) \to q$, which is always true.

---

## Glossary of Proof-Related Terms

### Axiom
**DEF:** An **axiom** (or **postulate**) is a statement accepted without proof as a starting point for logical or mathematical reasoning.

An axiom is accepted within a particular system and does not have to hold in every system. For example, the parallel postulate is an axiom of Euclidean geometry, but it does not hold in non-Euclidean geometries.

**Examples:**
- In geometry: "Through any two points, there exists exactly one line."
- In arithmetic: "For any number $a$, $a + 0 = a$."
- In set theory: "Two sets are equal if they contain the same elements."

---

### Conjecture
**DEF:** A **conjecture** is a statement that is believed to be true based on observations or evidence but has not yet been proven or disproven.

**Examples:**
- Goldbach’s Conjecture: Every even integer greater than 2 is the sum of two primes.
- Collatz Conjecture
- Twin Prime Conjecture

---

### Proof
**DEF:** A **proof** is a logical argument demonstrating the truth of a theorem or proposition, using deductive reasoning from accepted premises, axioms, and previously established results.

**Examples:**
- A direct proof using definitions and logical steps.
- A proof by contradiction assuming the opposite and deriving a contradiction.
- An inductive proof involving base cases and inductive steps.

---

### Theorem
**DEF:** A **theorem** is a mathematical or logical statement that has been proven to be true based on previously established statements such as axioms, definitions, and earlier theorems.

**Examples:**
- Pythagorean Theorem: If a right triangle has legs of lengths $a$ and $b$ and a hypotenuse of length $c$, then $a^2 + b^2 = c^2$.
- Fundamental Theorem of Calculus
- Gödel’s Incompleteness Theorems

---

### Proposition (in proof context)
**DEF:** A **proposition** in the context of proofs is a statement that is proved true using logic and previously proven statements.

It is often considered less central or less important than a theorem. In some texts, a small result that is still worth proving may be called a proposition.

**Examples:**
- "The sum of two even integers is even."
- "The product of two odd integers is odd."

---

### Lemma
**DEF:** A **lemma** is a proven statement used as a stepping stone to prove a larger result (typically a theorem).

While it may be useful in its own right, its main role is as a helper theorem.

**Examples:**
- Euclid’s Lemma: If a prime divides a product, it divides at least one factor.
- "If $n^2$ is even, then $n$ is even" (for an integer $n$). This lemma is used to prove the theorem that $\sqrt{2}$ is irrational.

---

### Corollary
**DEF:** A **corollary** is a statement that follows readily and with little or no additional proof from a previously proven theorem or proposition.

**Examples:**
- Corollary to the Pythagorean Theorem: In a right triangle, the hypotenuse is longer than either leg.
- Corollary to "The product of an even integer and any integer is even": If $n$ is an even integer, then $n^2$ is even.
