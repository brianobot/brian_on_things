+++
title = "Advent of Code Day Six - 2026"
date = 2026-12-15
description = "Explainer for day six's puzzles, walking through my approach step by step, with my Python solution linked on GitHub"
draft = false

[extra]
seo_title = "Advent of Code Day Six - 2026"
toc = true
og_image = "cover.webp"
math = true
+++

## Introduction
This post is part of my [Advent of Code 2026 series](@/blog/advent-of-code-2026/index.md). Before committing to this article, I hope you, the reader, have solved or attempted the [puzzle](https://adventofcode.com/2026/day/6) and are using this article as additional learning material to see how I went about solving mine. Whatever the case, happy reading 🎉.

If you're following this series closely, you've probably noticed that I took some days off from the daily posts after [day 5](@/blog/advent-of-code-2026-day-five/index.md). That was somewhat intentional, or a necessary evil if you will. I spent a couple of days and nights researching and studying combinatorial optimization, which I have written about [here](@/blog/combinatorial-optimization/index.md).

> The post on combinatorial optimization is nowhere near exhaustive; it's still a work in progress, and the only reason it's public is to get opinions and questions from people who can contribute to making the resource more useful to learners of all backgrounds. If you try other sources online like [Wikipedia](https://en.wikipedia.org/wiki/Combinatorial_optimization), you might be discouraged by the level of prerequisite knowledge needed to start understanding the topic.


## The puzzle: In plain words

### Part 1: Find the bulb in the middle
You're given a map that represents the connections of light bulbs with wires that form a grid with the light bulbs being at the intersections of the grid and the wires connecting them.

At the moment the connections of bulbs and wires are tangled up, and the aim of part 1 is to untangle them to form the clean grid structure shown below and then find the ID of the bulb at the center of the grid.

![Nine glowing light bulbs labelled 1 to 9, scattered at random and joined by 12 copper wires as the example instruction manual describes, with several wires crossing each other](light-bulb-tangle.webp)

![The same nine bulbs untangled into a 3 by 3 grid. Top row: 2, 9, 4. Middle row: 5, 6, 1. Bottom row: 7, 8, 3. Each wire links a bulb only to its neighbour above, below, left or right, and bulb 6 is in the middle](light-bulb-grid.webp)

In order to move from the tangled version of the connections to the grid version, the puzzle provides you with an instruction manual on how to connect the bulbs to each other to get the grid version. Each bulb has a unique ID identifying it and the instructions show the connection between each bulb and its neighbours.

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

### Part 2: Find the correct square grid orientation
The goal for part 2 of the puzzle is to find the correct orientation of the square grid formed by the connection of the light bulbs. Connecting the light bulbs can lead to a valid square grid, but depending on how each person starts out, their notion of up, down, right and left would be different. Take, for example, the two graphs below: they are both valid square grids representing the same light bulb connections, but they are oriented differently.

![Two 3 by 3 grids of the same nine bulbs and twelve wires from the example manual, side by side. Left, orientation A. Top row: 2, 9, 4. Middle row: 5, 6, 1. Bottom row: 7, 8, 3. Right, orientation B, the same grid turned 90 degrees clockwise. Top row: 7, 5, 2. Middle row: 8, 6, 9. Bottom row: 3, 1, 4. Every wire still joins neighbouring bulbs in both, and bulb 6 stays in the middle](light-bulb-grid-orientations.webp)

This is similar to the idea that a `6` to one person is a `9` to another viewing it from another position. To help us find the correct grid orientation, the puzzle provides us with 3 known locations for 3 bulbs and we are tasked with finding the position for the bulb with ID 2026.


## Solution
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
I know I just said it very directly and it feels like I am some genius (I can be, sometimes), but after I read the puzzle prose and requirements, my first intuition was, well, I didn't have a first intuition. I did some Wikipedia reading to understand the best way to represent grids; I knew about [adjacency lists](https://en.wikipedia.org/wiki/Adjacency_list) and [adjacency matrices](https://en.wikipedia.org/wiki/Adjacency_matrix) way back, so most of the reading was a refresher.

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

### Step 3: Exploring the math nature of square graphs
A square graph is a square, and that means it has 4 sides of equal length that are at 90° angles to each other. In order to solve the problem, some interesting properties of a [square grid graph](https://en.wikipedia.org/wiki/Lattice_graph#Square_grid_graph) are used:

![Three copies of a 3 by 3 grid graph side by side. Left: the 4 corner nodes are highlighted, each with 2 wires, so degree 2. Middle: the 4 side nodes are highlighted, each with 3 wires, so degree 3. Right: the centre node is highlighted with 4 wires, so degree 4. Together that is 24 wire ends, or 12 wires](grid-node-degrees.webp)

Every bulb/node in our graph has some connection to some other bulbs. The bulbs at the outermost corners of the square graph can only have 2 connections. The number of connections a bulb has is formally referred to as the degree of that node. 

The bulbs on the edges that are not on the corners have 3 connections, as shown in the image above, and finally any bulb not lying along any border has 4 connections. In order to find the middle bulb, you have to peel away the border bulbs and repeat that until you have only one bulb remaining and that bulb, my friend, would be the middle bulb for the connections that were provided by the instruction manual.

![Animation of a 5 by 5 grid of bulbs, each labelled with its degree. In round 1 the 16 border bulbs, which have fewer than 4 wires, are highlighted and fade away, leaving a 3 by 3 grid whose degrees drop to 2, 3 and 4. In round 2 its 8 border bulbs fade away too, leaving only the middle bulb](peeling-grid-borders.gif)

In order to decide which nodes to peel off at each stage of the iteration, you simply peel away all nodes with a degree of 2 or 3, which would represent the nodes that are along the borders of the square grid, and after removing them, it's important to recalculate all the degrees for the remaining nodes.

> This process only works if the grid has an odd number of bulbs per side; otherwise it does not have a single node at its center. In the case of the puzzle input, this was in fact not a problem.


### Step 4 (Part 2): Flipping and mirroring the grid until we find a match
The simple manual way to solve this is to keep rotating and flipping the square grid until the positions of the IDs provided match the position of those bulb IDs in our own grid, and then find the position of `2026` in that particular orientation.

![Animation of the 3 by 3 bulb grid from part 1 cycling through all 8 orientations. It turns 90 degrees clockwise four times until it is back where it started, flips left to right into its mirror image, then turns 90 degrees clockwise four more times and flips back. The same 12 wires join the same neighbours in every orientation, and bulb 6 stays in the middle](rotating-flipping-grid.webp)

The reason part 1 worked irrespective of each individual orientation is that the middle bulb remains the middle bulb no matter how the grid connections are placed. In order to get a reference on coordinates, I implemented a function that takes an orientation of the grid and returns a coordinate for every node in that grid. My grid, or my own orientation for the grid, has the bulb with ID `7` at the bottom-left corner of the square and the bulb with ID `3` at the bottom-right corner of the square.

I implemented a [Breadth-First Search](https://en.wikipedia.org/wiki/Breadth-first_search) function that takes any node as a starting node and returns a dictionary where the keys are every node in the grid and the values are the distances of those nodes from the starting node. This function is important for the process of getting the coordinates for the nodes. If I pick 2 adjacent corner nodes like I did above, let's call the first node `A` and the second node `B`, and get the positions for all nodes from those 2 reference nodes, I'll call the distances from `A` to every other node `dist_A`, and those from `B` `dist_B`.

> There are in fact multiple ways to get from node A to any other node, but we are concerned with the shortest route and from the implementation of BFS and the nature of the puzzle input which implies that each wire between neighbours is a distance of `1`, so the first time BFS reaches a node, it has taken the shortest path to it.

Counting from `A` as `(0,0)` in the `x, y` coordinate system, it is seen that `B` is at `(2, 0)`. It is intuitive to think of the `x, y` coordinate as the distance walked along the grid, with `x` being the distance walked to the right, and the `y` being the distance walked up the grid. So starting from `A` you take exactly `0` walks to the right and `0` walks up to reach `A`, that's because you're already on `A`, but it takes `2` walks to the right to get from `A` to `B`.

The `dist_A` from above is therefore the total distance of a node from `A`, that is the sum of the distances walked right and then up from `A` to that node. Put more cleanly, `dist_A = x + y`. Note this for later. `dist_B`, on the other hand, has to count its right walks backwards, since `B` lies on the right extreme of the grid. Walking right backwards is walking left, the opposite of `x`, so a left move counts as `-x`. But `B` also sits at the maximum possible `x` value for the grid, which is `n - 1`, where `n` is the number of nodes on each side. So the number of left walks from `B` is
`(n - 1) - x`, therefore put cleanly, `dist_B = (n - 1) - x + y`, where `y` is the number of up walks that might be made to move up the grid from `B` to any other node.

Bringing these formulas together allows us to derive the `x, y` coordinates for a node by simply knowing its distance from node `A` and node `B`. Follow the image below and the derivation closely. 

![A 3 by 3 grid of bulbs on x and y axes, with bulb 7 marked A at corner (0, 0) and bulb 3 marked B at corner (2, 0). Every bulb has a chip with its coordinates and its BFS distance from A and from B. Bulb 4 at (2, 2) is circled: a blue dashed path from A goes up through 5 and 2 and then right through 9, 4 wires so d_A is 4, and a green dashed path from B goes up through 1, 2 wires so d_B is 2](grid-coordinates-from-corners.webp)

$$A = (0, 0) \qquad B = (n - 1, 0)$$

$$d_A = x + y \qquad d_B = (n - 1 - x) + y$$

$$d_A - d_B = 2x - (n - 1) \qquad d_A + d_B = 2y + (n - 1)$$

$$2x = d_A - d_B + (n - 1)$$

$$2y = d_A + d_B - (n - 1)$$

$$x = \frac{4 - 2 + 2}{2} = 2 \qquad y = \frac{4 + 2 - 2}{2} = 2$$

After finding a way to get the `x, y` coordinates for all nodes in the grid by selecting 2 reference corner nodes, `A` and `B`, we have to find a way to flip the current grid and for each flip look for which flip or mirror action causes the 3 known bulb IDs to align with the ones provided by the puzzle. When we find that orientation, we can then proceed to find the coordinate for the bulb `2026` in that particular orientation.

There are exactly `8` unique ways we can flip, rotate and mirror the square grid graph. Doing so by hand is pretty straightforward, but since we're writing a program, we need to do it in code.

{{ <symmetries rows="2 9 4/5 6 1/7 8 3" probe="1" caption="Click a transform: the grid moves to its new place, and the dashed rings show where each light started." /> }}

Notice that fundamentally, the flip actions do one or a mix of a few things: either changing the signs of the coordinates or swapping the coordinates with each other. The visual shows us the `8` different transformations that can be carried out on the square grid to change its orientation, but most operations move the coordinates of the square grid into the negative domain, so in addition to applying these operations on them, we need to slide the square grid into the right `+ve` domains for both `x` and `y` coordinates.

In Python, I represented each transformation as a lambda that takes in a tuple of ints and returns a tuple of ints, and I made `8` of them to represent the `8` different transformations that can be made to the orientation of the square grid graph.

```python
orientations = [
    lambda x, y: (x, y), # does nothing 
    lambda x, y: (-y, x), # rotate 90° anticlockwise
    lambda x, y: (-x, -y), # rotate 180°
    lambda x, y: (y, -x), # rotate 90° clockwise
    lambda x, y: (-x, y), # mirrors the first one to the left
    lambda x, y: (x, -y), # mirrors the first one to the bottom
    lambda x, y: (y, x), # mirrors the first one diagonally forward
    lambda x, y: (-y, -x), # mirrors the first one diagonally backward
]
```

Then I looped over each transformation, and at each one, I would choose a reference node from the list of ones with known position from the puzzle, and check their current position in the transformed grid, and then measure the change between the current transformed one and their correct positions. That change, let's call it `dx` and `dy`, is needed to slide the transformed grid back into its correct `+ve` domain.

I then added the change in position to the transformed positions and checked if all three known bulb positions match the one the transformation gave me after the slide, if yes, I have found the correct square grid orientation and I can proceed to get the position of the goal bulb, `2026`, in that particular transformed grid, and then slide it back into the correct domain by adding the same changes `dx` and `dy` to the goal's position to get its current position in the correct domain.

If this does in any way confuse you, take a look at the Python code implementation on my [repo](https://github.com/brianobot/advent-of-code-solutions/tree/master/_2026) to see how this was solved programmatically.


## Conclusion
Day six was a slow burn, I spent a full week, studying graph geometry, well it wasn't the whole week to this alone, but it did span over a week. I revisited concepts like graph theory, adjacency matrices, adjacency lists and plenty of geometry basics. If you want to see the actual code, you can find [my solution on GitHub](https://github.com/brianobot/advent-of-code-solutions/tree/master/_2026).

Merry Christmas 🎉✨
