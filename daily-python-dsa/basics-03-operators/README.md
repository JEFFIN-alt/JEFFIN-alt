# Basics 03 — Operators (maths symbols)
**25 Dec 2026 · Python from zero**

## The idea in one line
Operators are the symbols that do maths: `+ - * /` you know, plus three Python specials — `//`, `%`, and `**`.

## The normal four
```python
print(10 + 3)   # 13   add
print(10 - 3)   # 7    subtract
print(10 * 3)   # 30   multiply — star *, not x
print(10 / 3)   # 3.3333333333333335  divide
```
⚠️ Trap 1: `/` **always** gives a decimal (`float`), even when it divides cleanly.
```python
print(10 / 2)   # 5.0  — not 5!
```

## The three specials
```python
print(10 // 3)  # 3    floor division: whole part only, throws away remainder
print(10 % 3)   # 1    modulo: the remainder only
print(2 ** 3)   # 8    power: 2 x 2 x 2
```
- `//` = "how many full times does it fit?" 10 ÷ 3 fits 3 full times.
- `%` = "what is left over?" 10 = 3×3 + **1** left over.
- `**` = power. ⚠️ Trap 2: `^` is **not** power in Python (it means something else). Always `**`.

Real use: `minutes % 60` = leftover minutes after full hours. `number % 2 == 0` checks even — we'll use that soon with `if`.

## Order of maths (BODMAS, same as school)
```python
print(2 + 3 * 4)    # 14 — * happens before +
print((2 + 3) * 4)  # 20 — brackets go first
```
When unsure, add brackets `()`. Clear code beats clever code.

## Shortcut: `+=`
```python
score = 10
score += 5     # same as: score = score + 5
print(score)   # 15
```
`-=`, `*=`, `/=` work the same way.

## Remember
- `*` multiply, `/` divide → always decimal, `//` whole part, `%` remainder, `**` power.
- `^` is not power.
- Brackets `()` control the order.

## Your turn (reply in chat)
1. Predict first, then run: `17 // 5`, `17 % 5`, `3 ** 2`, `17 / 5`
2. Write code: take `total_minutes = 135`, print full hours using `//` and leftover minutes using `%` in one f-string.
3. Still pending from yesterday, one line: what type does `input()` return, and how do you convert it to a number?

Reply with your predictions + code + output, da. No copy-paste — type it yourself.
