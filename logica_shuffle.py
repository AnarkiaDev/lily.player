"""
Regras de embaralhamento da Lily.

A ideia é simples: a música que está tocando continua no topo da lista e
o restante é embaralhado. Assim o usuário não perde de vista o que está
ouvindo ao apertar "Embaralhar".

O helper também é usado pelo duplo clique na Biblioteca: a música clicada
é forçada para o topo e as demais músicas da playlist são embaralhadas.
Nenhuma música de fora da lista é adicionada.
"""

import random


def embaralhar_lista(
    lista: list[str],
    musica_atual: str | None = None,
) -> list[str]:
    """Embaralha a lista e, se a música atual pertencer a ela, a põe no topo.

    - A lista original não é modificada; uma nova lista é retornada.
    - Se `musica_atual` estiver na lista, uma ocorrência é retirada antes
      do sorteio e recolocada no topo.
    - Se `musica_atual` não estiver na lista, nada é adicionado: a lista
      apenas é embaralhada. Isso garante que o botão "Embaralhar" nunca
      insira na Fila uma música que não pertence a ela.
    - Duplicatas são preservadas, removendo apenas uma ocorrência da atual.
    """
    itens = list(lista)

    if musica_atual and musica_atual in itens:
        itens.remove(musica_atual)
        random.shuffle(itens)
        return [musica_atual] + itens

    random.shuffle(itens)
    return itens
