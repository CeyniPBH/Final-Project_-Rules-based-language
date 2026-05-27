# ============================================================
# utils.py
# ============================================================
# Lectura del estado inicial.
#
# Cumple:
# - Variables
# - Facts
# - Estado separado
# ============================================================


def load_state(filename):

    variables = {}
    facts = set()

    with open(filename, 'r') as file:

        for line in file:

            line = line.strip()

            if not line:
                continue

            # Variable
            if '=' in line:

                name, value = line.split('=')

                variables[name.strip()] = (
                    int(value.strip())
                )

            # Fact
            else:

                facts.add(line)

    return variables, facts