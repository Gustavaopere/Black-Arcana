# Runed

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:armor/dmg_reduction/runed, codec apotheosis:damage_reduction. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/armor/dmg_reduction/runed.json, SHA-256 atual 0d43e5196eccf121288a4f42c27fd0d0a27427a6250fb80eea16578f2796b94b, histórico 0d43e5196eccf121288a4f42c27fd0d0a27427a6250fb80eea16578f2796b94b; JSON semanticamente igual. Magnitudes e parâmetros históricos mantidos. Definição stock: {"categories": ["apotheosis:helmet", "apotheosis:chestplate", "apotheosis:leggings", "apotheosis:boots"], "damage_type": "magic", "definition": {"affix_type": "ability", "exclusive_set": ["apotheosis:armor/dmg_reduction/blockading"], "weights": {"quality": 0.1, "weight": 25}}, "type": "apotheosis:damage_reduction", "values": {"apotheosis:common": {"max": 0.05, "min": 0.01}, "apotheosis:epic": {"max": 0.1, "min": 0.05}, "apotheosis:mythic": {"max": 0.15, "min": 0.05}, "apotheosis:rare": {"max": 0.1, "min": 0.05}, "apotheosis:uncommon": {"max": 0.05, "min": 0.01}}}.

MAGIC -> DamageSource.is(NeoForge Tags.DamageTypes.IS_MAGIC). Tag stock NeoForge inclui magic, indirect_magic, thorns, dragon_breath, poison/wither e compat forge:is_magic opcional; AA adiciona detonation/fire_damage/cold_damage; Apotheosis adiciona psychic. Não equivale à classificação de toda magia/spell de terceiros. Exclusão bilateral com Blockading na seleção.

Cadeia LOW LivingIncomingDamageEvent -> getAllSlots -> AffixInstance.onHurt -> DamageReductionAffix.onHurt -> setAmount. D*(1-r) se tipo e gates passam; BYPASSES_INVULNERABILITY e BYPASSES_ENCHANTMENTS retornam D; composição multiplicativa, sem clamp explícito de r. StepFunction default step 0.01; tabela histórica preservada. Não exige slot corporal real. Produtor de nível e Malice, filtros, persistência, callsites e hashes em [dossiê físico deste lote](../../../EVIDENCE-8.9.0-ARMOR-FLIGHT-REDUCTION-EFFECTS.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Não cria cast, fonte de dano, projétil, área ou custo próprio, salvo dano do consumidor instant_health invertido expressamente descrito. Pontos observáveis não constituem autorização de hooks. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência e QA física não testados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em caso de divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

Reduz dano marcado como mágico pelo NeoForge, não todo dano produzido por uma habilidade ou magia.

## Identidade e proveniência

- Provider `apotheosis`, registry dinâmico `apotheosis:affix`, entrada `apotheosis:armor/dmg_reduction/runed`, codec `apotheosis:damage_reduction`, tipo `ability`.
- JAR `Apotheosis-1.21.1-8.8.0.jar`, SHA-1 físico histórico `1e4837fcaf24fe73dba1082656736d872690b303` (não relido); Minecraft 1.21.1 / NeoForge **21.1.250** / Java 21 conforme modlist #001/#030. [runed.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/armor/dmg_reduction/runed.json), blob `3943e5beda26655f8dd27e061e61543b8e632798`.
- [Dossiê compartilhado](../../../ARMOR-DAMAGE-REDUCTION-AFFIXES-8.8.0.md) e [contrato comum de nível, raridade e geração](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md). A fonte pinada comprova a definição stock, não o datapack efetivo nem o binário instalado.

## Ativação, targeting e filtros

Afixo passivo na stack elegível: `apotheosis:helmet`, `apotheosis:chestplate`, `apotheosis:leggings`, `apotheosis:boots`. Todas as cinco raridades possuem valor. Peso base 25, qualidade 0,1; todos os tiers por definição comum; chance de seleção relativa ao pool, não chance de proc. Exclusividade: `apotheosis:armor/dmg_reduction/blockading`. Nível/raridade persistidos em componentes AFFIXES/RARITY; registry reload-aware e filtros de AffixHelper.getAffixesImpl. Não há cast, custo de mana/vida, cooldown, carga ou consumo de durabilidade próprio deste afixo.

Filtro: `DamageType.MAGIC` → `DamageSource.is(Tags.DamageTypes.IS_MAGIC)` (`#neoforge:is_magic`). A tag stock inclui magic, indirect_magic, thorns, dragon_breath, tags poison/wither e compat opcional forge:is_magic; Apotheosis acrescenta psychic; Apothic Attributes detonation, fire_damage e cold_damage. O afixo MagicalArrow pode marcar a instância da fonte como mágica antes de onDamage; não troca registry ID. Uma fonte de spell que não corresponda à tag não é reduzida. Exclusividade declarada com Blockading é simétrica na seleção do mesmo item, não imunidade a coexistência entre itens nem sanitização de stack adulterada.

Além do tipo, qualquer fonte com `#minecraft:bypasses_invulnerability` ou `#minecraft:bypasses_enchantments` passa sem redução deste afixo, mesmo se satisfizer o tipo. Não há teste de distância, owner atacante, direção ou probabilidade de ativação. O alvo é o LivingEntity que recebe o dano e possui a stack em getAllSlots(); o código não exige que a armadura esteja no slot corporal correspondente, pois valida categoria do item, não o slot real. Uma peça compatível segurada na mão pode participar da rota stock; não extrapolar para inventário, Curios ou APIs de terceiros sem prova.

## Potência e fórmula

r = StepFunction.get(nível da instância) para sua raridade; redução é uma fração do dano corrente do evento. Para dano D, se filtros passam, D' = D × (1−r); caso contrário D'=D. Cada afixo/gema elegível encadeia sua saída, não soma percentagens. Exemplo: D=20, r=0,10 → D'=18 antes de outras mitigações; dois fatores 0,10 → 16,2. A tabela usa a fórmula StepFunction 9.9.2 (passo default 0,01, float32), nível normal de geração [0,1), persistido [0,2]; L=2 pode extrapolar a faixa nominal. Não há clamp explícito de r em DamageReductionAffix.onHurt. Os valores abaixo são cálculos a partir do JSON, não execução do jogo.

| Raridade | Intervalo declarado | Passo | L=0 | L=0,5 | L=1 | L=2 |
|---|---:|---:|---:|---:|---:|---:|
| common | 1%–5% | 1% | 1% | 3% | 5% | 9% |
| uncommon | 1%–5% | 1% | 1% | 3% | 5% | 9% |
| rare | 5%–10% | 1% | 5% | 8% | 10% | 15% |
| epic | 5%–10% | 1% | 5% | 8% | 10% | 15% |
| mythic | 5%–15% | 1% | 5% | 10% | 15% | 25% |

## Cadeia causal e integração

[AdventureEvents.onDamage(LivingIncomingDamageEvent): void](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) (LOW) lê a fonte e o alvo, aplica primeiro a attachment DAMAGE_REDUCTIONS se presente; percorre getAllSlots, aplica gemas e então afixos por stack. [AffixInstance.onHurt(DamageSource,LivingEntity,float): float](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AffixInstance.java) delega a [DamageReductionAffix.onHurt(AffixInstance,DamageSource,LivingEntity,float): float](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/DamageReductionAffix.java); seu getTrueLevel(LootRarity,float): float resolve StepFunction. Falha de gate retorna Affix.onHurt, que mantém a entrada. O último valor vai a LivingIncomingDamageEvent.setAmount(float), antes de escudo/armadura/efeitos/encantamentos/absorção. O dano final aceito, a atribuição, tipo original, proteção, invulnerabilidade e demais consequências são do pipeline existente. Nenhuma entidade, projétil, AOE, duração de cast, alcance ou dano adicional é criado; não muda owner/registry ID da fonte. Dano de outros mods fora dessa rota não está coberto.

Pontos conceituais para perks/Mastery: alterar magnitude de redução, predicado de categoria ou compatibilidade mediante boundary futuro autorizado; respeitar ordem do evento e composição multiplicativa. Não duplicar cálculo, não substituir fonte, não presumir redução global por escola mágica ou exclusividade entre slots. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## Validação e limites

[Provas compartilhadas](../../../ARMOR-DAMAGE-REDUCTION-AFFIXES-8.8.0.md) fixam revisões, blobs, chamadas, tags e fonte do host. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; configuração/datapacks efetivos, binário físico e coexistência com demais mods NÃO VERIFICADOS. Contrato estático stock fechado; qualquer alteração física relevante exige diferencial dirigido, não nova auditoria genérica.
