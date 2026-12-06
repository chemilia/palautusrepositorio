import re

from query_builder import QueryBuilder


_TOKEN_PATTERN = re.compile(
    r"\s*(>=|<=|!=|==|[<>=()]|[A-Za-z_][A-Za-z0-9_-]*|-?\d+)"
)
_NUMERIC_ATTRIBUTES = {"goals", "assists", "points"}


def _tokenize(query):
    if not isinstance(query, str):
        raise ValueError("Query must be a string")

    tokens = []
    position = 0

    while position < len(query):
        match = _TOKEN_PATTERN.match(query, position)
        if match is None:
            if query[position:].strip() == "":
                break
            raise ValueError("Invalid query syntax")

        tokens.append(match.group(1))
        position = match.end()

    return tokens


def parse_query(query):
    parser = _Parser(_tokenize(query))
    matcher = parser.parse_or()
    if parser.position != len(parser.tokens):
        raise ValueError("Invalid query syntax")
    return matcher


class _Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    def parse_or(self):
        branches = [self.parse_and()]
        while self._accept("or"):
            branches.append(self.parse_and())

        if len(branches) == 1:
            return branches[0]
        return QueryBuilder().one_of(*branches).build()

    def parse_and(self):
        builder = QueryBuilder()
        has_condition = False

        while True:
            negated = self._accept("not")
            condition = self._parse_condition()
            if negated:
                builder.not_(_build_condition(condition))
            else:
                _add_condition(builder, condition)
            has_condition = True

            if not self._accept("and"):
                break

        if not has_condition:
            raise ValueError("Expected a query condition")
        return builder.build()

    def _parse_condition(self):
        if self.position + 3 > len(self.tokens):
            raise ValueError("Expected a query condition")

        attribute, operator, value = self.tokens[self.position:self.position + 3]
        self.position += 3
        attribute = attribute.lower()
        if attribute == "team" and operator == "=":
            return attribute, operator, value

        if attribute not in _NUMERIC_ATTRIBUTES or operator not in (">=", "<"):
            raise ValueError("Unsupported query condition")

        try:
            numeric_value = int(value)
        except ValueError as error:
            raise ValueError("Expected an integer value") from error

        return attribute, operator, numeric_value

    def _accept(self, expected):
        if self.position < len(self.tokens) and self.tokens[self.position].lower() == expected:
            self.position += 1
            return True
        return False


def _add_condition(builder, condition):
    attribute, operator, value = condition
    if attribute == "team":
        builder.plays_in(value)
    elif operator == ">=":
        builder.has_at_least(value, attribute)
    else:
        builder.has_fewer_than(value, attribute)


def _build_condition(condition):
    builder = QueryBuilder()
    _add_condition(builder, condition)
    return builder.build()