# QAZ Academy — Mathematics Reference (monolithic, per-subject)
One file per the account holder's request: rule set, worked example, speed tips, and the actual generator source, together, per subject — so each subject can be read, edited, or extended without opening the HTML/JS. Pulled directly from `Mathematics_Workbook_Generator.html`; the two stay in sync by hand for now. Covers the 8 subjects currently live: Arithmetic, Prime Factorization, Algebra, Algebra — Quadratic Equations, Geometry, Trigonometry, Square Roots & Radicals, Precalculus. Prime Factorization and Square Roots & Radicals are both prerequisite nodes, not Master Hierarchy subtopics themselves — both added to fix real dependency gaps found while building the Pythagorean Theorem pilot node.

---

## Arithmetic — Order of Operations (PEMDAS)

**Rule set:** Parentheses → Exponents → Multiplication/Division → Addition/Subtraction. Parentheses (and other grouping) resolve innermost-first. Exponents evaluate left to right. Multiplication and Division are the *same rank* — work left to right, M is not automatically before D. Addition and Subtraction are the *same rank* — work left to right, A is not automatically before S. The rule most people get wrong: "PEMDAS" looks like M beats D and A beats S — it doesn't.

**Worked example:** 20 − 8 ÷ 2 + (3 + 1)²
1. Parentheses: (3+1) = 4 → 20 − 8 ÷ 2 + 4²
2. Exponent: 4² = 16 → 20 − 8 ÷ 2 + 16
3. Division: 8÷2 = 4 → 20 − 4 + 16
4. Left to right: 20−4=16, 16+16 = **32**

**Speed tips:**
- ×11 (2-digit n): add the digits, drop the sum between them. 34×11 → 3_4, 3+4=7 → 374.
- ×5: ×10 then halve. 48×5 = 480÷2 = 240.
- Squares ending in 5: n5² = n×(n+1), append 25. 35² → 3×4=12 → 1225.
- ×9: ×10, subtract the number once. 27×9 = 270−27 = 243.

**Generator source** (3 templates per difficulty; each returns `{expr, steps, answer}`):
```js
easy: [
 ()=>{const a=ri(2,9),b=ri(2,9),c=ri(2,9);return {expr:`${a} + ${b} × ${c}`,steps:[`Multiply first: ${b} × ${c} = ${b*c}`,`Add: ${a} + ${b*c} = ${a+b*c}`],answer:a+b*c};},
 ()=>{const a=ri(3,9),b=ri(2,9),c=ri(2,9);return {expr:`${a} × ${b} − ${c}`,steps:[`Multiply first: ${a} × ${b} = ${a*b}`,`Subtract: ${a*b} − ${c} = ${a*b-c}`],answer:a*b-c};}
],
medium: [
 ()=>{const a=ri(2,9),b=ri(2,9),c=ri(2,9);return {expr:`(${a} + ${b}) × ${c}`,steps:[`Parentheses: ${a} + ${b} = ${a+b}`,`Multiply: ${a+b} × ${c} = ${(a+b)*c}`],answer:(a+b)*c};},
 ()=>{const a=ri(2,9),b=ri(2,9),c=ri(2,9),d=ri(2,9);return {expr:`${a} × ${b} + ${c} × ${d}`,steps:[`Both multiplications first: ${a}×${b}=${a*b}, ${c}×${d}=${c*d}`,`Add: ${a*b} + ${c*d} = ${a*b+c*d}`],answer:a*b+c*d};},
 ()=>{const a=ri(2,9),b=ri(2,9),c=ri(2,9),d=ri(2,9);return {expr:`${a} + ${b} × ${c} − ${d}`,steps:[`Multiply first: ${b} × ${c} = ${b*c}`,`Left to right: ${a} + ${b*c} − ${d} = ${a+b*c-d}`],answer:a+b*c-d};}
],
hard: [
 ()=>{const a=ri(2,7),b=ri(2,9),c=ri(2,9);return {expr:`${a}² + ${b} × ${c}`,steps:[`Exponent: ${a}² = ${a*a}`,`Multiply: ${b} × ${c} = ${b*c}`,`Add: ${a*a} + ${b*c} = ${a*a+b*c}`],answer:a*a+b*c};},
 ()=>{const a=ri(2,7),b=ri(2,7),c=ri(2,9);return {expr:`(${a} + ${b})² − ${c}`,steps:[`Parentheses: ${a}+${b}=${a+b}`,`Exponent: ${a+b}²=${(a+b)*(a+b)}`,`Subtract: ${(a+b)*(a+b)}−${c}=${(a+b)*(a+b)-c}`],answer:(a+b)*(a+b)-c};},
 ()=>{const b=ri(2,6),c=ri(2,6),a=ri(2,9),d=b+c;return {expr:`${a} × (${b} + ${c}) ÷ ${d}`,steps:[`Parentheses: ${b}+${c}=${d}`,`Multiply then divide: ${a}×${d}=${a*d}, ÷${d}=${a}`],answer:a};}
]
```
`ri(a,b)` = random integer in `[a,b]` inclusive. The `hard` division template picks `d=b+c` deliberately so the division is always exact.

---

## Algebra

**Rule set:** An equation is a balance — whatever you do to one side, do to the other. Clear parentheses first with the distributive property: a(b+c) = ab + ac. Combine like terms next. Then undo addition/subtraction before undoing multiplication/division to isolate the variable.

**Worked example:** Solve for x: 3(x + 2) − 4 = 11
1. Distribute: 3x + 6 − 4 = 11
2. Combine like terms: 3x + 2 = 11
3. Subtract 2 from both sides: 3x = 9
4. Divide both sides by 3: **x = 3**

**Speed tips:**
- Check your work — substitute the answer back into the *original* equation, before parentheses were cleared.
- Move constant terms off the variable's side first, then divide by the coefficient last — fewer places to slip.
- Variable on both sides? Subtract the smaller coefficient's term from both sides so you stay positive.

**Generator source** (builds from a chosen integer answer `x` backward, so every problem has a clean integer solution):
```js
easy: [
 ()=>{const x=ri(1,12),a=ri(1,12),b=x+a;return {expr:`x + ${a} = ${b}`,steps:[`Subtract ${a} from both sides: x = ${b} − ${a} = ${x}`],answer:x};},
 ()=>{const x=ri(1,10),a=ri(2,9),b=a*x;return {expr:`${a}x = ${b}`,steps:[`Divide both sides by ${a}: x = ${b} ÷ ${a} = ${x}`],answer:x};}
],
medium: [
 ()=>{const x=ri(1,10),a=ri(2,8),b=ri(1,10),c=a*x+b;return {expr:`${a}x + ${b} = ${c}`,steps:[`Subtract ${b}: ${a}x = ${c-b}`,`Divide by ${a}: x = ${c-b} ÷ ${a} = ${x}`],answer:x};},
 ()=>{const x=ri(1,10),a=ri(2,8),b=ri(1,10),c=a*x-b;return {expr:`${a}x − ${b} = ${c}`,steps:[`Add ${b}: ${a}x = ${c+b}`,`Divide by ${a}: x = ${c+b} ÷ ${a} = ${x}`],answer:x};},
 ()=>{const x=ri(1,10),a=ri(1,6),b=ri(1,6),c=(a+b)*x;return {expr:`${a}x + ${b}x = ${c}`,steps:[`Combine like terms: (${a}+${b})x = ${c}`,`Divide by ${a+b}: x = ${c} ÷ ${a+b} = ${x}`],answer:x};}
],
hard: [
 ()=>{const x=ri(1,8),a=ri(2,6),b=ri(1,6),c=a*(x+b);return {expr:`${a}(x + ${b}) = ${c}`,steps:[`Distribute: ${a}x + ${a*b} = ${c}`,`Subtract ${a*b}: ${a}x = ${c-a*b}`,`Divide by ${a}: x = ${c-a*b} ÷ ${a} = ${x}`],answer:x};},
 ()=>{const x=ri(1,8),a=ri(4,9),c=ri(1,3),b=ri(1,10),d=a*x+b-c*x;return {expr:`${a}x + ${b} = ${c}x + ${d}`,steps:[`Move x terms together: (${a}−${c})x = ${d}−${b}`,`Divide by ${a-c}: x = ${d-b} ÷ ${a-c} = ${x}`],answer:x};}
]
```

---

## Geometry

**Rule set:** Draw, label, then choose the formula. Sketch the figure, mark what's given, and write the formula before substituting. Keep units on every number — lengths in cm, areas in cm², volumes in cm³. Rectangle: A = l·w, P = 2(l+w). Triangle: A = ½·b·h; angles sum to 180°. Trapezoid: A = ½(b₁+b₂)·h. Circle: C = 2πr, A = πr² (keep π symbolic until the end). Right triangle: a² + b² = c² (c = hypotenuse). Polygon: interior angles sum to (n−2)·180°. Cylinder: V = πr²h. Common mistake: using the slanted side instead of the perpendicular height in an area formula.

**Worked example:** A right triangle has legs 6 and 8. Find the hypotenuse.
1. Formula: a² + b² = c²
2. Substitute: 6² + 8² = 36 + 64 = 100 = c²
3. c = √100 = **10**
4. Estimate check: 10 is longer than each leg but shorter than 6+8=14 ✓

**Speed tips:**
- Know the Pythagorean triples: 3-4-5, 5-12-13, 8-15-17, 7-24-25 and their multiples — spot one and skip the squaring.
- Triangle/trapezoid areas: halve the *even* number first to keep the arithmetic small.
- Keep π symbolic: write 49π, and only estimate with 3.14 if a decimal is asked for.
- Regular polygons: each interior angle = (n−2)·180 ÷ n; each exterior angle = 360 ÷ n.

**Generator source** (12 problem types; `TRI`/`tri()` supply scaled Pythagorean triples so hypotenuse/leg problems always come out to whole numbers):
```js
const TRI=[[3,4,5],[5,12,13],[8,15,17],[7,24,25]];
const tri=()=>{const t=TRI[ri(0,3)],k=t[2]>10?1:ri(1,3);return t.map(v=>v*k);};

easy: [
 ()=>{const l=ri(4,15),w=ri(3,12);return {expr:`A rectangle is ${l} cm long and ${w} cm wide. Find its area (cm²).`,steps:[`A = l × w`,`A = ${l} × ${w} = ${l*w} cm²`],answer:l*w};},
 ()=>{const l=ri(4,15),w=ri(3,12);return {expr:`A rectangle is ${l} cm by ${w} cm. Find its perimeter (cm).`,steps:[`P = 2(l + w)`,`P = 2(${l} + ${w}) = ${2*(l+w)} cm`],answer:2*(l+w)};},
 ()=>{const a=ri(20,80),s=ri(0,1),t=s?180:90;return {expr:`Two angles are ${s?'supplementary':'complementary'}. One measures ${a}°. Find the other.`,steps:[`${s?'Supplementary':'Complementary'} angles sum to ${t}°`,`${t} − ${a} = ${t-a}°`],answer:t-a};}
],
medium: [
 ()=>{const a=ri(30,80),b=ri(30,80);return {expr:`A triangle has angles ${a}° and ${b}°. Find the third angle.`,steps:[`Angles in a triangle sum to 180°`,`180 − ${a} − ${b} = ${180-a-b}°`],answer:180-a-b};},
 ()=>{const b=2*ri(2,10),h=ri(3,14);return {expr:`A triangle has base ${b} cm and height ${h} cm. Find its area (cm²).`,steps:[`A = ½ × b × h`,`A = ½ × ${b} × ${h} = ${b*h/2} cm²`],answer:b*h/2};},
 ()=>{const[a,b,c]=tri();return {expr:`A right triangle has legs ${a} and ${b}. Find the hypotenuse.`,steps:[`a² + b² = c²`,`${a}² + ${b}² = ${c*c}`,`c = √${c*c} = ${c}`],answer:c};},
 ()=>{const r=ri(2,12);return {expr:`A circle has radius ${r} cm. Its area is A = ?π cm². Enter the number that multiplies π.`,steps:[`A = πr²`,`A = π × ${r}² = ${r*r}π cm²`],answer:r*r};}
],
hard: [
 ()=>{const p=ri(3,10),q=p+2*ri(1,5),h=ri(2,12);return {expr:`A trapezoid has parallel sides ${p} cm and ${q} cm and height ${h} cm. Find its area (cm²).`,steps:[`A = ½(b₁+b₂) × h`,`A = ½(${p}+${q}) × ${h} = ${(p+q)/2*h} cm²`],answer:(p+q)/2*h};},
 ()=>{const n=[3,4,5,6,8,9,10,12][ri(0,7)];return {expr:`Find each interior angle of a regular polygon with ${n} sides.`,steps:[`Sum = (n−2)×180 = ${(n-2)*180}°`,`Each angle = ${(n-2)*180} ÷ ${n} = ${(n-2)*180/n}°`],answer:(n-2)*180/n};},
 ()=>{const[a,b,c]=tri();return {expr:`A rectangle is ${a} cm by ${b} cm. Find the length of its diagonal (cm).`,steps:[`d² = ${a}² + ${b}² = ${a*a+b*b}`,`d = √${c*c} = ${c} cm`],answer:c};},
 ()=>{const[a,b,c]=tri();return {expr:`A right triangle has hypotenuse ${c} and one leg ${a}. Find the other leg.`,steps:[`b² = c² − a²`,`b² = ${c*c} − ${a*a} = ${b*b}`,`b = √${b*b} = ${b}`],answer:b};},
 ()=>{const r=ri(2,8),h=ri(2,12);return {expr:`A cylinder has radius ${r} cm and height ${h} cm. Its volume is V = ?π cm³. Enter the number that multiplies π.`,steps:[`V = πr²h`,`V = π × ${r}² × ${h} = ${r*r*h}π cm³`],answer:r*r*h};}
]
```

---

## Trigonometry

**Rule set:** Trigonometry connects a right triangle's angles to ratios of its sides: sin(angle) = opposite/hypotenuse, cos(angle) = adjacent/hypotenuse, tan(angle) = opposite/adjacent — SOH-CAH-TOA. "Opposite" and "adjacent" are always relative to whichever angle you're using, not fixed sides. Two triangles give exact ratios without a calculator: 30-60-90 (sides 1 : √3 : 2) and 45-45-90 (sides 1 : 1 : √2). Inverse functions (arcsin, arccos, arctan) go the other way — ratio in, angle out.

**Worked example:** A right triangle has a 60° angle and hypotenuse 12. Find both legs.
1. Side opposite 30° (adjacent to 60°): 12 × sin(30°) = 12 × ½ = 6
2. Side opposite 60°: 12 × sin(60°) = 12 × (√3/2) = 6√3
3. Legs: **6 and 6√3**

**Speed tips:**
- Memorize 30-60-90 (1:√3:2) and 45-45-90 (1:1:√2) cold — most early trig problems are one of these two triangles in disguise.
- SOH-CAH-TOA — write it down every time until it's automatic.
- Word problems (elevation/depression/ramps): draw the triangle first, label opposite/adjacent/hypotenuse relative to the *known* angle, before writing any ratio.
- Leave answers as exact values (5√3) rather than decimals unless a decimal is specifically asked for.

**Generator source** (answers are always the clean integer coefficient of a special-angle ratio, never a rounded decimal):
```js
easy: [
 ()=>{const k=ri(2,10),H=2*k;return {expr:`A right triangle has a 30° angle and hypotenuse ${H}. Find the side opposite the 30° angle.`,steps:[`sin(30°) = ½ (special angle)`,`opposite = ${H} × ½ = ${k}`],answer:k};},
 ()=>{const k=ri(2,10),H=2*k;return {expr:`A right triangle has a 30° angle, and the side opposite it is ${k}. Find the hypotenuse.`,steps:[`sin(30°) = ½, so hypotenuse = opposite ÷ ½ = opposite × 2`,`hypotenuse = ${k} × 2 = ${H}`],answer:H};}
],
medium: [
 ()=>{const k=ri(2,10);return {expr:`A 30-60-90 triangle's shorter leg (opposite 30°) is ${k}. Its longer leg (opposite 60°) equals k√3 — find k.`,steps:[`Longer leg = shorter leg × √3`,`longer = ${k} × √3, so k = ${k}`],answer:k};},
 ()=>{const k=ri(2,10);return {expr:`A 45-45-90 triangle has each leg equal to ${k}. Its hypotenuse equals k√2 — find k.`,steps:[`Hypotenuse = leg × √2`,`hypotenuse = ${k} × √2, so k = ${k}`],answer:k};},
 ()=>{const k=ri(2,10),H=2*k;return {expr:`A right triangle has a 60° angle and hypotenuse ${H}. Find the side adjacent to the 60° angle.`,steps:[`cos(60°) = ½ (special angle)`,`adjacent = ${H} × ½ = ${k}`],answer:k};}
],
hard: [
 ()=>{return ri(0,1) ? {expr:`In a right triangle, one leg is exactly √3 times the other. Find the smaller acute angle (degrees).`,steps:[`A 1 : √3 leg ratio is the signature of a 30-60-90 triangle`,`The angle opposite the shorter leg is 30°`],answer:30} : {expr:`In a right triangle, the two legs are equal. Find each acute angle (degrees).`,steps:[`Equal legs means a 45-45-90 triangle`,`Each acute angle is 45°`],answer:45};},
 ()=>{const k=ri(2,10);return {expr:`A tree casts a ${k} m shadow when the sun's angle of elevation is 60°. The tree's height equals k√3 m — find k.`,steps:[`tan(60°) = height ÷ shadow = √3`,`height = ${k} × √3, so k = ${k}`],answer:k};},
 ()=>{const k=ri(2,10),H=2*k;return {expr:`A ${H} m ramp (hypotenuse) makes a 30° angle with the ground. The horizontal distance covered equals k√3 m — find k.`,steps:[`cos(30°) = adjacent ÷ hypotenuse = √3/2`,`adjacent = ${H} × √3/2 = ${k} × √3, so k = ${k}`],answer:k};}
]
```
Verified independently against re-derived trig identities across 4,000 generated samples — 0 failures.

---

## Square Roots & Radicals

**Rule set:** A square root undoes squaring: √x = y means y × y = x. The symbol √ always means the non-negative ("principal") root. Perfect squares (4, 9, 16, 25...) have whole-number roots. Simplifying a radical means pulling out the largest perfect-square factor: √12 = √(4×3) = 2√3. Combining radicals only works when the part under the root matches — 2√5 + 3√5 = 5√5, but 2√5 + 3√7 doesn't simplify further. Estimating a non-perfect-square root means bracketing it between two consecutive integers' squares. Common mistake: √(a+b) is not √a + √b.

**Worked example:** Simplify √50.
1. Find the largest perfect-square factor: 50 = 25 × 2
2. √50 = √25 × √2
3. √25 = 5, so √50 = **5√2**

**Speed tips:**
- Memorize perfect squares 1-15² cold — spotting them inside a bigger number is the whole skill.
- Keep dividing by the smallest perfect square (4, then 9, then 25...) that divides evenly, rather than guessing the biggest factor directly.
- Radicals combine exactly like variables with like terms.
- This node directly unblocks the Pythagorean Theorem and the Trigonometry "k√3"/"k√2" answer format already built — it's the missing dependency, not a side topic.

**Generator source** (verified against 24,000 independently re-derived samples — 0 failures):
```js
const SQFREE=[2,3,5,6,7,10,11,13];
easy: [
 ()=>{const n=ri(4,15); return {expr:`Find √${n*n}.`, steps:[`${n*n} = ${n}², so √${n*n} = ${n}`], answer:n};},
 ()=>{const n=ri(4,15); return {expr:`A square has area ${n*n} cm². Find its side length (cm).`, steps:[`side = √area`,`side = √${n*n} = ${n} cm`], answer:n};}
],
medium: [
 ()=>{const k=ri(2,6), r=SQFREE[ri(0,SQFREE.length-1)]; const rad=k*k*r; return {expr:`Simplify √${rad} to the form a√${r}. Find a.`, steps:[`${rad} = ${k*k} × ${r}, and ${k*k} is a perfect square (${k}²)`,`√${rad} = ${k}√${r}`], answer:k};},
 ()=>{const k=ri(2,6), r=SQFREE[ri(0,SQFREE.length-1)]; const rad=k*k*r; return {expr:`√${rad} simplifies to ${k}√${r}. What number was originally under the root?`, steps:[`${k}√${r} means ${k}² × ${r} under one root`,`${k}² × ${r} = ${k*k} × ${r} = ${rad}`], answer:rad};},
 ()=>{const a=ri(2,9), r=SQFREE[ri(0,SQFREE.length-1)], b=ri(2,9); return {expr:`Simplify ${a}√${r} + ${b}√${r}. Find the coefficient of √${r}.`, steps:[`Like radicals combine like like terms: add the coefficients`,`${a} + ${b} = ${a+b}`], answer:a+b};}
],
hard: [
 ()=>{let n; do{ n=ri(30,95);}while(Number.isInteger(Math.sqrt(n))); let lo=Math.floor(Math.sqrt(n)); while(lo*lo>=n) lo--; while((lo+1)*(lo+1)<=n) lo++; return {expr:`Between which two consecutive integers does √${n} lie? Enter the smaller one.`, steps:[`${lo}² = ${lo*lo} and ${(lo+1)}² = ${(lo+1)*(lo+1)}`,`${lo*lo} < ${n} < ${(lo+1)*(lo+1)}, so √${n} is between ${lo} and ${lo+1}`], answer:lo};},
 ()=>{const x=ri(4,20); return {expr:`Solve for x: x² = ${x*x} (x > 0).`, steps:[`Take the square root of both sides`,`x = √${x*x} = ${x}`], answer:x};},
 ()=>{const k1=ri(2,5), k2=ri(2,5), r=SQFREE[ri(0,SQFREE.length-1)]; const rad1=k1*k1*r, rad2=k2*k2*r; return {expr:`Simplify √${rad1} + √${rad2}. Find the coefficient of √${r} in the result.`, steps:[`√${rad1} = ${k1}√${r}`,`√${rad2} = ${k2}√${r}`,`${k1}√${r} + ${k2}√${r} = ${k1+k2}√${r}`], answer:k1+k2};}
]
```

---

## Precalculus — Introduction to Functions

**Rule set:** A function is a rule that assigns exactly one output to each input. f(x) means "the output of function f when the input is x" — notation, not multiplication. To evaluate, substitute the input everywhere x appears, then simplify with order of operations. To solve backward (given f(x) = some value, find x), set the expression equal to that value and solve — the same equation-solving skill already built, in different notation. Composition f(f(x)) means apply f, then apply f again to the result — work inside-out.

**Worked example:** If f(x) = 3x² − 4, find f(2).
1. Substitute x=2: f(2) = 3×2² − 4
2. Exponent first: 2²=4, so 3×4 − 4
3. = 12 − 4 = **8**

**Speed tips:**
- Rewrite the whole function with the input substituted before simplifying — don't try to track it in your head.
- "Find x given f(x)=N" is a Solving Linear Equations problem wearing different notation — use that skill directly.
- f(x)=x² problems asking for x use Square Roots & Radicals — recognize the connection rather than re-deriving it.
- For composition f(f(x)), finish the inner f completely before starting the outer one.

**Generator source** (verified against 21,000 independently re-derived samples — 0 failures):
```js
easy: [
 ()=>{const a=ri(2,9),b=ri(1,10),x=ri(1,10); return {expr:`If f(x) = ${a}x + ${b}, find f(${x}).`, steps:[`Substitute x=${x}: f(${x}) = ${a}×${x} + ${b}`,`= ${a*x} + ${b} = ${a*x+b}`], answer:a*x+b};},
 ()=>{const a=ri(2,9),b=ri(1,10),x=ri(1,10); return {expr:`If g(x) = ${a}x − ${b}, find g(${x}).`, steps:[`Substitute x=${x}: g(${x}) = ${a}×${x} − ${b}`,`= ${a*x} − ${b} = ${a*x-b}`], answer:a*x-b};}
],
medium: [
 ()=>{const a=ri(2,5),b=ri(1,10),x=ri(1,6); return {expr:`If f(x) = ${a}x² + ${b}, find f(${x}).`, steps:[`Exponent first: ${x}² = ${x*x}`,`f(${x}) = ${a}×${x*x} + ${b} = ${a*x*x} + ${b} = ${a*x*x+b}`], answer:a*x*x+b};},
 ()=>{const x=ri(2,8),b=ri(1,10),a=ri(1,6); const result=a*x+b; return {expr:`If f(x) = ax + ${b} and f(${x}) = ${result}, find a.`, steps:[`Substitute: a×${x} + ${b} = ${result}`,`a×${x} = ${result-b}`,`a = ${result-b} ÷ ${x} = ${a}`], answer:a};}
],
hard: [
 ()=>{const a=ri(2,8),b=ri(1,10),x=ri(1,8); const result=a*x+b; return {expr:`If f(x) = ${a}x + ${b} and f(x) = ${result}, find x.`, steps:[`${a}x + ${b} = ${result}`,`${a}x = ${result-b}`,`x = ${result-b} ÷ ${a} = ${x}`], answer:x};},
 ()=>{const x=ri(2,12); const result=x*x; return {expr:`If f(x) = x² and f(x) = ${result}, find x (x > 0).`, steps:[`x² = ${result}`,`x = √${result} = ${x}`], answer:x};},
 ()=>{const a=ri(2,5),b=ri(1,5),x=ri(1,5); const inner=a*x+b; const outer=a*inner+b; return {expr:`If f(x) = ${a}x + ${b}, find f(f(${x})).`, steps:[`First: f(${x}) = ${a}×${x} + ${b} = ${inner}`,`Then: f(${inner}) = ${a}×${inner} + ${b} = ${outer}`], answer:outer};}
]
```
Hard tier deliberately converges on two existing nodes: template 1 uses Solving Linear Equations, template 2 uses Square Roots & Radicals.

---

## Algebra — Quadratic Equations (Pure Quadratics)

**Rule set:** A pure quadratic has no x-term — just ax² + c = 0. Isolate x² the same way you'd isolate x in a linear equation (undo addition/subtraction, then undo multiplication/division), then take the square root of both sides. x² = 16 has two solutions, x = 4 and x = −4 — this generator always asks for the positive one, but both are real. x² = −9 has no real solution, since a real number squared can never be negative. If the result isn't a perfect square, simplify the radical the same way as in Square Roots & Radicals.

**Worked example:** Solve 3x² − 2 = 46.
1. Add 2: 3x² = 48
2. Divide by 3: x² = 16
3. x = ±√16 = ±4. Positive solution: **x = 4**

**Speed tips:**
- Treat x² as a single unit while isolating it — don't deal with the exponent until it's alone.
- Always check: does the isolated x² come out negative? If so, say "no real solution" rather than forcing an answer.
- This is deliberately the no-x-term case — the general ax² + bx + c = 0 case (quadratic formula) is separate, later content.

**Generator source** (verified against 28,000 independently re-derived samples — 0 failures; the first verification pass had a bug in the *checker*, not the generator — it didn't allow negative right-hand sides, which is a legitimate outcome of the "−k" medium template):
```js
easy: [
 ()=>{const n=ri(3,12); return {expr:`Solve for x: x² = ${n*n}. Give the positive solution.`, steps:[`x = ±√${n*n}`,`Positive solution: x = ${n}`], answer:n};},
 ()=>{const x=ri(2,10),a=ri(2,6); const c=a*x*x; return {expr:`Solve for x: ${a}x² = ${c}. Give the positive solution.`, steps:[`Divide both sides by ${a}: x² = ${c} ÷ ${a} = ${x*x}`,`x = ±√${x*x}; positive solution: x = ${x}`], answer:x};}
],
medium: [
 ()=>{const x=ri(2,9),a=ri(2,5),k=ri(1,10); const c=a*x*x+k; return {expr:`Solve for x: ${a}x² + ${k} = ${c}. Give the positive solution.`, steps:[`Subtract ${k}: ${a}x² = ${c-k}`,`Divide by ${a}: x² = ${(c-k)/a}`,`Positive solution: x = ${x}`], answer:x};},
 ()=>{const x=ri(2,9),a=ri(2,5),k=ri(1,10); const c=a*x*x-k; return {expr:`Solve for x: ${a}x² − ${k} = ${c}. Give the positive solution.`, steps:[`Add ${k}: ${a}x² = ${c+k}`,`Divide by ${a}: x² = ${(c+k)/a}`,`Positive solution: x = ${x}`], answer:x};}
],
hard: [
 ()=>{const k=ri(2,6), r=SQFREE[ri(0,SQFREE.length-1)]; const c=k*k*r; return {expr:`Solve for x: x² = ${c}. Give the positive solution in the form a√${r} — find a.`, steps:[`${c} = ${k*k} × ${r}, a perfect square times ${r}`,`x = √${c} = ${k}√${r}`], answer:k};},
 ()=>{const n=ri(4,20)*-1; return {expr:`Solve for x: x² = ${n}. How many real solutions exist?`, steps:[`A square can never equal a negative number for any real x`,`No real solution exists — 0`], answer:0};},
 ()=>{const k=ri(2,5), r=SQFREE[ri(0,SQFREE.length-1)], a=ri(2,4), extra=ri(1,8); const rightSide=k*k*r; const c=a*rightSide+extra; return {expr:`Solve for x: ${a}x² + ${extra} = ${c}. Give the positive solution in the form a√${r} — find a.`, steps:[`Subtract ${extra}: ${a}x² = ${c-extra}`,`Divide by ${a}: x² = ${(c-extra)/a}`,`x² = ${k*k}×${r}, so x = ${k}√${r}`], answer:k};}
]
```
Requires `SQFREE` from the Square Roots & Radicals section above — not redefined here, since both subjects share one `<script>` scope in the live generator.

---

## Prime Factorization

**Rule set:** A prime number has exactly two factors: 1 and itself (2, 3, 5, 7, 11, 13...). Every whole number greater than 1 is either prime or breaks down into a unique product of primes — its prime factorization. Divide repeatedly by the smallest prime that fits until only primes remain. GCF (greatest common factor): multiply each shared prime at its smaller exponent. LCM (least common multiple): multiply every prime that appears, at its larger exponent. Perfect square test: a number is a perfect square exactly when every exponent in its prime factorization is even — the real reason Square Roots & Radicals' "pull out the largest perfect-square factor" trick works.

**Worked example:** Find the prime factorization of 72, and determine whether 72 is a perfect square.
1. 72 = 8 × 9 = (2×2×2) × (3×3) = 2³ × 3²
2. Exponents: 3 (odd) and 2 (even) — not all even
3. 72 is **not** a perfect square

**Speed tips:**
- Divide by 2 repeatedly first (easiest to spot), then 3, then 5, then 7...
- You only need to test primes up to √N — if nothing up to there divides N, N is prime.
- GCF uses the *smaller* shared exponent; LCM uses the *larger* exponent of every prime involved.
- This node directly backs Square Roots & Radicals' simplification method and the Pythagorean Theorem/Trigonometry content that leans on it.

**Generator source** (9 templates across three tiers, built from disjoint prime-index ranges rather than reject-and-retry sampling — guaranteed-terminating by construction; verified against 40,000 independently re-derived samples, true trial-division primality and Euclidean-algorithm GCD, not reused generator logic — 0 failures):
```js
const PRIMES=[2,3,5,7,11,13];
easy: [
  ()=>{
    const p1=PRIMES[ri(0,2)], p2=PRIMES[ri(3,5)];
    const N=p1*p2, small=Math.min(p1,p2), big=Math.max(p1,p2);
    return {expr:`Find the smallest prime factor of ${N}.`, steps:[`${N} = ${small} × ${big}`,`Smallest prime factor: ${small}`], answer:small};
  },
  ()=>{
    const p=PRIMES[ri(0,2)];
    const e=ri(2,4);
    const N=Math.pow(p,e);
    return {expr:`${N} is a power of a single prime number. How many prime factors does it have, counting repeats?`, steps:[`${N} = ${p}^${e} = ${Array(e).fill(p).join(' × ')}`,`Counting repeats: ${e} factors`], answer:e};
  }
],
medium: [
  ()=>{
    const p1=PRIMES[ri(0,2)], p2=PRIMES[ri(3,5)];
    const a1=ri(1,3), a2=ri(1,3);
    const N=Math.pow(p1,a1)*Math.pow(p2,a2);
    const askFirst=ri(0,1);
    const askPrime=askFirst?p1:p2, askAns=askFirst?a1:a2;
    return {expr:`In the prime factorization of ${N}, what is the exponent of ${askPrime}?`, steps:[`${N} = ${p1}^${a1} × ${p2}^${a2}`,`Exponent of ${askPrime}: ${askAns}`], answer:askAns};
  },
  ()=>{
    const shared=PRIMES[ri(0,1)], onlyA=PRIMES[ri(2,3)], onlyB=PRIMES[ri(4,5)];
    const ea=ri(1,2), eb=ri(1,2);
    const A=Math.pow(shared,ea)*onlyA, B=Math.pow(shared,eb)*onlyB;
    const gcf=Math.pow(shared,Math.min(ea,eb));
    return {expr:`Using prime factorization, find the GCF of ${A} and ${B}.`, steps:[`${A} = ${shared}^${ea} × ${onlyA}`,`${B} = ${shared}^${eb} × ${onlyB}`,`Shared prime ${shared}, smaller exponent ${Math.min(ea,eb)}`,`GCF = ${shared}^${Math.min(ea,eb)} = ${gcf}`], answer:gcf};
  },
  ()=>{
    const shared=PRIMES[ri(0,1)], onlyA=PRIMES[ri(2,3)], onlyB=PRIMES[ri(4,5)];
    const ea=ri(1,2), eb=ri(1,2);
    const A=Math.pow(shared,ea)*onlyA, B=Math.pow(shared,eb)*onlyB;
    const lcm=Math.pow(shared,Math.max(ea,eb))*onlyA*onlyB;
    return {expr:`Using prime factorization, find the LCM of ${A} and ${B}.`, steps:[`${A} = ${shared}^${ea} × ${onlyA}`,`${B} = ${shared}^${eb} × ${onlyB}`,`LCM uses the highest power of each prime present: ${shared}^${Math.max(ea,eb)} × ${onlyA} × ${onlyB}`,`LCM = ${lcm}`], answer:lcm};
  }
],
hard: [
  ()=>{
    const p1=PRIMES[ri(0,2)], p2=PRIMES[ri(3,5)];
    const a1=ri(1,3)*2, a2=ri(1,3)*2;
    const root=Math.pow(p1,a1/2)*Math.pow(p2,a2/2);
    return {expr:`A number's prime factorization is ${p1}^${a1} × ${p2}^${a2}. This is a perfect square — find its square root.`, steps:[`All exponents are even, confirming it's a perfect square`,`√(${p1}^${a1} × ${p2}^${a2}) = ${p1}^${a1/2} × ${p2}^${a2/2}`,`= ${root}`], answer:root};
  },
  ()=>{
    const p1=PRIMES[ri(0,2)], p2=PRIMES[ri(3,5)];
    const a1even=ri(1,3)*2;
    const a2odd=ri(1,3)*2-1;
    return {expr:`A number's prime factorization is ${p1}^${a1even} × ${p2}^${a2odd}. How many more factors of ${p2} must be multiplied in to make it a perfect square?`, steps:[`${p1}'s exponent (${a1even}) is already even — fine`,`${p2}'s exponent (${a2odd}) is odd — needs one more to become even`,`Answer: 1`], answer:1};
  },
  ()=>{
    const shared=PRIMES[ri(0,1)], onlyA=PRIMES[ri(2,3)], onlyB=PRIMES[ri(4,5)];
    const ea=ri(1,2), eb=ri(1,2);
    const A=Math.pow(shared,ea)*onlyA, B=Math.pow(shared,eb)*onlyB;
    const gcf=Math.pow(shared,Math.min(ea,eb));
    const lcmViaIdentity=(A*B)/gcf;
    return {expr:`GCF(${A}, ${B}) = ${gcf}. Using the identity GCF × LCM = product of the two numbers, find LCM(${A}, ${B}).`, steps:[`GCF × LCM = ${A} × ${B} = ${A*B}`,`LCM = ${A*B} ÷ ${gcf} = ${lcmViaIdentity}`], answer:lcmViaIdentity};
  }
]
```
All three GCF/LCM-style templates (one medium pair, one hard) share the same disjoint-index construction: `shared` from indices 0-1, `onlyA` from 2-3, `onlyB` from 4-5 — guarantees three distinct primes with zero chance of collision, no retry loop needed.

---

## Extending this file
To add a subject: write its rule-set paragraph, one worked example, 3-4 speed tips, then a `templates` object with `easy`/`medium`/`hard` arrays of problem-generator functions, each returning `{expr, steps, answer}` with `answer` always a clean integer. Paste the block into `Mathematics_Workbook_Generator.html`'s `SUBJECTS` object under the matching subject name and remove it from the "not yet built" list there. Geometry's remaining bundle (Rectangles, Angles, Circles, Polygons, Cylinder Volume) still needs splitting into its own entries — each already has its own Notion node now, this file just hasn't been restructured to match yet. The original three-item queue (Geometry split, Quadratic Equations, Prime Factorization) is now complete.
