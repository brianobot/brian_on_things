+++
title = "Advent of Code Day Seven - 2026"
date = 2026-12-21
description = "Explainer for day seven's puzzles, I built a simple Interpreter for the puzzle, walking through my approach step by step in Python, with my Python and Rust solution linked on GitHub"
draft = false

[extra]
seo_title = "Advent of Code Day Seven - 2026"
og_image = "cover.webp"
toc = true
math = true
+++

## Introduction
This post is part of my [Advent of Code 2026 series](@/blog/advent-of-code-2026/index.md). Before committing to this article, I hope you, the reader, have solved or attempted the [puzzle](https://adventofcode.com/2026/day/7) and are using this article as additional learning material to see how I went about solving mine. Whatever the case, happy reading 🎉.


## The puzzle: In plain words

### Part 1: Finding the Shovel location
The goal for the puzzle is to find a `Shovel` buried at a particular `2D location`. There are hints to the location of the shovel, but like many things in life, these hints are not straightforward. Some hints are to other locations which are then linked to the actual shovel's location via relative distance measurement. The locations hints are described as follows:

- `X is at 123,456` means that location `X` is at the coordinates `123,456`.
- `Y is -2,8 from X` means that location `Y`'s coordinates can be found by starting at location `X` and then going `-2,8` from there. So if `X` is at `123,456`, then `Y` would be at `121,464`.
- `Z is between X and Y` means that location `Z` is exactly halfway between locations `X` and `Y`. (So, if `X` were at `123,456` and `Y` were at `121,464`, then `Z` would be at `122,460`.)

Using these instructions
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

Python code snippet for reading the puzzle input
```python
instructions = [
    line.strip() 
    for line in open("<path_to_the_puzzle_input_data>").readlines()
]
```

### Step 2: Build an interpreter 
After going through the puzzle quiz, my first intuition was building some sort of hashmap/dictionary based iteration that extracted the locations keys and their values and stored that pair in the hashmap/dictionary. This intuition did not last for long because I soon noticed that the structure for the location instructions was not fixed, some instructions included relative phrasing like `between` some had direct relationship phrases like `is at`. Luckily for me, I had worked on a compiler project earlier in the year, and this sounded very much like a problem of interpreting some grammar to extract and execute meaning.

An [interpreter](https://en.wikipedia.org/wiki/Interpreter_(computing)) is software that executes source code directly without first compiling it to a native form. In this puzzle, the source code is the instructions for each `2D location` and it's easy to read and execute the meaning behind each instruction as a human or LLM, but doing so programmatically is the sort of problem an interpreter solves.

An Interpreter is made up of different stages notably but definitely not exhaustively, there is a `lexing` stage, where the raw source code is converted to a stream of fundamental `tokens`, this can be thought of as the letters of the language, the `parsing` stage, where the tokens are arranged into a structure that shows relationship for executing meaning and then the execution stage, which takes the tree structure from the parsing stage and executes and extracts meaning from the raw source code.

![Flow chart of an interpreter's stages from left to right. Source code, the raw text of the instructions, passes characters to the Lexer, which splits the text into tokens. The tokens go to the Parser, which arranges them into a syntax tree. The syntax tree goes to the Interpreter, which walks the tree and executes its meaning](interpreter-pipeline.webp)

So the aim is to be able to represent the instructions provided for each `2D location` as an abstract concept that makes it programmatically easier to get the relationship between them, like we easily can do as humans when reading the instructions. Not that anyone asked, but your brain does some interpreting and we are simply making a program to do this too.

#### Lexing (Tokenization)
In this stage of the interpretation process, every whole unit is extracted from the instructions and stored. A whole unit represents a part of the source code/instruction that can make sense and is correct as a unit. An example is the word `is`, `is` can be used by itself and the meaning is clear, it's a verb that represents the action `to be`. Another whole unit is the sequence of character(s) `A` as provided by the puzzle input instruction to represent a `2D location`.

Going through the puzzle description and the example instructions, the whole units present in the instructions are:
- `IDENTIFIER` this represents any sequence of uppercase characters separated by space that represents a `2D location`, examples include `A`, `B`, `RVPDPJ`
- `is` represents the verb 'to be', and is used to point at a relationship between a `2D location` and another or a `coordinate`, the only example for this is the sequence of character `is` separated by a space on both sides. 
- `at` represents the specific location being referenced in an instruction. The only example of this is the sequence of character `at` separated by a space on both sides.
- `and` is used to connect two words or phrases (other whole units in our case). Again like the `is` and `at` the only example of this is the sequence of character `and` separated by space on both sides.
- `from` is a [preposition](https://en.wikipedia.org/wiki/English_prepositions) used to show a starting point or a reference point. It appears as the sequence of character `from` in the instructions.
- `between` is also a preposition used to separate two things, it appears as the sequence of characters `between` in the instructions.
- `Number` represents any sequence of characters that are made up of numeric digits (including any sign prefix), this includes values like `+213`, `-23`, `234`, `3145`. Notice that numbers from my interpretation do not include the commas used to separate numbers used as a coordinate pair.
- `,` or `comma` is used to present as a punctuation mark to separate a pair of numbers that represents a coordinate as provided in the puzzle inputs.

At this point, I have accounted for every possible valid token that makes up the instructions, all possible instructions are therefore different combinations of these tokens in a way that makes sense. What does it mean to make sense? That is the concern of the next step of the interpretation process.

#### Parsing 
Before talking about `parsing`, it is important to explain the concept of `grammar` in a language, the grammar decides the structure of words (components or tokens) arrangement that makes a valid representation of meaning in that language. This includes and extends to human spoken language like [ibibio](https://en.wikipedia.org/wiki/Ibibio_people), computer programming languages and in the case of the puzzle, a language for expressing the 2D location of the shovel.

A grammar controls what counts as a valid representation of a sequence of tokens. In the case of the puzzle input, examples of valid grammars without using specific values for some tokens are:

- `IDENTIFIER` is at `coordinate`
- `IDENTIFIER` is `coordinate` from `IDENTIFIER`
- `IDENTIFIER` is between `IDENTIFIER` and `IDENTIFIER`

Using the same set of tokens, here are some improper grammars for the same language:
- `IDENTIFIER` at `IDENTIFIER` from `coordinate`
- `coordinate` is `coordinate` at `IDENTIFIER`
- is `IDENTIFIER` from `coordinate`

Same set of tokens, but wildly and intuitively wrong combinations, the whole point of parsing is to extract the relationships between tokens and get a structure that makes extracting meaning from them much easier programmatically.

A common way to define grammar is using [EBNF (Extended Backus-Naur Form)](https://en.wikipedia.org/wiki/Extended_Backus%E2%80%93Naur_form). EBNF is a code that is used to express the syntax of a formal language such as a computer programming language. It consists of terminal symbols and non-terminal production rules which are the governing rules that determine how terminal symbols can be combined into a valid sequence.

```text
digit excluding zero = "1" | "2" | "3" | "4" | "5" | "6" | "7" | "8" | "9" ;
digit                = "0" | digit excluding zero ;
```

Take the example above, we have two production rules, `digit excluding zero` and `digit` and on the right side of the assignment we have different alternatives for those productions and they are separated by a `|`, the alternatives with a quote are called terminal because they end and don't produce anything else, the alternatives without a quote are themselves other production rules that are followed until a terminal is met. Each production rule is terminated with a semi-colon.

Reading this would sound like this, a `digit excluding zero` is either a `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, or `9` and a `digit`
can either be a `0` or any of the nine previous digits.

A production rule can also include a sequence of terminals or nonterminals, each separated by a comma

```text
twelve                          = "1", "2" ;
two hundred one                 = "2", "0", "1" ;
three hundred twelve            = "3", twelve ;
twelve thousand two hundred one = twelve, two hundred one ;
```

An expression that might be repeated or omitted can be placed in curly braces:

```text
positive integer = digit excluding zero, { digit } ;
```

The production rule above would produce any of these values, `1`, `2`, ..., `10`, `1000000`.

An option can be placed within square brackets to represent an expression that would appear at most once in the final expanded language form.

```text
integer = "0" | [ "-" ], positive integer ;
```
In the example above, the values produced can be `0`, a `-` sign followed by any positive integer or just the positive integer without the preceding `-` symbol.

Now let's define the grammar for the language that would encapsulate the expression for the 2D location provided for the puzzle.

```text
statement         = position | relative position | between position;
position          = IDENTIFIER, "is", "at", coordinate;
relative position = IDENTIFIER, "is", coordinate, "from", IDENTIFIER;
between position  = IDENTIFIER, "is", "between", IDENTIFIER, "and", IDENTIFIER;
coordinate        = NUMBER, ",", NUMBER;
```

In our grammar definition, notice how certain alternatives are shown in uppercase, those are a group of tokens that are gotten from the tokenization stage, and they represent a class of whole units of characters like, `ASIUNFD` being an identifier used for a `2D location` and `123` resulting in a `NUMBER` token.

> Think of the grammar definition as a blueprint for a valid statement, any valid statement in that formal language can be constructed by following the rules present in the grammar definition.

That brings us to the [recursive descent](https://en.m.wikipedia.org/wiki/Recursive_descent). It is a technique used to build a parser by writing functions to correspond to the grammar of your language. Rather than having one big complicated function trying to understand everything, the work is divided into smaller functions that each understand one particular grammatical structure/element. Each parsing function returns the structure represented by the grammar rule it parses. Remember what is fed into the parser is a stream of tokens, so it doesn't necessarily return those tokens but a structure that's more meaningful than those tokens.

Notice that from the production rules, the top level production is a statement which is an instruction for each location, and each statement can produce one of three alternatives, a `position statement`, a `relative position statement` or a `between statement`. 

I represent these top level alternatives (production rules) as subclasses of a `Statement` class in my Python implementation.

```python
@dataclass
class Statement:
    name: str

@dataclass
class Position(Statement):
    coordinate: tuple[int, int]

@dataclass
class RelativePosition(Statement):
    coordinate: tuple[int, int]
    reference: str
    
@dataclass
class Between(Statement):
    first: str
    second: str
```

The parser's job is to take in the token stream from the lexing stage and produce a representation that encapsulates meaning. You can see the implementation for the different parsing functions [here](https://github.com/brianobot/advent-of-code-solutions/blob/master/_2026/day_7.py). 

For example, the single instruction
```text
A is at 12,324
```

should be represented as so
```python
Position(name="A", coordinate=(12, 324))
```

After correctly parsing the token stream as per our grammar, the next step is interpretation or execution.

#### Interpretation/Execution
So far in the process of the interpreter we have covered, the goal has been to represent the source code in a different format, the lexing stage converted the source codes into tokens, the parsing stage converted those tokens into statements. The interpretation or execution stage would take those statements and apply them to a program state mapping to change the state of the program based on each statement. The puzzle warned that some of the statements might not amount to a positive change towards finding the shovel, but working with all of them is much easier than finding out what matters and what does not. The program state can be represented by a mapping, and the information that would be stored, would be the location's name as the key and their coordinates that have been calculated so far from the earlier statements.

For a statement like
```text
A is at 12,324
```

The program state should remember that 
```text
A -> (12,324)
```

And after executing 

```text
B is -2,45 from A
```

the program should calculate B's position relative to A, 

```text
B = A + (-2,45) 
```
And then update the program state like

```text
A -> (12, 324)
B -> (10, 369)
```

For my solution, I implemented the program state as a dictionary in python where the keys are the identifiers and the values are their coordinates. Before continuing, you, the language designer, should decide what each statement from the parsing stage means, this logic would drive how the state change is applied to the program state as each statement is processed.

For the `absolute position` statement, I define the meaning as simply assigning the coordinates to the identifier
$$ A = (12, 324) $$

For the `relative position` statement, I define the meaning as adding the coordinates to the reference identifier's coordinate.
$$ B = A + (-2,45) $$

For the `between position` statement, I define the meaning as finding the mid point between a `first` and a `second` identifier's coordinate
$$ C = \frac{(A + B)}{2} $$

The interpreter's task is therefore to translate each statement into operations which would drive the program state. The way I went about this, is to keep the logic execution with the statement class itself, and that method takes in a required instance of an interpreter and made state changes to the interpreter. This way, the interpreter would just call an `execute` method on each statement class type and pass itself to that method to effect state change on itself.

For any `position` statement instance, the `execute` method simply registered an identifier, coordinate as a key-value pair in the interpreter's variables attribute.

```python
# inside the Position class 
    def execute(self, interpreter: "Interpreter"):
        interpreter.variables[self.name] = self.coordinate

# inside the RelativePosition class
    def execute(self, interpreter: "Interpreter"):
        # This retrieves the reference identifier coordinates first 
        # before then calculating the coordinate for the statement identifier.
        ref = interpreter.variables.get(self.reference)
        if ref is None:
            return

        ref_x, ref_y = ref
        interpreter.variables[self.name] = (self.coordinate[0] + ref_x, self.coordinate[1] + ref_y)

# inside the Between class
    def execute(self, interpreter: "Interpreter"):
        # This retrieves the reference first and second identifier 
        # coordinates first before then calculating the coordinate for the statement's identifier.
        first = interpreter.variables.get(self.first)
        second = interpreter.variables.get(self.second)

        if first is None or second is None:
            return 

        first_x, first_y = first
        second_x, second_y = second
        interpreter.variables[self.name] = (first_x + second_x)//2, (first_y + second_y)//2
```

Notice that in the `execute` methods for the `RelativePosition` and `Between` classes, for the logic to work, the reference identifier or the first and the second identifiers must be declared and be available in the interpreter's program state mapping at the point of evaluating the logic, and nothing in the puzzle controls the order location declaration, to prevent the execution logic from crashing when it tries to evaluate identifiers that have not been evaluated yet, the statements have to be sorted in a way to execute statements without dependencies first (these are the `position` statements which do not require other statements to get a complete meaning) and then the other statements that depend on them can be executed without.

To sort the statements such that statements without dependencies are executed first, we need to do a few things, first we need to find a way to know which statements are responsible for defining each identifier, and then for each identifier, we need to know what other identifiers are needed in order to define them.

A mapping of identifiers to the statements that defined them would help with knowing which statement defines what identifier, the key of this mapping would be the identifier, and the value would be the index of the statement that defines the identifier.

My implementation of the symbols table in Python
```python
class Interpreter:
    ...# cropped out other parts of the class for brevity
    
    def build_symbol_table(self):
        self.symbols = {}
        for index, statement in enumerate(self.statements):
            name = statement.name

            # I removed this line because I noticed in my puzzle input 
            # that some Identifiers were defined by multiple statements
            # if name in self.symbols:
                # raise ValueError("Duplicated identifier")
        
            self.symbols[name] = index
        return self.symbols
```
For the dependency graph, I implemented a variant of depth-first search to order the identifiers so that the identifiers needed by other identifiers to qualify their positions are evaluated first. After ordering the identifiers in the correct order, I iterated over that order and then for each identifier, I found the statement that defined it and executed that statement, this way, all statements could be trusted to run correctly without an unevaluated dependency.

> I did notice that some identifiers were indeed dead ends, the way I handled this was to provide a default sentinel value for dead end identifiers and return early to prevent the interpreter from crashing.

After building the different bits of my Interpreter, I connected and ran them in the following order to get the correct location for the `SHOVEL`.

```python
instructions = [
        line.strip() 
        for line in open("_2026/data/day_7_input.txt").readlines()
    ]

tokens: list[list[Token]] = lexer(instructions)
statements: list[Statement] = Parser.parse_program(tokens)

interpreter = Interpreter(statements)
program_state: dict[str, tuple[int, int]] = interpreter.execute()

print(program_state['SHOVEL'])

```

## Conclusion
If you want to see the actual code, you can find [my solution on GitHub](https://github.com/brianobot/advent-of-code-solutions/tree/master/_2026/).

Merry Christmas 🎉✨
