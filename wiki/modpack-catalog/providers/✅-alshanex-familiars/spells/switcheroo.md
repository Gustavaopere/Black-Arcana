# Switcheroo

**✅ Contrato técnico estático** · Alshanex’s Familiars 5.1 · `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR`

O guia do jogo descreve a troca de posição entre o conjurador e um familiar próprio sob a mira. A magia Ender `alshanex_familiars:switcheroo` é registrada em `PetSpellRegistry.FAMILIAR_SWAP` como `SwitcherooSpell`. [Auditoria do publisher 5.1](../EXACT-5.1-SWITCHEROO.md)

## Parâmetros e custos

| Campo | Contrato estático |
|---|---|
| Escola e nível | Ender, Uncommon, I–V no padrão declarado |
| Preparação | `INSTANT`, 0 ticks de base |
| Mana | `trunc((20 + 5 × (L−1)) × MANA_MULTIPLIER)`. Com multiplicador 1, custa 20/25/30/35/40 por nível, antes do evento de cast. |
| Cooldown | 5 s declarados, 100 ticks antes dos ajustes do Iron’s |
| Alcance da mira | 10/20/30/40/50 blocos com multiplicadores unitários. O alcance depende de poder genérico, poder Ender e configuração. |
| Alvo | Um familiar próprio resolvido via UUID, adquirido pela mira do conjurador |
| Dano e duração | Troca de posição pontual. O callback não cria projétil, dano ou efeito periódico. |

`getDistance` multiplica `softCap(getEntityPowerMultiplier(caster))` por `getSpellPower(L, null)`. O `POWER_MULTIPLIER` do Iron’s entra nas duas parcelas. O pré-cast trunca a distância para inteiro e usa inflação de 0,35 bloco na caixa de seleção de entidades. [Fórmula e raycast](../EXACT-5.1-SWITCHEROO.md#alcance-e-seleção)

## Alvo, dono e teleporte

`SwitcherooSpell.checkPreCastConditions` chama o helper de alvo do Iron’s. O host seleciona pela linha da mira com clipping de blocos e grava `TargetEntityCastData`. O Alshanex exige `AbstractSpellCastingPet`, dono resolvido e UUID do dono igual ao do conjurador. [Aquisição e autoria](../EXACT-5.1-SWITCHEROO.md#alcance-e-seleção)

`onCast` guarda a posição do conjurador, consulta o UUID salvo no nível do servidor e lê a posição atual do familiar. Com os dois resultados presentes, envia partículas, desmonta o conjurador se ele estiver como passageiro e chama `Utils.handleSpellTeleport` duas vezes. Cada chamada emite seu próprio `SpellTeleportEvent`, que pode cancelar ou mudar o destino. O callback descarta os dois retornos, zera as distâncias de queda e limpa o cast data nesse ramo. A conclusão de uma troca completa sob proteção depende dos dois movimentos. [Execução e liquidação](../EXACT-5.1-SWITCHEROO.md#execução-e-liquidação)

## Obtenção e integração

A magia declara `allowCrafting=false` e `allowLooting=false`. Seu ID consta em `station_only_roll`, com acesso sujeito aos filtros da estação. O Familiar Spellbook tem uma rota própria de crafting e fornece Switcheroo V no container inicial. O livro oferece um slot inato e nove adicionais. O atributo de poder do livro pode entrar na fórmula de alcance quando o equipamento estiver ativo. [Estação e livro](../EXACT-5.1-SWITCHEROO.md#estação-e-livro)

Iron’s e Alshanex mantêm a autoridade de custo, cooldown, alvo e movimento. Uma perk de alcance precisaria preservar a aquisição de alvo próprio e a ordem dos movimentos. Enshrouded e RPG Skill Tree podem distinguir cast processado, cada movimento permitido e troca concluída nas futuras integrações de Mastery. O contrato certificado é estático. `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`. [Selo 5.1](../EXACT-5.1-SWITCHEROO.json)

## Evidência histórica

O JAR instalado histórico `alshanex_familiars-1.21.1_v4.0.3.jar` confirmou identidade e descritores de `checkPreCastConditions(Level, int, LivingEntity, MagicData)`, `getDistance(int, LivingEntity)` e `onCast(Level, int, LivingEntity, CastSource, MagicData)`. A prova de comportamento desta ficha usa os publishers 5.1, 3.16.4 e 2.1. [ABI da 4.0.3](../EXACT-4.0.3-RITUAL-SCHEMA-SPELL-ABI-20261029.md) · [CI histórica](https://github.com/Gustavaopere/Black-Arcana/actions/runs/40933045252)
