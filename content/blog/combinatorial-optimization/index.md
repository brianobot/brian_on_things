+++
title = "Combinatorial Optimization"
date = 2026-12-05
description = "Combinatorial optimization explained: P vs NP in plain language, plus minimum spanning trees, Dijkstra's shortest path, interval scheduling, knapsack and set cover."
draft = false

[extra]
seo_title = "Combinatorial Optimization"
toc = true
og_image = "cover.webp"
math = true
+++

## Motivation
I have in the past come across different variants of problems that required some path finding or optimization algorithm, and I did study this in my undergraduate years, but I have since not directly applied or mastered the process and science behind it. While attempting the problems in [Advent of Code Day 4](https://adventofcode.com/2026/day/4), I came across a [Reddit post](https://www.reddit.com/r/adventofcode/comments/1yctj2l/2026_day_4_part_1_rust_can_you_give_me_an_input/) that spoke about using a greedy algorithm to find a solution, and my attention was captured. I have seen this term quite recently and I didn't bother to investigate, but clearly it was crucial to a lot of domains that involved optimization of options from a large set of pieces.

> This post is nowhere near exhaustive; it's still a work in progress, and the only reason it's open is to get public opinion and questions from people that can contribute to making the resource more useful to learners of all backgrounds. If you try using the other sources online like [Wikipedia](https://en.wikipedia.org/wiki/Combinatorial_optimizationw), you might be discouraged by the level of prerequisite knowledge needed to start understanding the topic.

## What is it?
Combinatorial Optimization is the study of choosing the best option from a huge but finite collection of discrete possibilities.
The word combinatorial points at the structure; the options are built by combining pieces. The word optimization points at the goal; each option has a score and you want the best one. A common example of such a problem is deciding in what order to visit a set of cities in order to keep the price of transportation to the minimum.

A combinatorial optimization problem has three components. First, a finite [ground set](https://mathworld.wolfram.com/GroundSet.html) `E` of basic elements. Second, a family `F` of subsets of `E` that counts as feasible solutions. Third, a cost function `c` that assigns a number to every feasible solution. The task is to find the feasible solution with the smallest cost (minimization) or the largest cost (maximization).

Take a concrete case. Five villages must be connected by road so that you can travel between any two of them, and each possible road has a construction cost. The ground set `E` is the list of all possible roads. A feasible solution `F` is any set of roads that connects all five villages. The cost of a solution is the sum of its road costs. The problem is to find the cheapest feasible set.

A single problem like the one above is called the problem; a particular input, such as these five villages with these exact costs, is called an **instance**. An algorithm must work for every instance, not just one.

## Why bother, when brute force is an option?
The obvious method is to list every feasible solution, score each and then keep the best. This works for tiny instances and fails almost immediately for real ones. If you have n items and must choose a subset, there are 2^n subsets. For n=50, that is over a quadrillion. If you must order n cities into a tour, there are (n-1)!/2 distinct tours; for 25 cities that is about 3 X 10^23, which a computer doing a billion tours per second would need millions of years to enumerate. Now I dare you to try solving this by listing all feasible solutions and then scoring each.

The problem with these problems is not about writing code, it's about finding a structure that can let you confidently skip almost all options and still be sure you have the best one. Greedy algorithms, dynamic programming, flows and linear programming are different kinds of structure.

## Three Flavours of the same problem
- A decision problem asks a yes/no question: is there a feasible solution with at most k cost?
- A search problem asks you to produce a feasible solution.
- An optimization problem asks for the best one.

These are closely related, and if you can solve the decision problem quickly, you can solve the optimization version by repeatedly asking the decision with different values of k (a binary search on k). This is why theorists mostly study the decision versions: the yes/no form is cleaner to analyze, and difficulty carries over to the optimization form.

## Easy vs Hard: Complexity in Plain Language
An algorithm runs in polynomial time if its running time grows like n^2 or n^3 as the input size n grows. It runs in exponential time if the running time grows like 2^n. The difference is dramatic; doubling n only multiplies it for a polynomial algorithm by a fixed factor, but it squares it for the exponential one.

The class P contains the decision problems solvable in polynomial time (yes! the same P going around the media lately in relation to the P = NP math problem). The class NP contains the decision problems where, if someone hands you a proposed solution, you can check it quickly. It says nothing about being able to find the solution easily, only the verification is easy. Every problem in P is also in NP.

### P 
P stands for Polynomial time. These are problems that can be solved efficiently, e.g. sorting a list
  - O(n²)
  - O(n³)
  - O(n⁴)
  - O(n⁵)
  
### NP
NP stands for Nondeterministic Polynomial time. A problem is in NP if when someone gives you a proposed solution, you can verify whether that solution is correct in polynomial time. NP doesn't mean a problem is difficult to solve, it just means it can be verified easily.

> P is about solving and NP is about verifying

### NP-Hard
A problem is NP-hard if solving it quickly would let you solve every problem in NP quickly. This doesn't mean a problem can not be solved efficiently, it means we don't generally know a polynomial-time algorithm for NP-hard problems. This is a statement about the worst case over all instances. It's important to note that some NP-Hard problems are not in NP.

### NP-Complete
Problems that are both NP and NP-Hard. These are the hardest problems within NP.

<hr/><br/>

Before we continue, I think it's only necessary to define some more grammar that would make the coming sections more easy to digest.

### More Definitions

- **Reduction**: is a way to convert one problem into another to compare how hard they are.
- **Lower bound**: is the minimum amount of work or resources an algorithm needs to solve a problem.
- **Pseudo-polynomial**: are algorithms that work like polynomial time problems based on the value of the input and not the size of the input.
- **Approximation ratio**: is the worst-case guarantee of how close a fast (P) algorithm's answer gets to the true optimal solution (OPT).


## Recognizing a problem shape
Before designing an algorithm for a problem, it is important to recognise the shape of the problem in order to know how to solve it.
Many problems like connecting electricity substations, assigning workers to jobs, delivering packages, scheduling meetings or placing security cameras might look like completely different problems. But mathematically, many of them are variations of a handful of classic problems.

Most algorithmic optimization problems have three ingredients
1. Input: The information you're given
2. Constraints: The rules your solutions must obey
3. Objective: What you're trying to maximize or minimise

Consider the problem 

You have five cities and want to connect them using roads. Every possible road has a construction cost. You want every city to be reachable from every other city while spending as little money as possible.

The ingredients for this problem:

| Ingredient | Our example |
| :--- | :--- |
| Input | Five cities and possible roads |
| Constraint | Every city must be connected |
| Objective | Minimize construction cost |

This is an optimization problem.

There might be thousands of possible combinations of roads, but we don't want just any combination. We want the cheapest valid combination. This creates a distinction between a feasible solution and an optimal solution, as a feasible solution satisfies all the constraints, but an optimal solution is the best feasible solution according to the objective.

## Some classic problems
### Minimum Spanning Tree
**The Problem**: Imagine you're responsible for connecting five electricity substations. You have several possible connections, but each connection costs money. Your objective is to connect every substation while spending as little as possible. This is exactly the minimum spanning tree problem.

![Two graphs of five substations A to E. Left: all eight possible connections with costs 2 to 8. Right: the minimum spanning tree, highlighting links B–C (2), A–C (3), D–E (3) and B–D (5) for a total cost of 13](minimum-spanning-tree.webp)

When connecting the vertices in the minimum spanning tree problem, cycles must be removed, and a simple math try to ensure this is the case is to ensure that the edges present in the connected graph at the end must be one less than the number of vertices

$$V - 1 \text{ edges}$$

For our 5 substation example that is 4 edges.

**How to Solve it**: There are two famous algorithms to solve this problem
1. Kruskal's algorithm: 
   - Sort all edges by increasing weights.
   - Start with no edges selected.
   - Pick the cheapest available edge.
   - If adding it creates a cycle, reject it.
   - Otherwise, accept it.
   - Continue until you have V - 1 edges.

2. Prim's algorithm:
   - Start from any vertex
   - Look at all the edges connecting your current tree to an unvisited vertex
   - Pick the cheapest one
   - Add the vertex
   - Repeat until every vertex is included

Both of these algorithms are greedy algorithms. The important idea here is that they both make the cheapest locally valid optimal and in this particular problem, mathematical properties guarantee that these choices produce a globally optimal solution.

**When to Use MST**: Use this whenever a problem asks for the following 
- Connect all locations.
- Minimize the total connection cost.
- Ensure everything is connected.
- Avoid unnecessary connection.
    
### Shortest Path
**The Problem**: This is easy to confuse with the MST problem in that they both use graphs with weighted edges. But for the shortest path problem the objective is to find the shortest route from a start to a destination from a set of routes. The aim is not to connect the vertices like in the MST problem, but to find the shortest route between two vertices and this means a lot of vertices might not be involved in the solution route.

| Route | Distance |
|-------|----------|
| A → B | 4 km |
| A → C | 2 km |
| C → B | 1 km |
| B → D | 5 km |
| C → D | 8 km |

You want to travel from A to D.

There are two possible routes worth considering:

**Route 1:** A → B → D

$$4 + 5 = 9 \text{ km}$$

**Route 2:** A → C → B → D

$$2 + 1 + 5 = 8 \text{ km}$$

![Two copies of a graph with stops A, B, C and D. Left: route 1, A to B to D, highlighted for a total of 9 km. Right: route 2, A to C to B to D, highlighted for a total of 8 km](shortest-path.webp)


**How to solve it**: Dijkstra's algorithm solves the shortest path problem when all the edge weights are non-negative.

The idea behind it is surprisingly simple once it clicks. You keep a running "best known distance" for every vertex. The start vertex gets 0, and every other vertex gets infinity, because at the beginning we know nothing about how far away they are. Then you repeat these steps:
- Pick the unvisited vertex with the smallest known distance.
- For each of its neighbours, check if going through the current vertex is shorter than the best distance you already have. If it is, update it and remember which vertex you came from.
- Mark the current vertex as visited. Its distance is now final.
- Repeat until the destination is visited.

Running it on our example, A starts at 0, and B and C get 4 and 2 from the direct roads. C is the closest unvisited vertex, so we visit it next, and this is where it gets interesting! Going A → C → B costs 2 + 1 = 3 km, which beats the 4 km direct road, so B gets updated. From B, D becomes 3 + 5 = 8 km, which beats the 10 km we found through C. Finally, following the "came from" trail backwards from D gives us D ← B ← C ← A, which is exactly route 2.

![Animation of Dijkstra's algorithm on the A, B, C, D graph: starting from A at 0 km, it visits A, C, B and D in order of distance, updates B from 4 km to 3 km and D from 10 km to 8 km, then traces the shortest path A → C → B → D of 8 km](dijkstra.gif)

Just like Kruskal's and Prim's algorithms, Dijkstra's algorithm is greedy: it always commits to the closest vertex it hasn't visited yet. The reason this works is that once a vertex is visited, no later path can make it shorter, because every remaining path can only add distance. This is also why the edge weights must be non-negative; a negative edge breaks that promise.

**When to use shortest path**: Use this whenever the problem asks the following question
- Find the cheapest route between two locations.
- Find the minimum travel distance.
- Find the minimum network latency.
- Find the least expensive sequence of transitions.


### Interval Scheduling 
**The Problem**: This problem is easier to understand with a practical example. Imagine you're managing a conference room and people request the room for different periods. The goal of the problem is to accept as many meeting requests as possible without overlaps.

**How to solve it**: The algorithm below is used to solve this problem. You might naively think that starting with the shortest meeting would help you fit more meetings into the interval, but this does not always work; the algorithm that works is starting with the meeting that finishes earliest, cause this would allow you to have more time to allocate for subsequent meetings.

![Two timelines of the same eight meeting requests between 9:00 and 17:00. Picking the shortest meetings first books B, D and F, only 3 meetings, because each short meeting overlaps two longer ones. Picking the meeting that finishes earliest books A, C, E and G back to back, 4 meetings](interval-scheduling.webp)

The Algorithm
- Sort meetings according to their finishing time
- Accept the first meeting
- Look at the remaining meetings
- Accept a meeting if its starting time does not overlap with the previously accepted meeting
- Repeat

> There is a variant of a problem called interval partitioning. Even though it sounds similar to interval scheduling, this one is more concerned with minimizing the number of rooms needed to accommodate a set of meeting requests. In this case of interval partitioning the minimum number of rooms is determined by the largest number of meetings happening simultaneously, and it's called the depth of the schedule.

In the case of interval partitioning problems, the algorithm that works is sorting by their start times as opposed to sorting by their finishing time for interval scheduling.

**When to use interval scheduling/partitioning**: Whenever you encounter any of these questions:
- Booking Systems.
- Meeting room allocations.
- CPU task scheduling with time intervals.
- Selecting non-overlapping events.
- Maximising the number of compatible activities.

### Knapsack
This is a classic NP-Hard problem, where you need to pick values from a set of values with weight and values in order to maximize the value and ensure the total weight does not exceed a set limit. Choosing the most valuable items first is not necessarily optimal.

![A 10 kg bag and three items: a laptop (6 kg, $30), a camera (5 kg, $20) and rice (5 kg, $20). Taking the most valuable item first packs only the laptop, leaving 4 kg empty, for $30. The best whole-item choice is the camera and the rice, filling the bag exactly for $40. If items can be split, taking the laptop and 4 kg of rice gives $46](knapsack.webp)

#### Fractional Knapsack
In this version of the problem, you can take fractions of the item to maximize the selection. Imagine if you had a bag of rice, you don't have to take the entire bag, you can take half of it.

The greedy strategy is to calculate:

Value density = Value / Weight


#### 0/1 Knapsack
**The Problem**: In this version of the problem, a rule is made where a particular item can not be taken in fraction, it is either taken as a whole or not taken at all. It is called 0/1 Knapsack because every item has possible decisions:

x ∈ {0, 1}

- 0 means don't take the item
- 1 means take the item

**How to solve it**: To solve the 0/1 knapsack problem, we use Dynamic Programming. The central idea is to break the problem into smaller subproblems. Instead of asking, "What is the best combination of all of these?", we ask "What is the best value I can obtain using the first i items with a capacity of w?"

Using the same laptop, camera and rice from earlier, we build a table where each row adds one more item and each column is a bag size from 0 to 10 kg. For every cell, we make one small decision: skip the item and keep the value from the row above, or take it and add its value to the best we could already do with the weight that's left. Whichever is bigger wins. The magic here is that we never have to think about all the combinations at once; every cell only looks at answers we have already worked out. The bottom-right cell ends up at $40, and walking back up the table tells us exactly which items got us there: the camera and the rice, not the laptop the greedy approach went for.

![Animation of the dynamic programming table for a 10 kg bag with a laptop (6 kg, $30), a camera (5 kg, $20) and rice (5 kg, $20). Rows add one item at a time and columns are bag capacities from 0 to 10 kg. Each cell takes the larger of skipping the item (the value above) or taking it (its value plus the best value for the weight left over). The bottom-right cell reaches $40, and walking back up the table shows the rice and the camera were taken, while the laptop was not](knapsack-dp.gif)

**When to use knapsack**:
- A limited budget or capacity problem.
- Items with different costs and values.
- A requirement to choose a subset.
- An objective to maximise value without exceeding a constraint.


### Set Cover
**The Problem**: In this problem, you are given a set of objects that have some area coverage and the objective is to cover a specific area with as few objects as possible. A concrete example is trying to give network coverage to a span of area with a specific number of network towers to cover a particular neighbourhood.

![Two maps of the same 16 houses and 6 possible tower sites, each tower reaching a circle around it. Left: all 6 candidate towers and their overlapping coverage. Right: towers 1, 3 and 5 together reach every house, the fewest possible, since no 2 towers can](set-cover.webp)


## Greedy Algorithms
These are algorithms that build a solution one decision at a time. They do so by taking the best looking option at each step of the process, according to a fixed rule and they don't undo those choices as they proceed. Imagine you're traveling and have to choose which road to take at every junction. At each junction you choose the road that looks shortest at the moment. These sort of algorithms are attractive because the logic for making those decisions at each stage is usually fast and easy to implement. It is however dangerous because the intuition that a locally best choice leads to a globally best result is not always true. Most times the more important skill to apply is not writing the greedy algorithm but deciding whether a greedy algorithm is correct and proving it.

> It's important to emphasize that once a decision is made, it is not revisited to be remade or changed.

### Parts of a Greedy Algorithm
1. Definition of what a partial solution looks like what one step adds it to.
2. A greedy criterion, a rule that ranks the available choices 
3. The loop that repeatedly picks the best-ranked choice that keeps the partial solution feasible.
4. A proof that the final result is optimal or a bound on how far from the optimal it can be.

The fourth step is important to separate a good algorithm from a hunch, because an algorithm that looks and works correctly for certain inputs might not work the same for some unforeseen inputs and hence a proof of its validity is part of the algorithm identity. A proof is a logical argument that explains why it works for every valid input.

### How to Prove a greedy algorithm
It is not enough to show that a greedy algorithm works on some examples; proofs are needed to show that no other solution can generate more optimal solutions than that of the greedy algorithm rule you selected.

1. #### Stays Ahead
This is an inductive proof technique that works by proving that at each step the choice made by the greedy algorithm is at least as good as any other valid solution's partial progress according to a specific metric. The name implies the process, which is that the greedy algorithm's choice at each step stays ahead of the optimal solution's value at that same step.

To represent this, we can represent the choices made by the greedy algorithm as follows

$$g_1, g_2, g_3, \cdots, g_k$$

where each $g_k$ represent the kth choice made by the greedy algorithm. Let these represent the optimal solution values

$$o_1, o_2, o_3, \cdots, o_m$$

For example 
- g1 means greedy's first choice
- g2 means greedy's second choice
- o1 means optimal solution's first value
- o2 means optimal solution's second choice

This is mathematical induction. Therefore

$$greedy(i) <= optimal(i)$$


2. #### Exchange Argument
This is another method that works by replacing the choices in the optimal solution set with that of the greedy solution that differ from it and proving that those replacement does not make the solution worse.

Steps
- Start with an optimal solution.
- Find the first decision where it differs from greedy.
- Replace that decision with greedy's choice.
- Prove the replacement doesn't make the solution worse.
- Repeat until the optimal solution agrees with greedy.

If you can do this until the optimal solution agrees with the greedy algorithm's choices, we can prove that the greedy algorithm must also be optimal. 


### How to diagnose any new problem
When you suspect greedy might work, run through this routine. Look for a natural ordering by end time, ratio, deadline, weight, degree. Try each candidate rule on three or four tiny instances by hand and compare against exhaustive search. Ask whether, after one greedy choice, the leftover is a smaller instance of the same problem. Try to use the exchange argument or stays-ahead argument for the rule that survived. 


### Why greedy works: Matroids and Submodularity
it is not satisfying to simply find a greedy rule that makes an optimization problems and not understand the reason behind it, and why does it work for some problems and not others. The single idea behind this is called matroid. 

<span id="independence-system"></span>
A Matroid is an abstract (mathematical) structure and when your problem fits it, greedy is guaranteed optimal for every possible set of weights.

Many optimization problems have this shape: there is a ground set of elements, each with a weight, and some subsets are allowed, called independent while others are not. If a set is allowed then every subset of that set is allowed too (hereditary). A family with this property is called an `independent system`. A collection of sets that satisfies the hereditary property. It is also important to note, that not all independent systems make greedy algorithms work. if a greedy algorithm commits to a local decision that makes it misses an optimal solution down the line, this issue can be understood with matroids.

Greedy for such system is

- sort elements from the heaviest to the lightest
- add each element if the set stays independent

A matroid is an [independence system](#independence-system) that satisfies an additional property called the exchange property. The exchange property states that if they are 2 independent systems, A and B and say B is larger than A, there is at least one element in B that can be added to A without making A invalid.

Mathematically 

$$ |A| < |B| $$

implies that the exist some element 

$$ x \in B \setminus A \$$

such that 

$$ A \cup \left\\{x\right\\} $$

is independent.

The set A is never completely stuck while set B has a larger independent set.

This means if a smaller independent set is unable to accept elements from a larger independent set, the independence system is not a matroid. This also means that in a matroid, every maximal independent set has the same number of elements. Therefore if you can get stuck with a smaller independent set while a larger one exists, that algorithm is not a matroid.

> Satisfying that exchange rule does not always make an independent system a matroid, but it's a stronger promise and all matroids satisfy these rules.


