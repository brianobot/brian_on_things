+++
title = "Advent of Code Day Six - 2026"
date = 2026-12-15
description = "Explainer for day six's puzzles, walking through my approach step by step, with my Python solution linked on GitHub"
draft = false

[extra]
seo_title = "Advent of Code Day Six - 2026"
toc = true
og_image = "cover.webp"
+++

## Introduction
This post is part of my [Advent of Code 2026 series](@/blog/advent-of-code-2026/index.md). Before committing to this article, I hope you, the reader, have solved or attempted the [puzzle](https://adventofcode.com/2026/day/6) and are using this article as additional learning material to see how I went about solving mine. Whatever the case, happy reading 🎉.

If you're following this series closely, you've probably noticed that I took some days off from the daily posts after [day 5](@/blog/advent-of-code-2026-day-five/index.md). That was somewhat intentional, or a necessary evil if you must. I spent a couple of days and nights researching and studying combinatorial optimization, which I have written about [here](@/blog/combinatorial-optimization/index.md).

> The post on combinatorial optimization is nowhere near exhaustive; it's still a work in progress, and the only reason it's public is to get opinions and questions from people who can contribute to making the resource more useful to learners of all backgrounds. If you try other sources online like [Wikipedia](https://en.wikipedia.org/wiki/Combinatorial_optimization), you might be discouraged by the level of prerequisite knowledge needed to start understanding the topic.


## The puzzle: In plain words

### Part 1: Find the bulb in the middle
You're given a map that represents the connections of light bulbs with wires that form a grid with the light bulbs being at the intersections of the grid and the wires connecting them.

At the moment the connections of bulbs and wires are tangled up, and the aim of part 1 is to untangle it to form the clean grid structure shown below and then find the ID of the bulb at the center of the grid.

![Nine glowing light bulbs labelled 1 to 9, scattered at random and joined by 12 copper wires as the example instruction manual describes, with several wires crossing each other](light-bulb-tangle.webp)

![The same nine bulbs untangled into a 3 by 3 grid. Top row: 7, 8, 3. Middle row: 5, 6, 1. Bottom row: 2, 9, 4. Each wire links a bulb only to its neighbour above, below, left or right, and bulb 6 is in the middle](light-bulb-grid.webp)

In order to move from the tangled version of the connections to the grid version, the puzzle provides you with an instruction manual on how to connect the bulbs to each other to get the grid version. Each bulb has a unique ID identifying it and the instruction shows the connection between each bulb and its neighbours.

For example, suppose you're given the following instruction manual:
```text
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
```
Each line contains the ID of a bulb, a dash, and then a comma-separated list of other bulbs that the first bulb is connected to. So the line `7-8` means bulb `7` is connected to bulb `8`, while the line `5-7,6,2` means bulb `5` is connected to bulb `7`, bulb `6` and bulb `2`, but this says nothing about whether the bulbs `7`, `6` or `2` are connected to each other. The puzzle also highlighted that the connections are not directional; `1-2` means the same thing as `2-1`.

### Part 2: Coming soon
> Still solving this

## Solution: 
> Most concepts below are explained from the POV of the Python programming language.

### Step 1: Read input from a file
I'll reuse the same example provided in the puzzle explanation as the input for the puzzle program:
```text
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
```

### Step 2 (Part 1): Parse the input into a structure that represents a grid
I know I just said it very directly and it feels like I am some genius, I can be sometimes, but after I read the puzzle prose and requirements, my first intuition was, well, I didn't have a first intuition. I did some Wikipedia reading to understand the best way to represent grids; I knew about [adjacency lists](https://en.wikipedia.org/wiki/Adjacency_list) and [adjacency matrices](https://en.wikipedia.org/wiki/Adjacency_matrix) way back, so most of the reading was a refresher.

I won't go over the details of those topics, so I highly recommend that you, the reader, read those for yourself too. Nevertheless, the important detail to take away from them is that those structures offer an intuitive way to represent a graph. In the case of the adjacency list (which is the better fit for our puzzle input), it stores nodes as keys in a hash table/dictionary and each key's value is a list of adjacent [nodes](https://en.wikipedia.org/wiki/Graph_(discrete_mathematics)).

There are a few benefits of using the adjacency list over the matrix, the key one being that it doesn't take up as much space to store the nodes in a graph.

> In the puzzle, the nodes are the bulbs and the edges are the wires that connect the bulbs.

In order to parse the puzzle input into an adjacency list, I took the following steps:
- Looped over each line in the puzzle's input 
  - line 0 -> `7-8`
  - line 1 -> `6-9,8`
- For each line, I partitioned the resulting string by the `-` character and stored the first part and the rest in two variables. Read [here](@/blog/partition-vs-split/index.md) to understand the difference between partitioning and splitting in Python.
  - line 0 -> `7` for the first variable, `8` for the rest variable
  - line 1 -> `6` for the first variable, `9,8` for the rest variable
- I then split the rest variable by the comma character, which in the simplest case was a single ID without a comma
  - line 0's second variable -> `8`.split(',') -> `['8']`
  - line 1's second variable -> `9,8`.split(',') -> `['9', '8']`
- Looped over each first variable and then over the second variable 
  - I added a node to a hash table and added each second variable as an element of a list to the node's value
  - I also added the reverse relationship, adding the second variable as a node to the hash table and adding the node as an element to the list of that second node too. 

> It is important to emphasize the step of adding both relationships to the hash table above, `1-2` and `2-1`. It is a common mistake to only add one, especially since the puzzle noted that the wires are not directional.

### Step 3: Exploring the math nature of square graphs.
A Square graph is a square, and that means it has 4 sides of equal length that are at 90° angles to each other. In order to solve the problem, some interesting properties of a [square grid graph](https://en.wikipedia.org/wiki/Lattice_graph#Square_grid_graph) are used:

![Three copies of a 3 by 3 grid graph side by side. Left: the 4 corner nodes are highlighted, each with 2 wires, so degree 2. Middle: the 4 side nodes are highlighted, each with 3 wires, so degree 3. Right: the centre node is highlighted with 4 wires, so degree 4. Together that is 24 wire ends, or 12 wires](grid-node-degrees.webp)

Every bulb/node in our graph has some connection to some other bulbs. The bulbs at the outermost corners of the square graph can only have 2 connections. The number of connections a bulb has is formally referred to as the degree of that node. 

The bulbs on the edges that are not on the corners have 3 connections, as shown in the image above, and finally any bulb not lying along any borders has 4 connections. In order to find the middle bulb, you have to peel away the border bulbs and repeat that until you have only one bulb remaining and that bulb, my friend, would be the middle bulb for the connections that were provided by the instruction manual.

![Animation of a 5 by 5 grid of bulbs, each labelled with its degree. In round 1 the 16 border bulbs, which have fewer than 4 wires, are highlighted and fade away, leaving a 3 by 3 grid whose degrees drop to 2, 3 and 4. In round 2 its 8 border bulbs fade away too, leaving only the middle bulb](peeling-grid-borders.gif)

In order to decide which nodes to peel off at each stage of the iteration, you simply peel away all nodes with a degree of 2 or 3, which would represent the nodes that are along the borders of the square grid, and after removing them, it's important to recalculate all the degrees for the remaining nodes.

> This process does not work if the grid does not have an odd number of bulbs per side, which would mean it does not have a single node at its center, but for the case of the puzzle input, this was in fact not a problem.


### Step 4 (Part 2): Coming soon. 
> Still solving this


## Conclusion
Day six was rewarding: I revisited concepts like graph theory, adjacency matrices and adjacency lists. I am still working on the solution for part 2. If you want to see the actual code, you can find [my solution on GitHub](https://github.com/brianobot/advent-of-code-solutions/tree/master/_2026).

Merry Christmas again 🎉✨
