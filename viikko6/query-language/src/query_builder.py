from matchers import All, And, HasAtLeast, HasFewerThan, Not, Or, PlaysIn


class QueryBuilder:
    def __init__(self):
        self._matchers = [All()]

    def plays_in(self, team):
        self._matchers.append(PlaysIn(team))
        return self

    def has_at_least(self, value, attr):
        self._matchers.append(HasAtLeast(value, attr))
        return self

    def has_fewer_than(self, value, attr):
        self._matchers.append(HasFewerThan(value, attr))
        return self

    def one_of(self, *matchers):
        self._matchers.append(Or(*matchers))
        return self

    def not_(self, matcher):
        self._matchers.append(Not(matcher))
        return self

    def build(self):
        if len(self._matchers) == 1:
            return self._matchers[0]

        return And(*self._matchers)
