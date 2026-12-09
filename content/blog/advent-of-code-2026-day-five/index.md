+++
title = "Advent of Code Day Five - 2026"
date = 2026-12-09
description = "Explainer for day five's puzzles, walking through my approach step by step in pseudocode, with my Python solution linked on GitHub"
draft = false

[extra]
seo_title = "Advent of Code Day Five - 2026"
toc = true
og_image = "cover.webp"
+++

## Introduction
This post is part of my [Advent of Code 2026 series](@/blog/advent-of-code-2026/index.md). Before committing to this article, I hope you, the reader, have solved or attempted the [puzzle](https://adventofcode.com/2026/day/5) and are using this article as additional learning material to see how I went about solving mine. Whatever the case, happy reading 🎉

If you're following this series closely, you've probably noticed that I took some days off from the daily posts after [day 3](@/blog/advent-of-code-2026-day-three/index.md). That was somewhat intentional, or a necessary evil if you must. I spent a couple of days and nights researching and studying combinatorial optimization, which I have written about [here](@/blog/combinatorial-optimization/index.md).

> The post on combinatorial optimization is nowhere near exhaustive; it's still a work in progress, and the only reason it's public is to get opinions and questions from people who can contribute to making the resource more useful to learners of all backgrounds. If you try other sources online like [Wikipedia](https://en.wikipedia.org/wiki/Combinatorial_optimization), you might be discouraged by the level of prerequisite knowledge needed to start understanding the topic.


## The puzzle: In plain words

### Part 1
You're given a set of buttons `[A]`, `[*A]`, `[/A]`, `[A->B]`, `[oct]` and `[bksp]`. Each button represents an operation that can be performed on a display value in sequence. The `A`s and `B`s are placeholders for the numeric values on the real buttons, which are the inputs and instructions for the puzzle. The starting value for each sequence of button instructions is zero and the operations are explained as follows:

- **[A]**: When pressed/selected, `A` is appended to the display value. If the display value is `0`, A simply replaces it. Pressing `[A]` again appends A to the previous A, making the display value `AA`. 

- **[*A]**: When pressed, multiplies the displayed value by A. If the screen currently shows `0`, pushing `[*11]` would multiply 0 by 11, leaving the display at `0`; if the current display value is `123`, pushing `[*11]` would change the display value to `1353`.

- **[/A]**: When pressed, divides the displayed value by A, rounding down. If the screen currently shows `118`, pushing `[/7]` would change the display value to `16`; pushing `[/7]` again would change it to `2`.

- **[A->B]**: When pressed, replaces all instances of `A` in the displayed value with `B`. If the screen currently shows `101`, pushing `[1->8]` would change the value to `808`. If the screen currently shows `0`, pushing `[0->8]` would change the value to `8`.

- **[oct]**: When pressed, replaces the displayed value with the digits of its [octal](https://en.wikipedia.org/wiki/Octal) representation. If the screen currently shows `123`, pushing `[oct]` would change the value to `173`; pushing `[oct]` a second time would change the value to `255`.

- **[bksp]**: When pressed, removes the rightmost digit of the displayed value; if the value has only one digit, it becomes `0`. If the display shows `26`, pushing `[bksp]` would change it to `2`, pressing `[bksp]` again would change the display value to `0`, subsequent presses would keep it at `0`.

The user is given a sequence of buttons as the puzzle's input and they are required to find all the numbers that can be obtained by pressing up to 3 keys from the sequence of keys. They are allowed to press a button multiple times, but each sequence can have at most 3 presses.

After getting those numbers (the display value) from each sequence of at most 3 presses, the user is asked to add all the unique numbers to get a single value which is the solution to the first part of the puzzle.

Suppose, for example, the user is given these buttons:

```text
[9] [*9] [/2] [1->9] [oct] [bksp]
```

Starting from `0` you can obtain the following numbers with at most three button presses. Below, each number obtained is followed by the sequence of button presses that lead to it.

```text
0: (no buttons pushed)
1: [9][oct][bksp]
4: [9][/2]
8: [9][*9][bksp]
9: [9]
11: [9][oct]
81: [9][*9]
89: [9][*9][1->9]
99: [9][9]
119: [9][oct][9]
819: [9][*9][9]
891: [9][9][*9]
999: [9][9][9]
```

The sum of all of these numbers (counting each distinct number only once) is `4268`.

### Part 2
Same logic as the first part, but this time around there is no limit on the number of keys that can be pressed, so the sequences can include all the available keys. Also, when a particular key is pressed, if the result of the key's operation causes the display to exceed `4` digits, the key's operation is silently ignored and the display value remains unchanged after the press.

## The solution: In pseudocode-ish Python
I structure my solution scripts so that they read from a file that contains the input and then perform the analysis on that input.

### Step 1: Read input from a file
Here is the input for the puzzle:
```text
[9] [bksp] [oct] [1->9] [4] [/3] [*7] [*9] [0->7]
```

### Step 2 (Part 1): Generate the permutation set

#### Attempt 1
The first thing I did after writing the code to load the data into Python was to search Google for the difference between [combination](https://en.wikipedia.org/wiki/Combination) and [permutation](https://en.wikipedia.org/wiki/Permutation). I knew getting the sets of possible button presses was a problem for one of the two, but I wasn't sure which was which. 

I finally decided it was a permutation problem and wrote logic to generate the possible permutations with at most 3 button presses:

```python
from itertools import permutations

def generate_permutations(btns: list[str], max_presses = 3):
    out = []
    for i in range(1, max_presses + 1):
        out.extend(permutations(btns, i))
    return out
```

#### Attempt 2
After a few test runs my answer kept coming up short, and I found out that regular permutations don't repeat elements. From the nature of the question, each button could potentially be pressed any number of times within the allowed limit of button presses. To support repeating elements, I had to use the [Cartesian product](https://en.wikipedia.org/wiki/Cartesian_product), which works like a regular permutation but allows elements to repeat. 

```python
from itertools import product

def generate_permutations(btns: list[str], max_presses = 3):
    out = []
    for i in range(1, max_presses + 1):
        out.extend(product(btns, repeat=i))
    return out
```

### Step 3: Define logic that processes each button sequence and returns a single value
I then defined a function that processed each option from the list of possible button permutations from the previous step,
and for each button I applied the logic defined by the puzzle to perform the mathematical operations on the display value, starting each button permutation on a display value of `0`.

Pseudocode for the logic that applies the button operations to the display value:
```text
for each permutation option
  set display = 0
  
  for each button in the list of buttons:
  
    strip out left and right square brackets leaving just the inner value of `A` or `*A` etc
    match each possible inner value to a branch that runs the logic for it
    
    i.e. A goes to a branch that handles A being just a number without a -> 
        *A goes to a branch that handles A being a number preceded by a single `*`

    update the display value according to the rules for each branch

return and store the final value of the display value after each permutation
put the stored values into a set to remove duplicates

sum the elements in the set to get the final result
```

### Step 4: Adjust the permutation logic to include all the buttons
The first step had a ceiling on the number of buttons a user was allowed to click at most. In the second part of the puzzle, that ceiling was removed and the user was allowed to press all the available buttons, in any order and any number of times. So the logic for generating the possible button press sequences changed too:

```python
def generate_permutations(btns: list[str], use_len: bool = False):
    max_presses = len(btns) if use_len else 3 
    out: list[tuple[str, ...]] = []
    for i in range(1, max_presses + 1):
        out.extend(product(btns, repeat=i))
    return out

```

> Notice how I kept the logic for the first part, so the same function could be reused for both part 1 button press options and part 2 options.

> ⚠️ **Warning:**
> Because of how permutations grow, the set of possible button presses for this part became very, very large. At the moment, my implementation takes minutes upon minutes to iterate through the possible values before getting to a final answer. I will keep studying and improving the implementation to find a more optimal solution for this part.

### Step 5 (Part 2): Put a safeguard in step 3 to prevent a button press from having an effect if it breaks the rule for part 2
For the safeguard, I wrote a function that takes both the current display value and an expression that evaluates to the next value, using the branch logic for the button's operation. 

I applied the updated display value if the expression did not cross the 4 digit cap as required by the puzzle. If it did, I returned the current display value as provided to the function, so the caller of the function only cares about the return value, and the button presses that would otherwise cause the display value to exceed 4 digits are silently ignored.

```python
def safe_guard(current_value: int, expression: int) -> int:
    return expression if len(str(expression)) <= 4 else current_value
```

## Conclusion
Day five was rewarding: I revisited concepts like combinations, permutations and the Cartesian product. I feel burden with the task of finding a more optimal solution to part 2, but for now, i'd live with myself. If you want to see the actual code, you can find [my solution on GitHub](https://github.com/brianobot/advent-of-code-solutions/tree/master/_2026).

Merry Christmas again 🎉✨
