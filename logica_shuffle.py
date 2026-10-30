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
    """Embaralha a lista recebida e devolve a música atual na posição 0.

    - A lista original não é modificada; uma nova lista é retornada.
    - Se `musica_atual` estiver na lista, ela é retirada antes do sorteio
      e recolocada no topo.
    - Se `musica_atual` não estiver na lista, ela é adicionada no topo para
      que a reprodução atual não seja perdida.
    - Duplicatas são preservadas, removendo apenas uma ocorrência da atual.
    """
    itens = list(lista)

    if musica_atual:
        if musica_atual in itens:
            itens.remove(musica_atual)

        random.shuffle(itens)
        return [musica_atual] + itens

    random.shuffle(itens)
    return itens
