# ============================================================
# interpreter.py
# ============================================================
# Intérprete oficial.
#
# Cumple:
# - Variables y facts separados
# - Evaluación de condiciones
# - Fixed Point
# - Determinismo
# - Facts sin duplicados
# ============================================================

from ast_nodes import (
    AndCondition,
    ComparisonCondition,
    FactCondition
)


class Interpreter:

    def __init__(
        self,
        program,
        variables,
        initial_facts
    ):

        self.program = program

        # Variables
        self.variables = variables

        # Facts activos
        self.active_facts = set(initial_facts)

        # Reglas aplicadas
        self.applied_rules = set()


    # --------------------------------------------------------
    # Evaluar condición
    # --------------------------------------------------------
    def evaluate_condition(self, condition):

        # AND
        if isinstance(condition, AndCondition):

            return (
                self.evaluate_condition(condition.left)
                and
                self.evaluate_condition(condition.right)
            )

        # Comparison
        if isinstance(condition, ComparisonCondition):

            value = self.variables.get(
                condition.identifier,
                0
            )

            if condition.operator == '>':
                return value > condition.value

            if condition.operator == '<':
                return value < condition.value

            if condition.operator == '=':
                return value == condition.value

        # Fact
        if isinstance(condition, FactCondition):

            return (
                condition.identifier
                in self.active_facts
            )

        return False


    # --------------------------------------------------------
    # Ejecutar programa
    #
    # Fixed Point
    # --------------------------------------------------------
    def run(self):

        iteration = 1

        changed = True

        while changed:

            print(f'\nITERACION {iteration}')

            print(
                'Facts actuales:',
                self.active_facts
            )

            changed = False

            # Simultaneidad
            # Garantiza determinismo
            new_facts = set()

            # Evaluar TODAS las reglas
            for rule in self.program.rules:

                if self.evaluate_condition(rule.condition):

                    print(
                        f'Regla aplicada: {rule.name}'
                    )

                    self.applied_rules.add(rule.name)

                    fact = rule.action.identifier

                    if fact not in self.active_facts:

                        new_facts.add(fact)

            # Agregar facts
            if new_facts:

                self.active_facts.update(new_facts)

                changed = True

            iteration += 1

        print('\nNo hay nuevos facts')

        # Orden lexicográfico
        return sorted(self.active_facts)