# ============================================================
# parser.py
# ============================================================
# Parser LL(1) manual.
#
# Cumple:
# - Parser manual
# - AST
# - Recursión descendente
# - Transformación LL(1)
# ============================================================

from lexer import Lexer
from tokens import *

from ast_nodes import (
    Program,
    Rule,
    AndCondition,
    ComparisonCondition,
    FactCondition,
    Action
)


class Parser:

    def __init__(self, text):

        self.lexer = Lexer(text)
        self.current_token = self.lexer.get_next_token()


    # --------------------------------------------------------
    # Consumir token
    # --------------------------------------------------------
    def eat(self, token_type):

        print(f'Consumiendo token: {self.current_token}')

        if self.current_token.type == token_type:

            self.current_token = (
                self.lexer.get_next_token()
            )

        else:

            raise Exception(
                f'Error sintáctico. '
                f'Se esperaba {token_type} '
                f'pero llegó {self.current_token.type}'
            )


    # --------------------------------------------------------
    # Program -> RuleList
    # --------------------------------------------------------
    def parse_program(self):

        print('Parsing Program...')

        rules = []

        while self.current_token.type != EOF:

            rules.append(
                self.parse_rule()
            )

        return Program(rules)


    # --------------------------------------------------------
    # Rule
    # --------------------------------------------------------
    def parse_rule(self):

        print('Parsing Rule...')

        self.eat(RULE)

        rule_name = self.current_token.value
        self.eat(ID)

        self.eat(COLON)

        self.eat(IF)

        condition = self.parse_condition()

        self.eat(THEN)

        action = self.parse_action()

        return Rule(
            rule_name,
            condition,
            action
        )


    # --------------------------------------------------------
    # Cond -> Atom (AND Atom)*
    #
    # Transformación LL(1)
    # --------------------------------------------------------
    def parse_condition(self):

        left = self.parse_atom()

        while self.current_token.type == AND:

            self.eat(AND)

            right = self.parse_atom()

            left = AndCondition(left, right)

        return left


    # --------------------------------------------------------
    # Atom
    # --------------------------------------------------------
    def parse_atom(self):

        identifier = self.current_token.value
        self.eat(ID)

        # Fact
        if self.current_token.type not in [GT, LT, EQ]:

            return FactCondition(identifier)

        operator = self.current_token.value

        if self.current_token.type == GT:
            self.eat(GT)

        elif self.current_token.type == LT:
            self.eat(LT)

        elif self.current_token.type == EQ:
            self.eat(EQ)

        value = self.current_token.value
        self.eat(VALUE)

        return ComparisonCondition(
            identifier,
            operator,
            value
        )


    # --------------------------------------------------------
    # Action
    # --------------------------------------------------------
    def parse_action(self):

        identifier = self.current_token.value

        self.eat(ID)

        return Action(identifier)