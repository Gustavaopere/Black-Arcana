# Classificação de fontes mágicas e elementais — Ars Hex Unity 5.0.4b

✅ **Sistema de tags de dano `ars_hex`** · `ars_hex` · `ars_hex-1.21.1-5.0.4b.jar` · SHA-1 `2354710ea312e2a6e0fbc3eb2dbafb8e06f10cf4` · Minecraft 1.21.1, NeoForge 21.1.250, Java 21.

Descrição técnica própria. [Manifesto de classes e dados](../EXACT-5.0.4b-N2-EVIDENCE.json) · [Reprodução e dependências](../README.md) · [Registros](../REGISTRIES.md). Classe de referência `com/alexthw/ars_hex/datagen/AHDamageTypeTagsProvider.class`, SHA-256 `642635993a6bb462a0f52cfb4773a0f7101b57aa7f4098af8b12579422a39043`. Offsets decimais de `javap -p -c` antes das transformações do modpack.

## Dados empacotados e gatilho

O gatilho é a composição de tags no carregamento dos dados pelo servidor. A classe de datagen sozinha não comprova os recursos. O [manifesto](../EXACT-5.0.4b-N2-EVIDENCE.json) identifica os nove JSON `data/<namespace>/tags/damage_type/<nome>.json` efetivamente distribuídos, além dos recursos dos hosts. A consulta ocorre quando um consumidor compara a fonte do ataque com a tag. A fonte, sua chave e o caster se mantêm.

| Tag de Iron’s em `irons_spellbooks` | IDs opcionais acrescentados | Tag de Sauce | ID opcional acrescentado |
| --- | --- | --- | --- |
| `fire_magic` | `ars_nouveau:flare`, `ars_elemental:hellfire` | `sauce:fire_damage` | `irons_spellbooks:fire_magic` |
| `ice_magic` | `ars_nouveau:frost` | `sauce:water_damage` | `irons_spellbooks:ice_magic` |
| `lightning_magic` | `ars_elemental:spark` | `sauce:air_damage` | `irons_spellbooks:lightning_magic` |
| `nature_magic` | `ars_nouveau:crush`, `ars_elemental:poison` | `sauce:earth_damage` | `irons_spellbooks:nature_magic` |

São IDs diretos com `required=false`. Por exemplo, a coluna Sauce não inclui a tag inteira de Iron’s. A nona definição, `c:is_magic`, inclui a referência `#neoforge:is_magic`. Iron’s também inclui suas tags de escola em `#neoforge:is_magic`. Os dois hosts Ars já declaram tipos nesse conjunto. Não somar duas vezes quando mais de uma rota classifica a mesma fonte. Um teste direto por `ResourceKey` como `ISSDamageTypes.FIRE_MAGIC` continua diferente de um teste por tag.

## Consumidores e efeitos

- `LodestoneDamageTypeTags.<clinit>` @0–5 usa `c:is_magic`. Essa classificação alimenta [Magic Proficiency](../perks/magic-proficiency.md) e seleciona a parcela de [Soul Ward](../perks/soul-ward.md). Malum já inclui diretamente `malum:voodoo`. A possibilidade de expor almas vem de outra tag, `#malum:can_soul_shatter`.
- Em Ars Elemental, `ArsNouveauRegistry.linkDamageResistances` @0–54 preenche `IElementalArmor.damageResistances` com as quatro tags Sauce. `IElementalArmor.doAbsorb` @0–46 exige mapa e `DamageSource.is`. `fillAbsorptions` @0–49 contabiliza a peça correspondente. `DamageEventHandler.elementalDamageReduction` de Sauce @34–271 calcula `P=floor(0,5 × leves + médias + 1,5 × pesadas)` para as correspondências. Os ramos específicos de quatro peças ainda testam a fonte e o portador. @910–955 com P positivo, sem bypass de encantamentos e dano original > 0,1, pede `max(0,1, danoAtual × (1 − P/10))`. O fator base de quatro peças médias é 0,6.
- `DamageEvents.preReductionDamageTweaking` @14–55 de Ars Elemental multiplica o dano corrente por 1,5 e remove Frozen quando a vítima tem Frozen e a fonte casa com `sauce:fire_damage`. @56–88 com Magic Fire e `sauce:earth_damage` multiplica por 0,85. O valor líquido depende dos outros listeners.

**Interoperabilidade e teste pendente.** N/A para preço de cast, área, alcance, cooldown, duração ou entidade criada pela tag. A seleção vem do ataque. Não há estado separado por jogador. Conferir composição após reload, alvo congelado, fonte opcional ausente, `DamageType` direto e tag no servidor. Transmutar a chave de dano e editar uma tag afetam conjuntos de consumidores diferentes.


**Escopo** — `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`. Black Arcana preserva um único processamento no servidor. RPG Skill Tree e Enshrouded não devem atribuir progressão, custo ou perigo a um callback sem confirmar sua origem e resultado. Manter a integração desativada se faltar o contrato.
