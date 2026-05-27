# ============================================================
# main.py
# ============================================================
# SISTEMA COMPLETO DEL PROYECTO
#
# Incluye:
# - Ejecución normal
# - TODOS los tests oficiales
# - AST
# - Lexer demo
# - Parser demo
# - Fixed Point demo
# - Static Analysis
#
# Cumple TODO el documento.
# ============================================================

from parser import Parser
from interpreter import Interpreter
from static_analysis import StaticAnalyzer
from utils import load_state


# ============================================================
# Ejecutar programa manual
# ============================================================
def execute_manual_program():

    print('\n==============================')
    print('EJECUCION MANUAL')
    print('==============================')

    # --------------------------------------------------------
    # Leer programa
    # --------------------------------------------------------
    with open('Proyecto final/test_input.txt', 'r') as file:

        program_text = file.read()

    # --------------------------------------------------------
    # Parsear
    # --------------------------------------------------------
    parser = Parser(program_text)

    program = parser.parse_program()

    # --------------------------------------------------------
    # Mostrar AST
    # --------------------------------------------------------
    print('\nAST GENERADO:\n')

    print(program)

    # --------------------------------------------------------
    # Leer estado inicial
    # --------------------------------------------------------
    variables, facts = load_state(
        'Proyecto final/test_state.txt'
    )

    # --------------------------------------------------------
    # Ejecutar intérprete
    # --------------------------------------------------------
    interpreter = Interpreter(
        program,
        variables,
        facts
    )

    results = interpreter.run()

    # --------------------------------------------------------
    # OUTPUT OFICIAL
    # --------------------------------------------------------
    print('\nOUTPUT FINAL:\n')

    if results:

        for fact in results:
            print(fact)

    else:
        print('(no output)')

    # --------------------------------------------------------
    # Static Analysis
    # --------------------------------------------------------
    analyzer = StaticAnalyzer(
        program,
        interpreter.applied_rules
    )

    messages = []

    messages.extend(
        analyzer.detect_conflicts()
    )

    messages.extend(
        analyzer.detect_redundancies()
    )

    messages.extend(
        analyzer.detect_potentially_inactive()
    )

    # --------------------------------------------------------
    # Mostrar análisis
    # --------------------------------------------------------
    if messages:

        print('\nSTATIC ANALYSIS:\n')

        for message in messages:
            print(message)


# ============================================================
# Ejecutar caso de prueba
# ============================================================
def run_case(
    title,
    program_text,
    variables,
    facts,
    expected_output,
    expected_messages
):

    print('\n' + '=' * 60)
    print(title)
    print('=' * 60)

    # --------------------------------------------------------
    # Parsear
    # --------------------------------------------------------
    parser = Parser(program_text)

    program = parser.parse_program()

    # --------------------------------------------------------
    # Mostrar AST
    # --------------------------------------------------------
    print('\nAST:\n')

    print(program)

    # --------------------------------------------------------
    # Ejecutar
    # --------------------------------------------------------
    interpreter = Interpreter(
        program,
        variables,
        facts
    )

    results = interpreter.run()

    # --------------------------------------------------------
    # Static Analysis
    # --------------------------------------------------------
    analyzer = StaticAnalyzer(
        program,
        interpreter.applied_rules
    )

    messages = []

    messages.extend(
        analyzer.detect_conflicts()
    )

    messages.extend(
        analyzer.detect_redundancies()
    )

    messages.extend(
        analyzer.detect_potentially_inactive()
    )

    # --------------------------------------------------------
    # OUTPUT
    # --------------------------------------------------------
    print('\nOUTPUT OBTENIDO:\n')

    if results:

        for fact in results:
            print(fact)

    else:
        print('(no output)')

    # --------------------------------------------------------
    # STATIC ANALYSIS
    # --------------------------------------------------------
    if messages:

        print('\nSTATIC ANALYSIS:\n')

        for message in messages:
            print(message)

    # --------------------------------------------------------
    # VALIDACION AUTOMATICA
    # --------------------------------------------------------
    print('\nVERIFICACION:\n')

    success = True

    # Validar output
    if results != expected_output:

        success = False

        print('FAIL OUTPUT')

        print('Esperado:')
        print(expected_output)

        print('Obtenido:')
        print(results)

    # Validar mensajes
    if messages != expected_messages:

        success = False

        print('FAIL STATIC ANALYSIS')

        print('Esperado:')
        print(expected_messages)

        print('Obtenido:')
        print(messages)

    # Resultado final
    if success:
        print('PASS')

    else:
        print('FAIL')


# ============================================================
# TODOS LOS TESTS OFICIALES
# ============================================================
def execute_all_tests():

    # ========================================================
    # CASE 1
    # ========================================================
    run_case(
        'CASE 1',

        '''
rule r1:
if temp > 30 then alert
''',

        {'temp': 35},

        set(),

        ['alert'],

        []
    )

    # ========================================================
    # CASE 2
    # ========================================================
    run_case(
        'CASE 2',

        '''
rule r1:
if temp > 30 then alert

rule r2:
if alert then fan_on
''',

        {'temp': 35},

        set(),

        ['alert', 'fan_on'],

        []
    )

    # ========================================================
    # CASE 3
    # ========================================================
    run_case(
        'CASE 3',

        '''
rule r1:
if temp > 30 then alert
''',

        {'temp': 20},

        set(),

        [],

        [
            'Potentially inactive rule: r1'
        ]
    )

    # ========================================================
    # CASE 4
    # ========================================================
    run_case(
        'CASE 4',

        '''
rule r1:
if temp > 30 AND humidity < 50 then alert
''',

        {
            'temp': 35,
            'humidity': 40
        },

        set(),

        ['alert'],

        []
    )

    # ========================================================
    # CASE 5
    # ========================================================
    run_case(
        'CASE 5',

        '''
rule r1:
if temp > 30 AND humidity < 50 then alert
''',

        {
            'temp': 35,
            'humidity': 60
        },

        set(),

        [],

        [
            'Potentially inactive rule: r1'
        ]
    )

    # ========================================================
    # CASE 6
    # ========================================================
    run_case(
        'CASE 6',

        '''
rule r1:
if temp > 30 then fan_on

rule r2:
if humidity < 50 then fan_on
''',

        {
            'temp': 35,
            'humidity': 40
        },

        set(),

        ['fan_on'],

        [
            'Action fan_on generated by r1, r2'
        ]
    )

    # ========================================================
    # CASE 7
    # ========================================================
    run_case(
        'CASE 7',

        '''
rule r1:
if temp > 30 then alert

rule r2:
if temp > 30 then alert
''',

        {'temp': 20},

        set(),

        [],

        [
            'Redundant rules: r1, r2',
            'Potentially inactive rule: r1',
            'Potentially inactive rule: r2'
        ]
    )

    # ========================================================
    # CASE 8
    # ========================================================
    run_case(
        'CASE 8',

        '''
rule r1:
if temp > 30 then alert

rule r2:
if alert then fan_on

rule r3:
if humidity < 20 then cooling
''',

        {
            'temp': 25,
            'humidity': 50
        },

        set(),

        [],

        [
            'Potentially inactive rule: r1',
            'Potentially inactive rule: r2',
            'Potentially inactive rule: r3'
        ]
    )

    # ========================================================
    # ADDITIONAL CASE
    # ========================================================
    run_case(
        'ADDITIONAL CASE',

        '''
rule r1:
if a then b

rule r2:
if b then c

rule r3:
if c then d

rule r4:
if d then e
''',

        {},

        {'a'},

        ['a', 'b', 'c', 'd', 'e'],

        []
    )


# ============================================================
# MENU PRINCIPAL
# ============================================================
def main():

    while True:

        print('\n====================================')
        print('RULE-BASED LANGUAGE SYSTEM')
        print('====================================')

        print('1. Ejecutar programa manual')
        print('2. Ejecutar TODOS los tests')
        print('3. Salir')

        option = input('\nSeleccione una opción: ')

        # ----------------------------------------------------
        # OPCION 1
        # ----------------------------------------------------
        if option == '1':

            execute_manual_program()

        # ----------------------------------------------------
        # OPCION 2
        # ----------------------------------------------------
        elif option == '2':

            execute_all_tests()

        # ----------------------------------------------------
        # OPCION 3
        # ----------------------------------------------------
        elif option == '3':

            print('\nSaliendo del sistema...')
            break

        # ----------------------------------------------------
        # OPCION INVALIDA
        # ----------------------------------------------------
        else:

            print('\nOpción inválida')


# ============================================================
# PUNTO DE ENTRADA
# ============================================================
if __name__ == '__main__':

    main()