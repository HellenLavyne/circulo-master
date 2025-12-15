from src.cliente.contato_base import ContatoBase


class Contato(ContatoBase):

    def __init__(self, id: str, email: str):
        super().__init__(id, email)

    def getId(self):
        return self.id

    def setId(self, id: str):
        self.id = id

    def setEmail(self, email: str):
        self.email = email

    def __eq__(self, other):
        """ Compara dois objetos Contato pelo seu estado (id e email)."""
        if not isinstance(other, Contato):
            return NotImplemented

        # A compara ção deve se basear nos atributos que definem o contato
        return self.id == other.id and self.email == other.email

    def __hash__(self):
        """ Permite que objetos Contato sejam usados em sets ou dicionários. """
        return hash((self.id, self.email))

    def __repr__(self):
        return f"Contato(id='{self.id}', email='{self.email}')"

