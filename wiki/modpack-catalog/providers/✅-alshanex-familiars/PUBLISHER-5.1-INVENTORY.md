# Inventário publisher 5.1 de Alshanex’s Familiars

**26 identidades neste recorte** · **7 magias próprias e 19 receitas de altar** · **26/26 contratos estáticos na 5.1 · 7/7 magias · 19/19 receitas · 100% no recorte stock**

O recorte usa o JAR publisher 1171602/9681347, SHA-1 `063a3422929d55ff2d96f5a3b4822ef3d933ac8e`, na versão declarada pela modlist. A cópia instalada segue com identidade física pendente. O escopo global do provider continua em aberto. [Auditoria e hashes](EXACT-5.1-FIRE-FIST.md) · [Índice geral do mod](INDEX.md)

O registry inicializa sete classes de magia e mantém o conjunto de IDs observado na 4.0.3. As sete classes e o registry têm os mesmos bytes nessa comparação. O status das fichas depende também dos consumidores. A execução pelo familiar usa a identidade da magia que ele invoca.

- [`alshanex_familiars:end_mayhem`](spells/end-mayhem.md)
- [`alshanex_familiars:fire_fist`](spells/fire-fist.md)
- [`alshanex_familiars:ice_age`](spells/ice-age.md)
- [`alshanex_familiars:ice_chamber`](spells/ice-chamber.md)
- [`alshanex_familiars:megido`](spells/megido.md)
- [`alshanex_familiars:summon_shadows`](spells/summon-shadows.md)
- [`alshanex_familiars:switcheroo`](spells/switcheroo.md)

## Receitas declaradas

Há 19 recursos JSON do tipo `alshanex_familiars:ritual_recipe`. As 11 receitas da 4.0.3 preservam seus caminhos e oito caminhos foram adicionados. Seis receitas antigas com nome `*_shard` agora usam ovo de Sniffer no centro, movem Familiar Soul para a posição listada como segundo periférico no recurso e entregam um ovo de familiar tipado. Os quatro aprimoramentos e Truth Mirror preservam o JSON. A auditoria do altar manual 5.1 verificou duração, débito e preservação dos componentes. [Contrato comum do altar](EXACT-5.1-RITUAL-ALTAR.md)

| Receita em `alshanex_familiars:ritual_recipes/` | Central | Saída declarada e tipo do familiar quando presente | Comparação com 4.0.3 |
|---|---|---|---|
| [`archmage_shard`](rituals/archmage-shard.md) | `minecraft:sniffer_egg` | `familiarslib:familiar_egg` · `alshanex_familiars:archmage_pet` | Centro, um periférico e saída alterados |
| [`dragon_warrior_shard`](rituals/dragon-warrior-shard.md) | `minecraft:sniffer_egg` | `familiarslib:familiar_egg` · `alshanex_familiars:dragon_warrior_pet` | Novo |
| [`druid_shard`](rituals/druid-shard.md) | `minecraft:sniffer_egg` | `familiarslib:familiar_egg` · `alshanex_familiars:druid_pet` | Centro, um periférico e saída alterados |
| [`duplicate_identity_vessel`](rituals/duplicate-identity-vessel.md) | `familiarslib:identity_vessel` | `familiarslib:identity_vessel` | Novo |
| [`familiar_egg`](rituals/familiar-egg.md) | `minecraft:sniffer_egg` | `familiarslib:familiar_egg` | Novo |
| [`frostling_shard`](rituals/frostling-shard.md) | `minecraft:sniffer_egg` | `familiarslib:familiar_egg` · `alshanex_familiars:frostling_pet` | Centro, um periférico e saída alterados |
| [`hunter_shard`](rituals/hunter-shard.md) | `minecraft:sniffer_egg` | `familiarslib:familiar_egg` · `alshanex_familiars:hunter_pet` | Centro, um periférico e saída alterados |
| [`identity_vessel`](rituals/identity-vessel.md) | `alshanex_familiars:pet_soul` | `familiarslib:identity_vessel` | Novo |
| [`lightning_mage_shard`](rituals/lightning-mage-shard.md) | `minecraft:sniffer_egg` | `familiarslib:familiar_egg` · `alshanex_familiars:mage_pet` | Centro, um periférico e saída alterados |
| [`magic_power_tier_2`](rituals/magic-power-tier-2.md) | `alshanex_familiars:magic_power_tier_1` | `alshanex_familiars:magic_power_tier_2` | Mesmo JSON |
| [`magic_power_tier_3`](rituals/magic-power-tier-3.md) | `alshanex_familiars:magic_power_tier_2` | `alshanex_familiars:magic_power_tier_3` | Mesmo JSON |
| [`magic_resist_tier_2`](rituals/magic-resist-tier-2.md) | `alshanex_familiars:magic_resist_tier_1` | `alshanex_familiars:magic_resist_tier_2` | Mesmo JSON |
| [`magic_resist_tier_3`](rituals/magic-resist-tier-3.md) | `alshanex_familiars:magic_resist_tier_2` | `alshanex_familiars:magic_resist_tier_3` | Mesmo JSON |
| [`necromancer_shard`](rituals/necromancer-shard.md) | `minecraft:sniffer_egg` | `familiarslib:familiar_egg` · `alshanex_familiars:necromancer_pet` | Novo |
| [`scorcher_shard`](rituals/scorcher-shard.md) | `minecraft:sniffer_egg` | `familiarslib:familiar_egg` · `alshanex_familiars:scorcher_pet` | Novo |
| [`scroll_reroll_station`](rituals/scroll-reroll-station.md) | `irons_spellbooks:pedestal` | `alshanex_familiars:scroll_reroll_station` | Novo |
| [`sculpture_workstation`](rituals/sculpture-workstation.md) | `minecraft:lectern` | `alshanex_familiars:sculpture_station` | Novo |
| [`summoner_shard`](rituals/summoner-shard.md) | `minecraft:sniffer_egg` | `familiarslib:familiar_egg` · `alshanex_familiars:summoner_pet` | Centro, um periférico e saída alterados |
| [`truth_mirror`](rituals/truth-mirror.md) | `irons_spellbooks:visibility_ring` | `alshanex_familiars:truth_mirror` | Mesmo JSON |

`duplicate_identity_vessel` e `identity_vessel` são dois IDs de receita com o mesmo ID da saída. As receitas tipadas de ovo também compartilham um item de saída. O recorte de 26 usa IDs de registro e de receita, com a classificação semântica das novas famílias ainda em revisão.

A 5.1 também contém recursos de shrinking, brewing, smithing e crafting. IA, compêndio, armazenamento e passivas de familiares exigem inventário próprio antes de qualquer fechamento integral.

A passiva de sobrevivência do Familiologist tem ficha estática no índice de sistemas, com duração, Cracked Hourglass e persistência. O total de 26 deste inventário corresponde aos registros de magia e às receitas de altar. [Sobrevivência do familiar](systems/familiologist-familiar-survival.md)

## Ampliação do universo — revisão 05/12/2026

As duas identidades de equipamento já comprovadas pelos selos de Switcheroo e sobrevivência passam a ter fichas próprias, ainda parciais: [Cracked Hourglass](items/cracked-hourglass.md) e [Familiar Spellbook](items/familiar-spellbook.md). São equipamentos com parâmetros próprios relevantes para perks, não magias adicionais. O catálogo observado passa de 27 para 29 fichas, conservando 27 certificados; o recorte stock de 26 permanece inalterado. A transferência de atributos aos familiares e o bônus próprio de cooldown são lacunas materiais. O universo integral não está fechado.

O [inventário binário 5.1](EXACT-5.1-DISCOVERY-ROSTER.md) confirma a superfície independente de automação. [Ritual Automator](systems/ritual-automator.md) individualiza os métodos de coleta e limpeza; rotas restantes abertas. Agora são 27 certificados / 30 observados, sem mudança no recorte de 26 magias/receitas.

A segunda rodada de inspeção dos publishers (run 47588758355) fecha a transferência do Familiar Spellbook e amplia os contratos de Cracked Hourglass e Ritual Automator; detecta passiva independente [Familiologist Attribute Sharing](systems/familiologist-attribute-sharing.md). [Prova](EXACT-5.1-EQUIPMENT-CONSUMERS.md). Recorte anterior 27/30; novo 28/31 certificados, três parciais; universo integral aberto e 26 magias/receitas sem mudança.

A prova 47588758355 também confirma a transformação de Druid por PoisonVial; [ficha parcial](items/poison-vial.md) é uma ação independente, não uma nova magia. Recorte 28/31 → 28/32, mantendo os 28 certificados. Próxima descoberta causal reutiliza o replay dos mesmos publishers para factories, Curios, atributos preferidos, Poison Vial, host de cooldown e automação.

## Progresso por versão

| Contratos estáticos do recorte | Fichas | Progresso |
|---|---:|---|
| Publisher 5.1 | 26/26 | `████████████████████ 100,0%` |
| Magias do publisher 5.1 | 7/7 | `████████████████████ 100,0%` |
| Receitas do publisher 5.1 | 19/19 | `████████████████████ 100,0%` |
| Histórico 4.0.3 | 12/18 | `█████████████░░░░░░░ 66,7%` |

- **Publisher 5.1.** As sete magias registradas e as 19 receitas stock têm contrato estático no stack 5.1. As receitas cobrem nove ovos tipados, o Familiar Egg genérico, a criação e a duplicação de Identity Vessel, quatro consumíveis, duas estações e o Truth Mirror. O escopo deste fechamento é o recorte de registros e receitas listado acima. [Auditoria de End Mayhem](EXACT-5.1-END-MAYHEM.md) · [Auditoria de Fire Fist](EXACT-5.1-FIRE-FIST.md) · [Auditoria de Ice Age](EXACT-5.1-ICE-AGE.md) · [Auditoria de Ice Chamber](EXACT-5.1-ICE-CHAMBER.md) · [Auditoria de Megido](EXACT-5.1-MEGIDO.md) · [Auditoria de Summon Shadows](EXACT-5.1-SUMMON-SHADOWS.md) · [Auditoria de Switcheroo](EXACT-5.1-SWITCHEROO.md) · [Auditoria do altar](EXACT-5.1-RITUAL-ALTAR.md)
- **4.0.3 histórica.** 12/18, incluindo 11 rituais e End Mayhem. As evidências históricas preservam suas versões e hashes. O índice agregado conta cada ficha uma vez, mesmo com auditoria nas duas versões.
- **Hooks mutadores e QA física.** Pendentes nos dois recortes. [Selo de End Mayhem](EXACT-5.1-END-MAYHEM.json) · [Selo de Fire Fist](EXACT-5.1-FIRE-FIST.json) · [Selo de Ice Age](EXACT-5.1-ICE-AGE.json) · [Selo de Ice Chamber](EXACT-5.1-ICE-CHAMBER.json) · [Selo de Megido](EXACT-5.1-MEGIDO.json) · [Selo de Summon Shadows](EXACT-5.1-SUMMON-SHADOWS.json) · [Selo de Switcheroo](EXACT-5.1-SWITCHEROO.json) · [Selo do altar e dos consumidores](EXACT-5.1-RITUAL-ALTAR.json)

## Ampliação comprovada — 06/12/2026

A [sonda SHA-exata](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47685863463/job/146197109098) localizou duas identidades independentes adicionais: [Crystal Berry](items/crystal-berry.md) e [passiva de invisibilidade do invocador do Illusionist](systems/illusionist-owner-invisibility.md). Ambas parciais. O recorte observado sobe de 70 para 72 fichas, 57 certificadas na branch; não altera os 26 registros de magia/altar nem fecha universo integral. O inventário de classes aponta ApplyBonemealGoal, CustomBreedGoal, DecoyGoal, ProtectiveSwapGoal e UndeadChaosGoal; a relevância e o fechamento de cada ação aguardam replay delimitado, sem contagem arbitrária de classes como objetos.

## Ampliação comprovada — 07/12/2026

[Replay 47897813014/job 146905013251](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47897813014/job/146905013251) registra 13 IDs de shard legado distintos dos recursos de receita e prova Hunter Watcher como goal independente. As 13 fichas aguardam prova do consumidor 5.1; Hunter Watcher certificado. Recorte observado 94/112, antes 93/98. Ingredientes Life Gem, Rusty Helmet, Spider Fang e Familiar Tome não recebem ficha independente só por registro: falta prova de ação própria além de componente. Universo permanece aberto.

## Continuidade e triagem de IDs — 07/12/2026

[Replay 47916229905/job 146966757200](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47916229905/job/146966757200) provou os 13 shards legados e os atributos do Decoy; 108/112 certificados. O mesmo replay delimita a cadeia de Cleric Support, incluindo ausência de consumidor nativo do selector separado no stack pinado: 109/112 contratos no recorte observado. Sem fechamento integral.

Reconciliação de componentes com ItemRegistry.<clinit>:
- life_gem @402, LifeGem (classe SHA-256 `182dea25bfdc5165388019a43a91b5bd29a8d149896c49aafe9e71845bf3deb7`); rusty_helmet @419, RustyHelmet (`a0f74ba851b67d7bf45199f08980dec83df75452184ebca61c3efadc4bbe730e`). Ambos estendem Item diretamente, só têm construtor pilha 16 (corpo `4a3da43d9b857f3e7a828b9de6fba34c15fcd4ec3149dc7ec154a3215dcb4229`) e tooltip "Unusable" (corpo `5e114c3c46cabc095a93bf481855e5a0917a8d961cd1cca36c31366376b9aba3`). Receitas stock health_consumable_conversion.json (`b13638c38fd452bdea00a3b8a7c6e58c6249b90746645144396eae43189a13e9`) converte Life Gem em Life Fruit Tier 2; shrinking/armor_consumable_conversion.json (`159016cc3fae23cff765075c05dce6d3f930d811d73dd38e40e2c7e8420c358f`) converte Rusty Helmet em Armor Plate Tier 3. Não contar efeitos de saída novamente como ação própria dos ingredientes.
- familiar_tome @15 factory lambda$static$0 (`e74695fe6beb7ac094b8d8d52a73fe38b3cdb5562af0b836ed7b782419aed157`) cria Item vanilla, pilha 1, UNCOMMON; spider_fang @487 factory lambda$static$21 (`132e2f1267ff184e736a43a015a0ff4d5aa4f75999b5b0f512a1c4d0aea32533`) cria Item vanilla, pilha 64, COMMON. Spider Fang é entrada da receita alchemist_cauldron/poison_vial.json (`9016264ee58fef2e22392cfb0a49b1a84fcb11e74ddd6fa4f49e5b6375d64dd4`). Não atribuir magia aos itens por seu ID.
- pet_archmage_statue_model, pet_beastmaster_statue_model, pet_druid_statue_model, pet_cleric_statue_model e ritual_core são BlockItem wrappers (factories $24–$28), não cinco magias. Ainda verificar classes dos blocos para ações independentes. familiar_sculpture e familiar_guide têm classes próprias ainda não delimitadas; não presumir exclusão.
- Próximo replay delimitado: factories/consumidores dos blocos, escultura e guia; eventual uso externo dos ingredientes; resolução exata de MobEffectInstance/LivingEntity/MobEffect no motor para Evasion, Echoing Strikes e Mage Charged Support. Não reabrir certificados válidos. NO_MUTATION.

## Sonda delimitada para as últimas lacunas (não é certificado)

A modlist #001 identifica NeoForge 21.1.250, Minecraft 1.21.1; o build de Black Arcana usa 21.1.248 por padrão, portanto não é automaticamente prova da semântica de 250. O workflow existente `alshanex-51-switcheroo.yml` recebe um job isolado read-only: resolve `createMinecraftArtifacts -Pneo_version=21.1.250` com ModDevGradle 2.0.144 e extrai hashes e âncoras de LivingEntity, MobEffectInstance, MobEffect, AttributeInstance e Projectile usando os parsers existentes. Não altera o build, runtime ou gates anteriores. O resultado será artefato dev gerado da versão declarada, não identidade da instalação física. Sem resultado de execução ou análise dos corpos, nenhuma promoção dos três contratos. O replay publisher também amplia as referências dos ingredientes e as classes de estátuas, escultura, guia e registries restantes para delimitar o universo. A prova ainda precisa ser lida; não contar classes como objetos.

## Triagem final em andamento — replay 47962920814

Guia: FamiliarGuideItem abre GUI cliente e entrega inicial ao login via attachment booleano serializado, copyOnDeath. Sem ação mágica própria demonstrada. Quatro estátuas são pedestais de troca de uma unidade, com proteção contra destruição; infraestrutura do ritual, não novas magias. SculptureBlock/Filler e FamiliarSculptureItem têm geometria/colocação e SculptureData; a operação já tem ficha, mas resta confirmar limites do consumidor de geometria antes de encerrar o universo. BlockRegistry: 11 IDs (quatro statues, ritual_core, ritual_automator, ice_surface_block, sculpture_station, sculpture, sculpture_filler, scroll_reroll_station). EffectRegistry: end_mayhem; DataComponentRegistry: sculpture; attachment: received_guide. Não alterar denominador por ausência de prova de ação independente. [Replay publisher aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47962920814/job/147129597406).
