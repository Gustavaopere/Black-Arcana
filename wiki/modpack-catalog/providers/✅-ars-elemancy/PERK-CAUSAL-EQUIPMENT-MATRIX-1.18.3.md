# Ars Elemancy 1.18.3 — matriz causal

Os [105 produtos](EQUIPMENT-CATALOG.md) pertencem a sete famílias. Escopo `STATIC_TECHNICAL_CATALOG_ONLY`. Os métodos abaixo permitem estudar parâmetros e seus consumidores. A integração mutadora permanece desativada.

| Mudança de interesse | Leitura e consumidor | Cuidado para uma integração futura |
| --- | --- | --- |
| Potência de um glifo | [Builder e mapas de escola](HOST-CONSUMERS.md) | Separar amplificação de parte, bônus de dano do bracelete e poder por atributo. O glifo decide como amplificação afeta alcance, dano ou duração. |
| Transmutação | [CompatUtils e SchoolFocusMixin](MIXIN.md) | Preservar resolver, custo, invocador e limites de cada variante. Um foco Curio secundário pode alterar o predicado. |
| Economia | [Foco](FOCI.md) e [armadura](ARMOR.md) | Primeiro foco sobre custo bruto com truncamento, desconto de armadura por peça com teto. A prévia não consome mana. |
| Efeitos ambientais e reação ao ataque | [Curios](CURIOS.md), [braceletes](BANGLES.md) | Alteração de atributo depende do slot. O ataque usa a fonte original. Efeitos solicitados antes do dano podem coexistir com vetos. |
| Resistência | [Dano recebido](HOST-CONSUMERS.md) | Separar defesa mágica da contagem ponderada de armaduras e dos gatilhos de quatro correspondências. |
| Progressão | [Mesa de perks](ARMOR.md) e [máquinas](ACQUISITION.md) | Ler tier persistido e reagente central. Os slots do Ars são nativos. Não premiar seleção de receita ou repetição do tick. |

[Comandos e evidências](EXACT-BINARY-EQUIPMENT-1.18.3.md) · [Autoridade](INTEGRATION-RULES.md). Para o teste físico, correlacionar caster e dono, alvo, preço antes e depois dos eventos, chave do modificador e dano aceito. Repetir com pilhas invertidas, logout, troca de dimensão e relog. Sem confirmação de contrato no servidor, manter `NO_MUTATION`.
