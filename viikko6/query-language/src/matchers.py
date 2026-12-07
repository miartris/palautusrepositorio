class And:
    def __init__(self, *matchers):
        self._matchers = matchers

    def test(self, player):
        for matcher in self._matchers:
            if not matcher.test(player):
                return False

        return True

class All:
    def __init__(self, *matchers):
        self._matchers = matchers

    def test(self, player):
        return True
class Or:
    def __init__(self, *matchers):
        self._matchers = matchers

    def test(self, player):
        for matcher in self._matchers:
            if matcher.test(player):
                return True

        return False



class Not:
    def __init__(self, query):
            self._query = query

    def test(self, player):
        return not self._query.test(player)

class PlaysIn:
    def __init__(self, team):
        self._team = team

    def test(self, player):
        return player.team == self._team


class HasAtLeast:
    def __init__(self, value, attr):
        self._value = value
        self._attr = attr

    def test(self, player):
        player_value = getattr(player, self._attr)

        return player_value >= self._value

class HasFewerThan:
    def __init__(self, value, attr):
        self._value = value
        self._attr = attr
    def test(self, player):
        player_value = getattr(player, self._attr)

        return not (player_value >= self._value)

class QueryBuilder():
    def __init__(self, build_query=And):
        self._build_query = build_query
        self._matchers = []

    def add_matcher(self, matcher):
        self._matchers.append(matcher)
        return self

    def all(self):
        return self.add_matcher(All())

    def and_(self, *matchers):
        return self.add_matcher(And(*matchers))

    def or_(self, *matchers):
        return self.add_matcher(Or(*matchers))

    def not_(self, query):
        return self.add_matcher(Not(query))

    def plays_in(self, team):
        return self.add_matcher(PlaysIn(team))

    def has_at_least(self, value, attr):
        return self.add_matcher(HasAtLeast(value, attr))

    def has_fewer_than(self, value, attr):
        return self.add_matcher(HasFewerThan(value, attr))

    def build(self):
        query = self._build_query(*self._matchers)
        self._matchers.clear()
        return query

    def build_query(self):
        return self.build()
