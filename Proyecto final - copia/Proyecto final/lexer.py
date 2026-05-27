# ============================================================
# lexer.py
# ============================================================
# Lexer manual.
#
# NO usa librerías externas.
#
# Cumple:
# - Keywords case-sensitive
# - Identificadores válidos
# - Ignorar whitespace
# - Enteros positivos/base 10
# ============================================================

from tokens import *


# ------------------------------------------------------------
# Clase Token
# ------------------------------------------------------------
class Token:

    def __init__(self, type_, value):
        self.type = type_
        self.value = value

    def __repr__(self):
        return f'Token({self.type}, {self.value})'


# ------------------------------------------------------------
# Lexer
# ------------------------------------------------------------
class Lexer:

    def __init__(self, text):

        self.text = text
        self.pos = 0

        self.current_char = (
            self.text[self.pos]
            if text
            else None
        )


    # --------------------------------------------------------
    # Avanzar carácter
    # --------------------------------------------------------
    def advance(self):

        self.pos += 1

        if self.pos >= len(self.text):
            self.current_char = None
        else:
            self.current_char = self.text[self.pos]


    # --------------------------------------------------------
    # Ignorar whitespace
    #
    # Cumple:
    # "Extra whitespace should be ignored"
    # --------------------------------------------------------
    def skip_whitespace(self):

        while (
            self.current_char is not None
            and self.current_char.isspace()
        ):
            self.advance()


    # --------------------------------------------------------
    # Leer enteros
    # --------------------------------------------------------
    def number(self):

        result = ''

        while (
            self.current_char is not None
            and self.current_char.isdigit()
        ):

            result += self.current_char
            self.advance()

        return int(result)


    # --------------------------------------------------------
    # Leer identificadores válidos
    #
    # Cumple EXACTAMENTE:
    #
    # - lowercase letters
    # - digits
    # - underscores
    # - start with letter
    # --------------------------------------------------------
    def identifier(self):

        result = ''

        # Debe iniciar con letra minúscula
        if not self.current_char.islower():

            raise Exception(
                'Identifier must start with lowercase letter'
            )

        result += self.current_char
        self.advance()

        while (

            self.current_char is not None

            and (

                self.current_char.islower()
                or self.current_char.isdigit()
                or self.current_char == '_'
            )
        ):

            result += self.current_char
            self.advance()

        # ----------------------------------------------------
        # Keywords EXACTAS
        # ----------------------------------------------------
        if result == 'rule':
            token = Token(RULE, result)
            print(f'TOKEN -> {token}')
            return token

        if result == 'if':
            token = Token(IF, result)
            print(f'TOKEN -> {token}')
            return token

        if result == 'then':
            token = Token(THEN, result)
            print(f'TOKEN -> {token}')
            return token

        if result == 'AND':
            token = Token(AND, result)
            print(f'TOKEN -> {token}')
            return token

        token = Token(ID, result)
        print(f'TOKEN -> {token}')
        return token


    # --------------------------------------------------------
    # Obtener siguiente token
    # --------------------------------------------------------
    def get_next_token(self):

        while self.current_char is not None:

            # Ignorar espacios
            if self.current_char.isspace():

                self.skip_whitespace()
                continue

            # --------------------------------------------------------
            # Keyword AND (case-sensitive)
            # --------------------------------------------------------
            if self.text[self.pos:self.pos + 3] == 'AND':

                self.advance()
                self.advance()
                self.advance()

                token = Token(AND, 'AND')

                print(f'TOKEN -> {token}')

                return token


            # --------------------------------------------------------
            # Identificadores
            # --------------------------------------------------------
            if self.current_char.islower():

                return self.identifier()

            # Enteros
            if self.current_char.isdigit():

                token = Token(VALUE, self.number())
                print(f'TOKEN -> {token}')
                return token

            # :
            if self.current_char == ':':

                self.advance()

                token = Token(COLON, ':')
                print(f'TOKEN -> {token}')
                return token

            # >
            if self.current_char == '>':

                self.advance()

                token = Token(GT, '>')
                print(f'TOKEN -> {token}')
                return token

            # <
            if self.current_char == '<':

                self.advance()

                token = Token(LT, '<')
                print(f'TOKEN -> {token}')
                return token

            # =
            if self.current_char == '=':

                self.advance()

                token = Token(EQ, '=')
                print(f'TOKEN -> {token}')
                return token

            raise Exception(
                f'Caracter inválido: {self.current_char}'
            )

        return Token(EOF, None)