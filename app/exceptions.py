class ItemNaoEncontradoException(Exception):
    def __init__(self, item_nome: str, item_id: int):
        self.item_nome = item_nome
        self.item_id = item_id
        self.message = f"{self.item_nome} com ID {self.item_id} não encontrado."
        super().__init__(self.message)