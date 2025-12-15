from src.aluno.base.circulo import Circulo
from src.aluno.base.contato import Contato
from src.cliente.circulo_not_found_exception import CirculoNotFoundException
from src.cliente.contato_not_found_exception import ContatoNotFoundException
from src.cliente.icirculo_operations_manager import ICirculoOperationsManager
from src.cliente.icirculos_manager import ICirculosManager
from src.cliente.icontatos_manager import IContatosManager



class GContatos(IContatosManager, ICirculosManager, ICirculoOperationsManager):

    def __init__(self):
        self.contatos = {} # {id: Contatos}
        self.circulos = {} # {id: Círculo}
        self.favoritos = set() # {contact_id}

    # IContatosManager Implementação

    def createContact(self, id: str, email: str) -> bool:
        # Não deve ser possível adicionar um contato com ID já adicionado.
        if id in self.contatos:
            return False

        contato = Contato(id, email)
        self.contatos[id] = contato
        return True

    def getAllContacts(self) -> list:
        # Retorna a lista com todos os contatos ordenados por nome/ID
        contacts_list = list(self.contatos.values())
        contacts_list.sort(key=lambda c: c.getId())
        return contacts_list

    def updateContact(self, contato: Contato) -> bool:
        # Atualiza o email do contato
        contato_id = contato.getId()
        if contato_id in self.contatos:
            self.contatos[contato_id].setEmail(contato.getEmail())
            return True
        return False

    def removeContact(self, id: str) -> bool:
        # Remove um contato
        if id in self.contatos:
            # Remove o contato de todos os círculos antes de remover o objeto Contato
            for circulo in self.circulos.values():
                circulo.removeContato(id)

            # Remove dos favoritos
            self.favoritos.discard(id)
            del self.contatos[id]
            return True
        return False

    def getContact(self, id: str) -> Contato:
        # Busca um contato
        return self.contatos.get(id)

    def getNumberOfContacts(self) -> int:
        # Retorna o número de contatos cadastrados.
        return len(self.contatos)

    def favoriteContact(self, idContato: str) -> bool:
        # Marca um contato como favorito
        if idContato not in self.contatos:
            return False

        self.favoritos.add(idContato)
        return True

    def unfavoriteContact(self, idContato: str) -> bool:
        # Faz um contato deixar de ser favorito
        if idContato not in self.contatos:
            return False
        if idContato in self.favoritos:
            self.favoritos.remove(idContato)
            return True
        return False

    def isFavorited(self, id: str) -> bool:
        # Verifica se um contato é favorito
        return id in self.favoritos

    def getFavorited(self) -> list:
        # Pega a lista de todos os favoritos
        favorites_list = [self.contatos[id]for id in self.favoritos]
        # Lista de favoritos Ordenada por nome/id
        favorites_list.sort(key=lambda c: c.getId())
        return favorites_list

    # ICirculoManager Implementação

    def createCircle(self, id: str, limite: int) -> bool:
        # Adicionar um círculo
        if id in self.circulos:
            return False

        circulo = Circulo(id, limite)
        self.circulos[id] = circulo
        return True

    def updateCircle(self, circulo: Circulo) -> bool:
        # Atualizar o limite de armazenamento de um círculo
        circulo_id = circulo.getId()

        # Validação do limite
        if circulo.getLimite() <= 0:
            return False

        # Verifica se o círculo existe
        if circulo_id in self.circulos:
            # Se existir e o limite for válido, atualiza
            self.circulos[circulo_id].setLimite(circulo.getLimite())
            return True
        return False

    def getCircle(self, idCirculo: str) -> Circulo:
        # Buscar em círculo
        return self.circulos.get(idCirculo)

    def getAllCircles(self) -> list:
        # Retorna  todos os círculos cadastrados, ordenados por nome/ID
        circles_list = list(self.circulos.values())
        circles_list.sort(key=lambda c: c.getId())
        return circles_list

    def removeCircle(self, idCirculo: str) -> bool:
        # Remover um círculo
        if idCirculo in self.circulos:
            del self.circulos[idCirculo]
            return True
        return False

    def getNumberOfCircles(self) -> int:
        # Número de círculos
        return len(self.circulos)

    # ICirculoOperationManager Implementação

    def _check_existence(self, idContato: str = None, idCirculo: str = None):
        """ Verifica a existência e laça a exceção apropriada. """
        if idContato is not None and idContato not in self.contatos:
            # Se o contato informado não existir, uma exceção (ContatoNotFoundException) deve ser lançada
            raise ContatoNotFoundException(idContato)

        if idCirculo is not None and idCirculo not in self.circulos:
            raise CirculoNotFoundException(idCirculo)

    def tie(self, idContato: str, idCirculo: str) -> bool:
        # Verifica se o Contato existe
        if idContato not in self.contatos:
            raise ContatoNotFoundException(idContato)

        # Verifica se o Círculo existe
        if idCirculo not in self.circulos:
            # Se o círculo não existe, lança a exceção esperada pelo teste.
            raise CirculoNotFoundException(idCirculo)

        circulo = self.circulos[idCirculo] # Se existir, recupera o objeto Circulo
        contato_adicionado = circulo.addContato(idContato)

        #Se addContato falhar (cheio ou duplicado), retorna False
        return contato_adicionado

    def untie(self, idContato: str, idCirculo: str) -> bool:
        # Verifica se o contato existe
        if idContato not in self.contatos:
            raise ContatoNotFoundException(idContato)

        # Verifica se o círculo existe
        if idCirculo not in self.circulos:
            raise CirculoNotFoundException(idCirculo)

        circulo = self.circulos[idCirculo]

        # removeContato retorna True se removeu, False caso contrário
        return circulo.removeContato(idContato)

    def getContacts(self, id: str) -> list:
        # Retorna a lista de contatos ordenadas por nome contido em um círculo.
        if id not in self.circulos:
            # O ID é do círculo, portanto, deve-se verificar o círculo.
            raise CirculoNotFoundException(id)

        circulo = self.circulos[id]

        #Recupera os objetos Contato dos IDs no círculo
        contacts_list = [self.contatos[contact_id] for contact_id in circulo.getContatos()]

        # Ordenada por nome/ID
        contacts_list.sort(key=lambda c: c.getId())
        return contacts_list

    def getCircles(self, id: str) -> list:
        # Listar todos os círculos os quais um contato pertence
        self._check_existence(idContato=id)

        circles_list = []
        for circulo in self.circulos.values():
            if id in circulo.getContatos():
                circles_list.append(circulo)

        # Ordenado pelo nome/ID
        circles_list.sort(key=lambda c: c.getId())
        return circles_list

    def getCommomCircle(self, idContato1: str, idContato2: str) -> list:
        # Círculos em comum
        self._check_existence(idContato=idContato1)
        self._check_existence(idContato=idContato2)

        # Pega os IDs dos círculos de cada contato
        circles1_ids = set(c.getId() for c in self.getCircles(idContato1))
        circles2_ids = set(c.getId() for c in self.getCircles(idContato2))

        # Interseção dos IDs dos círculos
        common_ids = circles1_ids.intersection(circles2_ids)

        # Recupera os objetos Circulo
        common_circles = [self.circulos[id] for id in common_ids]

        # Ordena pelo identificador dos círculos
        common_circles.sort(key=lambda c: c.getId())
        return common_circles
