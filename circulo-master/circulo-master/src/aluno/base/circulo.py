from src.cliente.circulo_base import CirculoBase


class Circulo(CirculoBase):

    def __init__(self, id: str, limite: int):
        super().__init__(id, limite)
        self.contatos = set() # Armazena os IDs dos contatos

    def getNumberOfContacts(self):
        return len(self.contatos)

    def setLimite(self, limite: int):
        self.limite = limite

    # Métodos auxiliares para GContatos
    def addContato(self, contato_id: str):
        """Adiciona o ID de um contato ao círculo se houver limite."""
        # Verifica se o contato já está no círculo
        if contato_id in self.contatos:
            return False

        if self.getNumberOfContacts() < self.limite:
            self.contatos.add(contato_id)
            return True
        return False

    def removeContato(self, contato_id: str):
        """Remove o ID de um contato do círculo."""
        if contato_id in self.contatos:
            self.contatos.remove(contato_id)
            return True
        return False

    def getContatos(self):
        """Retorna o set de IDs de contatos."""
        return self.contatos

    def __repr__(self):
        return f"Circulo(id='{self.id}'. limite={self.limite}, contatos={self.getNumberOfContacts()})"

    def __eq__(self, other):
        """Compara dois objetos Circulo pelo seu ID e Limite."""
        if not isinstance(other, Circulo):
            return NotImplemented

        # Comparação apenas de ID e limite.
        return self.id == other.id and \
            self.limite == other.limite

    def __hash__(self):
        """Define o hash do objeto com base em seus atributos imutáveis (ID e Limite)
           e do set de contatos (que pode mudar)."""
        return hash((self.id, self.limite, frozenset(self.contatos)))

    def __repr__(self):
        return f"Circulo(id='{self.id}', limite={self.limite}, contatos={self.getNumberOfContacts()})"