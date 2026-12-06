# Query language

The query language filters players using team and statistics conditions. A query
is parsed by `parse_query` into the existing matcher objects, so the same matcher
can be passed to `Statistics.matches` as one built with `QueryBuilder`.

## Syntax

The grammar is:

```text
query          := or-expression
or-expression  := and-expression ("or" and-expression)*
and-expression := condition ("and" condition)*
condition      := ["not"] atom
atom           := "team" "=" TEAM
                | ATTRIBUTE ">=" INTEGER
                | ATTRIBUTE "<" INTEGER
ATTRIBUTE      := "goals" | "assists" | "points"
```

`not` applies to the single condition immediately after it. Precedence, from
strongest to weakest, is `not`, `and`, then `or`. Parentheses are not supported.
Keywords and attribute names are case-insensitive. Team values are compared
exactly, including case. Numeric values are integers; negative integers are
accepted by the parser.

The precedence structure can be read from the top down: an OR query contains
AND groups, and each AND group contains conditions that may be negated.

```mermaid
flowchart TD
    Query[Query] --> OrExpr[OR expression]
    OrExpr --> AndExpr1[AND expression]
    OrExpr --> AndExpr2[AND expression]
    AndExpr1 --> Condition1[Condition]
    AndExpr1 --> Condition2[Condition]
    Condition1 --> NotCheck{Starts with not?}
    NotCheck -->|Yes| Negated[Negated atom]
    NotCheck -->|No| Atom[Atom]
```

## Examples

Select players on the New York Rangers:

```text
team = NYR
```

Select Rangers with 10 to 19 goals:

```text
team = NYR and goals >= 10 and goals < 20
```

Exclude players with at least 50 points:

```text
not points >= 50
```

Select players who either have 10 assists and fewer than 10 goals on
Philadelphia, or at least 50 points on Edmonton:

```text
team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50
```

The last query is interpreted as:

```text
(team = PHI and assists >= 10 and goals < 10)
or
(team = EDM and points >= 50)
```

## Using the parser

With `query-language/src` on `PYTHONPATH`, parse a query and pass the resulting
matcher to `Statistics.matches`:

```python
from query_parser import parse_query

matcher = parse_query("team = NYR and goals >= 10 and goals < 20")
players = stats.matches(matcher)
```

The parser raises `ValueError` for empty or malformed queries, unsupported
attributes or operators, and non-integer numeric values.

## Implementation

`query_parser.py` tokenizes the input and parses it in precedence order. It
builds each atom through `QueryBuilder`; it does not reimplement condition
matching. AND conditions are chained on a builder, while OR combines the
completed AND branches with `one_of`. Unary negation uses `QueryBuilder.not_`,
which wraps the condition matcher in the existing `Not` matcher.

```mermaid
flowchart LR
    Text[Query text] --> Tokens[Tokenizer]
    Tokens --> Parser[Recursive-descent parser]
    Parser --> Builder[QueryBuilder]
    Builder --> Matchers[Existing matcher objects]
    Matchers --> Statistics[Statistics.matches]
    Statistics --> Players[Matching players]
```

`Statistics.matches` evaluates the returned matcher's `test(player)` method
for each player. The matcher implementations in `matchers.py` remain the single
source of truth for team equality, numeric comparisons, AND, OR and NOT.