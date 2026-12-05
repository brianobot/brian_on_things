+++
title = "Combinationatorial Optimization"
date = 2026-12-05
description = "This is one of those deep dives that would definitely reward you for commiting to it. Do so at your our risk"
draft = true

[extra]
seo_title = "Combinationatorial Optimization"
toc = true
og_image = "cover.webp"
+++

## Motivation
I have in the past come across different variant of problems that required some path finding or optimization algorithm, and I did study this in my undergraduate years, but I have since not directly applied or mastered the process and science behind it. While attempting the problems in [Advent of Code Day 4](https://adventofcode.com/2026/day/4), I came across a [Reddit post](https://www.reddit.com/r/adventofcode/comments/1yctj2l/2026_day_4_part_1_rust_can_you_give_me_an_input/) that spoke about using greedy algorithm to find a solution, and my attention was captured. I have seen this term quite recently and I didn't bother to investigate, but clearly it was crucial to a lot of domain that involved optimization of options from a large set of pieces.

## What is it?
Combinatorial Optimization is the study of choosing the best option from a huge but finite collection of discrete possibilities.
The word combinatorial points at the structure, the options are built by combining pieces. The word optimization points at the goal, each option has a score and you want the best one. A common example of such problem is deciding in what order to visit a set of cities in order to keep the price of transportation to the minimum.

A combinatorial optimization problem has three components. First, a finite [ground set](https://mathworld.wolfram.com/GroundSet.html) `E` of basic elements. Second, a family `F` of subsets of `E` that counts as feasible solutions. Third, a cost function `c` that assigns a number to every feasible solution. The task is to find the feasible solution with the smallest cost (minimization) or the largest cost (maximization).

Take a concrete case. Five villages must be connected by road so that you can travel between any two of them, and each possible road has a construction cost. The ground set `E` is the list of all possible roads. A feasible solution `F` is any set of roads that connects all five villages. The cost of a solution is the sum of its road costs. The problem is to find the cheapest feasible set.

A single proble like the one above is called the problem, a particular input, such as these five villages with these exact costs, is called an **instance**. An algorithm must work for every instance, not just one.

## Why bother, when brute force is an option?
The obvious method is to list every feasible solution, score each and then keep the best. This works for tiny instances and fails almost immediately for real ones. if you have n items and must choose a subset, there are 2^n subsets. For n=50, that is over a quadrillion. If you must order n cities into a tour, there are (n-1)!/2 distinct tours; for 25 cities that is about 3 X 10^23, which a computer doing billion tours per second would need million of years to enumerate. Now I dare you to try solving this by listing all feasible solutions and then scoring each.

The problem with these problem is not about writing code, its about finding a structure that can let you confidently skip almost all options and still be sure you have the best one. Greedy algorithms, dynamic programming, flows and linear programming are different kinds of structure.

## Three Flavours of the same problem
- A decision problem asks a yes/no question: is there an feasible solution with most k cost?
- A search problem asks you a produce a feasible solution 
- An optimization problem asks for the best one.

These are closely related, and if you can solve the decision problem quickly, you can solve the optimization version by repeatedly asking the decision with different values of k (a binary search on k). This is why theorists mostly study the decision versions: the yes/no form is cleaner to analyze, and difficulty caries over to the optimization form.

