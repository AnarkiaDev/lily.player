"""
Regras de embaralhamento da Lily.

A ideia é simples: a música que está tocando continua no topo da lista e
o restante é embaralhado. Assim o usuário não perde de vista o que está
ouvindo ao apertar "Embaralhar".
"""

import random


def embaralhar_lista(
    lista: list[str],
    musica_atual: str | None = None,
) -> list[str]:
    """Retorna uma NOVA lista embaralhada, com a música atual na frente.

    - A lista original não é modificada.
    - Se `musica_atual` não estiver na lista, apenas embaralha tudo.
    - Duplicatas são preservadas, removendo somente a ocorrência atual.
    """
    itens = list(lista)

    if not itens:
        return []

    if musica_atual and musica_atual in itens:
        itens.remove(musica_atual)
        random.shuffle(itens)
        return [musica_atual] + itens

    random.shuffle(itens)
    return itens
