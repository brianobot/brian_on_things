+++
title = "Advent of Code Day Seven - 2026"
date = 2026-12-21
description = "Explainer for day seven's puzzles, walking through my approach step by step in pseudocode, with my Python solution linked on GitHub"
draft = true

[extra]
seo_title = "Advent of Code Day Seven - 2026"
toc = true
og_image = "cover.webp"
+++

## Introduction
This post is part of my [Advent of Code 2026 series](@/blog/advent-of-code-2026/index.md). Before committing to this article, I hope you, the reader, have solved or attempted the [puzzle](https://adventofcode.com/2026/day/7) and are using this article as additional learning material to see how I went about solving mine. Whatever the case, happy reading 🎉.


## The puzzle: In plain words

### Part 1: Finding the Shovel location
The goal for the puzzle is to find a `Shovel` buried at a particular `2D location`. There are hints to the location of the shovel, but like many things in life, these hints are not straight forward. Some hints are to other locations which are then linked to the actual shovel's location via relative distance measurement. The locations hints are described as follows:

- `X is at 123,456` means that location `X` is at the coordinates `123,456`.
- `Y is -2,8 from X` means that location `Y`'s coordinates can be found by starting at location `X` and then going `-2,8` from there. so if `X` is at `123,456`, then `Y` would be at `121,464`.
- `Z is between X and Y` means that location `Z` is exactly halfway between locations `X` and `Y`. (So, if `X` were at `123,456` and `Y` were at `121,464`, then `Z` would be at `122,460`.)

Using these example instruction
```text
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
```

You can find the SHOVEL by following the instructions as necessary:

- `SHOVEL` is between `F` and `C`. `F` is at `9960,13817`, but `C` is unknown.
- `C` is `-91,+60` from `D`, but the location of `D` is unknown.
- `D` is between `E` (at `10379,13888`) and `B` (unknown).
- `B` is `+17,-161` from `A` (which is at `10606,13707`). So, `B` must be at `10623,13546`.
- Now that `B` and `E` are known, `D` must be exactly halfway between them at `10501,13717`.
- That means `C` must be at `10410,13777` (`-91,+60` from `D`).
- Since `SHOVEL` is exactly halfway between `F` (`9960,13817`) and `C`, `SHOVEL` must be at `10185,13797`.

So, in this example, the `SHOVEL` is at `10185,13797`. There is a warning about the actual puzzle inputs containing **many unrelated** location instructions.


### Part 2: Coming Soon
> I am coming around to this.

## The solution
I structure my solution scripts so that they read from a file that contains the input and then perform the analysis on that input.

### Step 1: Read input from a file
Here is the input for the puzzle:
```text
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
```

### Step 2: Build an interpreter 
After going through the puzzle quiz, my first intuition was building some sort of hashmap/dictionary based iteration that extracted the locations keys and their values and stored that pair in the hashmap/dictionary. This intuition did not last for long because I soon noticed that the structure for the location instructions was not fixed, some instructions included relative phrasing like `between` some had direct relationship phrases like `is at`. Luckily for me, I had worked on a compiler project earlier in the year, and this sounded very much like a problem of interpreting some grammar to extract and execute meaning.

An [interpreter](https://en.wikipedia.org/wiki/Interpreter_(computing)) is a software that executes source code directly without first compiling it to a native form. In this puzzle, the source code is the instructions for each `2D location` and it's easy to read and execute the meaning behind each instruction as a human or LLM, but doing so programmatically is the sort of problem an interpreter solves.

An Interpreter is made up of different stages notably but definitely not exhaustively, there is a `lexxing` stage, where the raw source code is converted to a stream of fundamental `tokens`, this can be thought of as the letters of the language, the `parsing` stage, where the tokens are arranged into a structure that shows relationship for executing meaning and then the executioning stage, which takes the tree structure from the parsing stage and executes and extractes meaning from the raw source code.

So the aim is to be able to represent the instructions provided for each `2D location` as an abstract concept that makes it programmtically easier to get the relationship between them, like we easily can do as humans when reading the instructions. Not that any one asked, but your brain does some interpreting and we are simply making a program to do this too.

#### Lexxing 
In this stage of the interpretation process, ever independent whole unit is extracted from the instructions and stored. A whole unit represent a part of the source code/instruction that can makes sense and is correct as a unit. An example is the word `is`, `is` can be used by itself and the meaning is clear, it's a verb that represents the action `to be`. Another whole unit is the sequence of character(s) `A` as provided by the puzzle input instruction to represent a `2D location`.

Going through the puzzle description and the example instruction, the whole units present in the instructions are;
- `X` this represent any sequence of character seperated by space that represents a `2D location`, example include `A`, `B`, `RVPDPJ`
- `is` represents the verb 'to be', and is used to point at a relationship between a `2D location` and another or a `coordinate`, the only example for this is the sequence of character `is` seperated by a space on both side. 
- `at` represents the specific location being referenced in an instruction. The only example of this is the sequence of character `at` separated by a space on both side.
- `and` is used to connect two words or phrases (other whole units in our case). Again like the `is` and `at` the only example of this is the sequence of character `and` seprated by space on both sides.
- `from` is a [preposition](https://www.google.com/search?q=preposition&sca_esv=da123cab6799f361&biw=1600&bih=872&sxsrf=AKL5yDjSIgwbv9F96yaj6L0UGvzglNNNDg%3A1797959512232&ei=WK8qa9_GDcSyhbIP3-WG0Ag&uact=5&oq=preposition&gs_lp=Egxnd3Mtd2l6LXNlcnAiC3ByZXBvc2l0aW9uMg0QABiABBiKBRhDGLEDMg0QABiABBiKBRhDGLEDMgoQABiABBiKBRhDMgoQABiABBiKBRhDMgoQABiABBiKBRhDMgUQABiABDIFEAAYgAQyBRAAGIAEMgUQABiABDIFEAAYgARIlgZQzQNYzQNwA3gBkAEAmAHqAaAB6gGqAQMyLTG4AQPIAQD4AQL4AQGYAgSgAv8BwgIKEAAYRxjWBBiwA8ICDRAAGIAEGIoFGEMYsAPCAg4QABjkAhjWBBiwA9gBAcICFxAuGNwGGLgGGNoGGNgCGMgDGLAD2AEBmAMAiAYBkAYTugYGCAEQARgJkgcFMy4wLjGgB40FsgcDMi0xuAfxAcIHAzItNMgHD4AIAQ&sclient=gws-wiz-serp) used to show a starting point or a reference point. it appears as the sequence of character `from` in the instructions.
- `between` is also a preposition used to seperate two things, it appears as the sequence of characters `between` in the instructions.
- `Number` represent any sequence of character that are entirely made up of numeric values, this include values like `-23`, `234`, `3145`. Notice that numbers from my interpretation does not include the commas used to seperate numbers used as a coordinate pair.
- `,` or `comma` is used to present as a punctuation mark to seperate a pair of numbers that represents a coordinate as provided in the puzzle inputs.

At this point, I have accounted for every possible valid token that makes up the instructions, all possible instructions are therefore different combinations of these tokens in a way that makes sense. What does it mean to make sense. That is the concern of the next step of the interpretation process.

#### Parsing 



## Conclusion
If you want to see the actual code, you can find [my solution on GitHub](https://github.com/brianobot/advent-of-code-solutions/tree/master/_2026).

Merry Christmas again 🎉✨
