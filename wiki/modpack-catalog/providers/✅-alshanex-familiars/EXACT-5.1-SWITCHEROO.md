# Switcheroo no JAR de Alshanex’s Familiars 5.1

`alshanex_familiars:switcheroo` troca as posições do conjurador e de um familiar próprio. A evidência cobre aquisição, resolução do UUID, efeitos de cada chamada de teleporte e a magia inata do Familiar Spellbook. Os offsets são posições de instrução JVM dos métodos citados. [Ficha individual](spells/switcheroo.md) · [Inventário da versão 5.1](PUBLISHER-5.1-INVENTORY.md)

## Artefatos e reprodução

| Artefato | Bytes | SHA-1 | SHA-256 |
|---|---:|---|---|
| [Alshanex’s Familiars 5.1](https://www.curseforge.com/minecraft/mc-mods/alshanexs-familiars/files/9681347) | 27068800 | `063a3422929d55ff2d96f5a3b4822ef3d933ac8e` | `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2` |
| [Iron’s Spells 3.16.4](https://www.curseforge.com/minecraft/mc-mods/irons-spells-n-spellbooks/files/9702219) | 13900016 | `6a3758ab1861176cebe5fb0b3b536a0b3f678213` | `c4db1ace9dc8b7440e53186c1f481d967af23a936abbcca372f6317cd354f9fd` |
| [FamiliarsLib 2.1](https://www.curseforge.com/minecraft/mc-mods/familiarslib/files/9681334) | 817995 | `01bc16e87f101c609e00c62d232470eb6eea1443` | `473ea6eafbdaa70b56c323667d055d6960cea3336deadf15df8d47e71d6ae10d` |

Execute na raiz com Java 21 e os três publishers identificados acima. [Sonda](../../../../docs/qa/alshanex_51_switcheroo.py) · [Manifesto](EXACT-5.1-SWITCHEROO.json)

```bash
python3 docs/qa/alshanex_51_switcheroo.py \
  --alshanex alshanex.jar --irons irons.jar --familiarslib familiarslib.jar --verify
```

## Alcance e seleção

- `PetSpellRegistry.<clinit> @89–99` instancia `SwitcherooSpell` no holder `FAMILIAR_SWAP`. O construtor em 23–76 declara Ender, Uncommon, cap V, cooldown 5 s, poder base 10 com incremento 10, mana base 20 com incremento 5 e preparo 0. O cast é `INSTANT` e o total padrão de recasts é zero.
- `SwitcherooSpell.getDistance @2–17` combina `softCap(P × SPELL_POWER × ENDER_SPELL_POWER) × (10L × P)`, com `P = POWER_MULTIPLIER` e conversões nativas IEEE 754. `Utils.softCapFormula` devolve `x` até 1,5 e `2 − 0,25/(x−1)` acima desse valor. `SchoolType.getPowerFor` lê o atributo Ender ou usa 1 quando ausente. A distância chega ao helper após `f2i` em 11 e a inflação da caixa é 0,35. A tooltip formata o alcance com uma casa.
- `checkPreCastConditions @14` chama `Utils.preCastTargetHelper` e o Iron’s guarda o alvo como UUID em `TargetEntityCastData`. O raycast vai dos olhos ao ponto final, usa colisores de bloco, fluido `NONE` e ordena interseções de entidades elegíveis. O helper normaliza alguns alvos multipartes ou montarias com passageiro. O caminho `INSTANT` pula o pacote de sincronização de targeting. [Contrato compartilhado de mira](EXACT-5.1-MEGIDO.md)
- O filtro do Alshanex resolve a entidade no `ServerLevel` em 49–52, verifica `AbstractSpellCastingPet` em 59, consulta o summoner em 74 e compara UUIDs em 85–92. Em caso de classe ou dono inválido, pode exibir `not_your_familiar` ao jogador servidor. `AbstractSpellCastingPet.getSummoner @12` delega a resolução por cache e UUID a `OwnerHelper.getAndCacheOwner`. As sombras de Summon Shadows ficam fora da classe de alvo aceita. [Classe da sombra](EXACT-5.1-SUMMON-SHADOWS.md)

## Execução e liquidação

- `SwitcherooSpell.onCast @1` guarda a posição do conjurador. Em 51/60 resolve posição e entidade pelo UUID salvo. A comparação de classe e dono ocorre no pré-cast. Com as duas resoluções válidas, envia dois `TeleportParticlesPacket` em 91/110 e desmonta um conjurador passageiro em 114–121. O callback solicita o movimento do conjurador à posição lida do familiar em 128 e o do familiar à posição original do conjurador em 137. Os retornos são descartados em 131/140. As distâncias de queda são zeradas em 142/147 e o cast data é limpo em 152. O som final nativo é de teleporte de Enderman.
- `Utils.handleSpellTeleport` publica um `SpellTeleportEvent` em 26, verifica cancelamento em 33 e lê os destinos possivelmente alterados em 45/49/53 antes de `Entity.teleportTo @56`. Cada chamada tem seu próprio evento. Para contabilizar uma troca completa no servidor, é necessário observar o resultado dos dois deslocamentos.
- `AbstractSpell.getManaCost @1–28` calcula `trunc((20 + 5 × (L−1)) × MANA_MULTIPLIER)`. `getSpellCooldown @1–17` converte 5 s declarados a 100 ticks antes da modulação. `castSpell @55` emite `SpellOnCastEvent` e usa o custo resultante antes do callback em 150 quando a origem cobra mana. O host pode solicitar cooldown após o callback em 225. O callback `void` não fornece ao pagamento um resultado agregado dos eventos de teleporte.

## Estação e livro

- `allowCrafting` e `allowLooting` retornam falso. A tag `station_only_roll` inclui o ID. O contrato da estação reutiliza o recurso e as classes já verificadas em Ice Chamber pelos mesmos publishers. A elegibilidade no sorteio depende dos filtros nativos. [Rota da estação](EXACT-5.1-ICE-CHAMBER.md#rota-de-obtenção-e-reprodução)
- `ItemRegistry.<clinit> @368–379` registra `alshanex_familiars:familiar_spellbook`. O bootstrap em 371 liga `FamiliarSpellbook.<init>()V`. O construtor passa um holder de Switcheroo V e nove slots adicionais para `AbstractFamiliarSpellbookItem`. `UniqueSpellBook.<init>` soma o número de holders aos slots adicionais, totalizando dez. `initializeSpellContainer` acrescenta a magia inata quando o container novo é inicializado.
- A receita `data/alshanex_familiars/recipe/familiar_spellbook.json` usa `FMF/ISC/FMF`, com F a tag de trinkets de familiar, M Memory Fragment, I Mithril Ingot, S Diamond Spell Book e C Magic Cloth. Entrega um Familiar Spellbook. O slot Curios usa `data/curios/tags/item/spellbook.json`. `AbstractFamiliarSpellbookItem.getSpellbookAttributes` declara mana máxima +200 aditiva, redução de preparo +0,12 e poder +0,08, ambos multiplicados sobre os respectivos atributos base.

## Limites de integração

A comprovação é `STATIC_TECHNICAL_CATALOG_ONLY`. Enshrouded, RPG Skill Tree e Black Arcana devem tratar o cast como uma solicitação e verificar a conclusão física dos movimentos antes de atribuir Mastery para a troca. A aquisição por mira, dono e classe, o tempo de recarga, o débito inicial e os eventos por entidade são contratos separados. Identidade física do perfil instalado, proteções, colisões, sincronização e hooks mutadores ainda exigem validação. `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED` · `mutation=NO_MUTATION`.
