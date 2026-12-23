# Day 001 — Hash Maps & Two Sum
**23 Dec 2026 · Python + DSA**

## The idea in one line
A dict trades a little memory for a lot of speed: checking `x in dict` is O(1) average, while searching a list is O(n).

## Problem: Two Sum
Given `nums` and `target`, return indices of two numbers that add up to `target`.

```python
nums = [2, 7, 11, 15]
target = 9
# answer: [0, 1] because 2 + 7 = 9
```

## Brute force — O(n²)
Check every pair. For 10,000 numbers that's ~50 million pairs. Too slow.

## Smart way — O(n)
Walk once. For each number, ask: *"Have I already seen the partner I need?"*
Partner = `target - num`. Store every number with its index in a dict as you go.

```python
def two_sum(nums, target):
    seen = {}                      # value -> index
    for i, num in enumerate(nums):
        partner = target - num
        if partner in seen:        # O(1) lookup
            return [seen[partner], i]
        seen[num] = i
    return []
```

Trace: `2` → need 7, not seen, store {2:0}. `7` → need 2, seen at 0 → return [0, 1]. ✅

## Remember
- **Time O(n), space O(n).** Interviewers love this trade-off explanation.
- Pattern name: **hash map / complement lookup**. It reappears in: first non-repeating character, group anagrams, subarray sum, two-sum variants.
- Python dicts preserve insertion order and are implemented as hash tables.

## Your turn (reply in chat)
1. What does `two_sum([3, 2, 4], 6)` return? Trace it by hand.
2. Bonus: solve "contains duplicate" in one line using a set.
