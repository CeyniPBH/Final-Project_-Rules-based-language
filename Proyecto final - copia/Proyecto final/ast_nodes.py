# ============================================================
# ast_nodes.py
# ============================================================
# Implementación EXACTA del AST canónico.
#
# Cumple:
# - Program
# - Rule
# - Condition
# - Atomic Condition
# - Action
# ============================================================


# ------------------------------------------------------------
# Program
# Lista de reglas
# ------------------------------------------------------------
class Program:

    def __init__(self, rules):
        self.rules = rules

    def __repr__(self):
        return f'Program({self.rules})'


# ------------------------------------------------------------
# Rule
# ------------------------------------------------------------
class Rule:

    def __init__(self, name, condition, action):
        self.name = name
        self.condition = condition
        self.action = action

    def __repr__(self):
        return (
            f'Rule({self.name}, '
            f'{self.condition}, '
            f'{self.action})'
        )


# ------------------------------------------------------------
# AND Condition
# ------------------------------------------------------------
class AndCondition:

    def __init__(self, left, right):
        self.left = left
        self.right = right

    def __repr__(self):
        return f'AND({self.left}, {self.right})'


# ------------------------------------------------------------
# Comparison Condition
# ------------------------------------------------------------
class ComparisonCondition:

    def __init__(self, identifier, operator, value):
        self.identifier = identifier
        self.operator = operator
        self.value = value

    def __repr__(self):
        return (
            f'Cmp('
            f'{self.identifier} '
            f'{self.operator} '
            f'{self.value}'
            f')'
        )


# ------------------------------------------------------------
# Fact Condition
# ------------------------------------------------------------
class FactCondition:

    def __init__(self, identifier):
        self.identifier = identifier

    def __repr__(self):
        return f'Fact({self.identifier})'


# ------------------------------------------------------------
# Action
# ------------------------------------------------------------
class Action:

    def __init__(self, identifier):
        self.identifier = identifier

    def __repr__(self):
        return f'Action({self.identifier})'