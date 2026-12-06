# Familiar Spellbook — Tome of Familiar Alignment

**✅ Contrato técnico estático — Alshanex 5.1 · STATIC_TECHNICAL_CATALOG_ONLY · SHA_EXACT_BINARY_BEHAVIOR.**

## 1. Identidade e proveniência

Equipamento de magia `alshanex_familiars:familiar_spellbook`, Minecraft 1.21.1 / NeoForge / Java 21, publisher CurseForge 1171602/9681347, `alshanex_familiars-1.21.1_v5.1.jar`, 27.068.800 bytes, SHA-1 `063a3422929d55ff2d96f5a3b4822ef3d933ac8e`, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`. A modlist declara a mesma versão/nome; igualdade física local não demonstrada. [Prova binária reaproveitada](../EXACT-5.1-SWITCHEROO.md#estação-e-livro) · [Selo](../EXACT-5.1-SWITCHEROO.json).

## 2. Ativação e condições

O registro em `ItemRegistry.<clinit> @368–379` usa factory JVM em 371 para `FamiliarSpellbook.<init>()V`. A tag stock `data/curios/tags/item/spellbook.json` inclui o ID. A classe é filha de `AbstractFamiliarSpellbookItem` da FamiliarsLib 2.1, que estende `UniqueSpellBook` do Iron’s 3.16.4. A efetivação/remoção dos modificadores ao equipar pertence ao host/Curios; o callback foi localizado pela auditoria remota: `FamiliarAttributesEventHandler.onCurioEquip/Unequip(CurioChangeEvent)V` exige `ServerPlayer`, verifica `getTo()` ou `getFrom()` contra `AbstractFamiliarSpellbookItem` e chama `FamiliarAttributesHelper.handleSpellbookEquipChange(ServerPlayer,Z)V` com true/false @31–32.

O construtor usa holder de Switcheroo V e nove slots adicionais. `UniqueSpellBook.initializeSpellContainer(ItemStack)V` só cria e grava o container se ainda não existir; o ramo que já possui container pula a inicialização (@6–9, 13–18, 32–49). O lambda vinculado adiciona a magia e nível com flag verdadeira (@2–10). Não se presume que a reinicialização substitua dados de uma stack existente.

## 3. Efeitos

O equipamento fornece acesso inato ao Switcheroo V e declara modificadores de mana máxima, redução de preparação e poder geral. O cast efetivo, filtros, mana e cooldown continuam no contrato [Switcheroo](../spells/switcheroo.md); o livro não é um cast adicional. O desenvolvedor também descreve na [wiki de itens](https://wiki.pixeldreamstudios.net/mods/alshanex-familiars/items#spellbooks) uma transferência proporcional de bônus mágicos do dono aos familiares invocados, incluindo atributos escolares. A prova binária posterior fechou a fórmula, os produtores e os consumidores dessa transferência. [Âncoras SHA-exatas](../EXACT-5.1-EQUIPMENT-CONSUMERS.md#familiar-spellbook).

## 4. Parâmetros, aquisição e targeting

| Campo | Contrato estático verificado |
|---|---|
| Slots | 1 inato + 9 adicionais = 10 |
| Mana máxima | +200, `ADD_VALUE` |
| Redução de preparação | +0,12, `ADD_MULTIPLIED_BASE` |
| Poder geral | +0,08, `ADD_MULTIPLIED_BASE` |
| Receita shaped | `FMF/ISC/FMF`: F = tag `alshanex_familiars:familiar_trinkets` (4), M = `alshanex_familiars:memory_fragment` (2), I = Mithril Ingot (1), S = Diamond Spell Book (1), C = Magic Cloth (1); os três últimos de Iron's |
| Saída | 1 livro, receita `data/alshanex_familiars/recipe/familiar_spellbook.json` |
| Custo de cast/alvo/dano/AOE | N/A para o modificador de equipamento; para o cast inato, ver Switcheroo. Transferência automática por atributos de dono e roster, sem custo de mana próprio ou raio de mira. |

Para cada atributo compartilhável, sejam V o valor efetivo do dono, B o valor base e N o número de pets resolvidos no ServerLevel do dono, fora de casa. A FamiliarsLib calcula Q = roundJava(100 × (V − B)/2)/100 e, se Q > 0 e N > 0, S = roundJava(100 × Q/N)/100. Aplica S com operação ADD_VALUE transitória ao atributo existente no pet. Exemplo: V=1,40, B=1,00, N=3 → Q=0,20 e S=0,07 (em unidades de atributo). Arredonda duas vezes, portanto a soma pode exceder Q ligeiramente. Não há cap adicional nessa rotina; o atributo do próprio livro pode participar de V. Mapa: SPELL_POWER, SPELL_RESIST e holders não nulos de poder/resistência de cada SchoolType presente no registry. N não é o total armazenado nem todos os UUIDs do roster: resolve a entidade e exclui getIsInHouse=true, sem teste explícito de isAlive/dono nessa função. Sem raio geométrico adicional. O applyAttributes individual verifica summoner ServerPlayer, Curio e N não vazio, mas não testa pertencimento do pet recebido à lista. Recálculo coletivo itera a lista.

## 5. Grafo técnico e consumidores

| Classe / método | Localizador e evidência |
|---|---|
| `net.alshanex.alshanex_familiars.item.curios.FamiliarSpellbook.<init>()V` | @1, 11–24: holder de Switcheroo, nível 5, 9 slots adicionais, chamada à base; class SHA-256 `9544ca914f9aa49f9000e07c9305e7051d7724cebf6d2dd85e773777556276c0` |
| `net.alshanex.familiarslib.item.AbstractFamiliarSpellbookItem.<init>([Lio/redspace/ironsspellbooks/api/registry/SpellDataRegistryHolder;I)V` | @3, 8, 11: base, leitura de atributos e `withSpellbookAttributes` |
| `getSpellbookAttributes()[Lio/redspace/ironsspellbooks/item/weapons/AttributeContainer;` | @10–16, 29–35, 48–54: IDs, magnitudes e operações listados acima |
| `io.redspace.ironsspellbooks.item.UniqueSpellBook.<init>([Lio/redspace/ironsspellbooks/api/registry/SpellDataRegistryHolder;ILnet/minecraft/world/item/Item$Properties;)V` | @2–6: comprimento + adicionais; `SpellBook.getMaxSpellSlots()I` lê o campo |
| `UniqueSpellBook.initializeSpellContainer(Lnet/minecraft/world/item/ItemStack;)V` | @6–49: criação condicional, lambda e gravação no container |

As assinaturas, offsets e hashes provêm do selo Switcheroo 5.1. A nova prova identifica `net.alshanex.familiarslib.util.familiars.FamiliarAttributesHelper` como consumidor dos callbacks de equipamento, e `CurioUtils.lambda$isWearingFamiliarSpellbook$2(ItemStack)Z` verifica a classe do item. `applySharedAttributeModifiers(AbstractSpellCastingPet,ServerPlayer,int)V` @61–145 lê/calcula; @151–189 remove ID e adiciona modificador transitório. `getSummonedFamiliars(ServerPlayer)List` @31–105 resolve roster e filtra casa. `CurioUtils.isWearingFamiliarSpellbook(LivingEntity)Z` resolve inventário Curios e findCurios por classe, não exclusivamente pelo ID Alshanex. `buildSharedAttributesMap()Map` declara os IDs `familiarslib:shared_spell_power`, `shared_spell_resist`, `shared_<schoolpath>_spell_power` e `shared_<schoolpath>_magic_resist` sob mesmo namespace. O Iron's consome poder geral/escolar no getSpellPower e resistência geral/escolar no DamageSources.applyDamage; ver [contrato de consumíveis](../EXACT-5.1-RITUAL-ALTAR.md#magic-power-e-magic-resist).

## 6. Autoria, estado e persistência

O equipamento pertence ao jogador; o cast inato mantém a autoria do conjurador e o UUID do familiar alvo. A inicialização usa o container da stack, não cria uma segunda magia ou segundo caster. A escrita usa addTransientModifier; não é um aumento permanente de consumível. CurioChangeEvent chama recálculo ao equipar e removeAll ao retirar. PlayerTickEvent.Pre verifica ServerPlayer e tickCount % 20 == 0; pet.tick @909–952 verifica summoner, tickCount % 10 == 0 e saúde > 0, então aplica ou remove conforme equipamento. FamiliarManager.summonFamiliar @191, summonSpecificFamiliarAtPosition @204, FamiliarEggHatching.hatchNew @254 e hatch @265 chamam handleFamiliarSummoned; desummonFamiliar/desummonSpecificFamiliar @131 e AbstractSpellCastingPet.onRemovedFromLevel @33 chamam handleFamiliarDismissed, que remove do pet e recalcula o restante quando equipado. Se Q <= 0 ou o dono não possui o atributo, applySharedAttributeModifiers pula antes de remover o modificador anterior; um bônus previamente aplicado pode permanecer até limpeza explícita. N vazio retorna sem aplicação. Modificadores não se somam por múltiplos recálculos para o mesmo ID; o ciclo em troca de dimensão/relog e ordenação de múltiplos eventos de Curios continuam QA física, sem garantia de sincronização externa.

## 7. Interoperabilidade

Parâmetros observáveis para perks: modificadores do equipamento, capacidade do container e nível inato. O book não autoriza somar duas vezes o poder na fórmula de Switcheroo. A transferência de atributos para familiars pode afetar dano, cura, resistências e escala de outras magias; preservar distinção entre atributo do dono, do familiar e poder do cast. Não mutar nem premiar Mastery por equipar/inicializar o livro. Hooks seguros não comprovados.

## 8. Validação e pendências

Reutilizar `python3 docs/qa/alshanex_51_switcheroo.py --alshanex alshanex.jar --irons irons.jar --familiarslib familiarslib.jar --verify` com os três publishers e hashes fixados no [dossiê](../EXACT-5.1-SWITCHEROO.md). A prova existente cobre o registro, receita, slot, inicialização, atributos declarados e cast inato. A transferência, targeting e lifecycle estático foram comprovados no replay adicional [run 47588758355, job 145889922915](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588758355/job/145889922915), success no HEAD `7f2337aaf5a55e6b9e4fc6e0f1445d08d73efa1c`. [Dossiê dos consumidores](../EXACT-5.1-EQUIPMENT-CONSUMERS.md). Replay remoto dos três publishers confirmado em [job 145889137370](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588515021/job/145889137370), success, HEAD `1a67f478e6a4ef80e1c3e7419c2a617807322e67`; [âncoras dos callbacks](../EXACT-5.1-EQUIPMENT-DISCOVERY.json). Não houve replay local. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`. Contrato individual estático concluído; a identidade física local, a integração mutadora e o QA físico permanecem não demonstrados. Não implica universo fechado.
