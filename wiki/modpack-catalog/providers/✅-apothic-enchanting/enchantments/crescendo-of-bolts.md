# Crescendo of Bolts

**Dossiê técnico estático — 11/12/2026.** `technical_perk_dossier: 1`; taxonomia `enchantment`; escopo **N2 de identidade e mecânica delimitadas abaixo**. Mutação por perk `NOT_VERIFIED / CONDITIONED`; QA físico `NOT_TESTED`. **+0 spells e +0 novas identidades**: detalha encantamento já pertencente ao inventário do provider.

## Identidade, versão e dados padrão

Provider **Apothic Enchanting**, `mod_id=apothic_enchanting`; registry **`apothic_enchanting:crescendo_of_bolts`**, nome de exibição separado do ID. JAR **`ApothicEnchanting-1.21.1-1.6.2.jar`**, versão 1.6.2/MC 1.21.1/NeoForge; inventário histórico e publicação com SHA-1 **`2623af251d3ddeae1d8e710afa76afe753834bab`**, SHA-256 **`652406bc2e4c2d8488c93d35d38202390897e0ec6b4bc60b4813ce2fb6ad69f6`**, 5.415.666 bytes, CurseForge **1063926/8797650**. Source oficial **`Shadows-of-Fire/Apothic-Enchanting@00fbcf00a2f42701645daf8906e54f67ec65a5dc`**. Registro/chave em `dev.shadowsoffire.apothic_enchanting.Ench.Enchantments`; efeito **`apothic_enchanting:crescendo`**. [Chaves][keys], [recurso exato][resource].

O recurso `data/apothic_enchanting/enchantment/crescendo_of_bolts.json` tem SHA-256 **`a4600739272154e67f9cac3f08a950affe7e1d6348e706dfebb68ece6764a9c4`** e bytes iguais entre o JAR consultado e o resource gerado do pin. As âncoras de bytecode abaixo foram conferidas no JAR; não equivalem a executar o modpack ou provar reprodutibilidade integral do build. [Escopo comum](../EXACT-1.6.2-N2-SCOPE.md) · [manifesto de evidência](../EXACT-1.6.2-N2-EVIDENCE.json). Prosa é factual/parafraseada; não importa código, assets ou traduções upstream.

| Campo do JSON padrão | Valor |
|---|---|
| Nível máximo / peso | 5 / 1 |
| Custo mínimo de seleção no nível L | 55+30×(L−1) |
| Custo máximo de seleção | 200+0×(L−1) |
| Anvil cost | 10 |
| Itens suportados / slots declarados | `#minecraft:enchantable/crossbow` / `hand` |

Esses custos são metadados de enchanting/anvil, **não mana, dano, cooldown ou débito por proc**. Tags/JSONs e limites efetivos carregados podem mudar por datapack/config; nível máximo padrão não prova um cap universal dos comandos/modifiers. O resource do provider inclui este ID em `minecraft:non_treasure`; isso não garante uma rota Survival nem a rolagem final de um item. [Dados][resource], [tag][non-treasure].

## Carregar, guardar cargas e atirar

`mixin.CrossbowItemMixin` injeta em CrossbowItem: **tryLoadProjectiles RETURN** só chama prepare após retorno true e no servidor; **use RETURN ordinal 0** restaura próxima carga em ServerLevel; **createProjectile RETURN** marca flechas conforme estado. São três fases do host, não cast/cooldown Black Arcana. [Mixin][mixin].

`enchantments.CrescendoHooks#prepareCrescendoShots(LivingEntity,ItemStack)` exige component CRESCENDO; percorre encantamentos do crossbow e processa conditional value effects via modifyItemFilteredCount, initial float 0. Usa **intValue (truncamento)**; se resultado b>0 grava b em `apothic_enchanting:crescendo_shots` e guarda o valor ChargedProjectiles original em `apothic_enchanting:crescendo_projectiles`. Não é uma nova consulta ao inventário para cada recarga extra. O dado padrão soma **L**: b=L, então **L disparos/lotes extras além do inicial** — 2..6 acionamentos nominais por carga nos níveis 1..5, não necessariamente 2..6 entidades de projétil com Multishot. [Helpers][hooks], [dados][resource].

`reloadFromCrescendoCharge(ServerLevel,ItemStack)` lê shots ou 0; se>0 põe os projectiles guardados em DataComponents.CHARGED_PROJECTILES. Se shots==1 remove **ambos** components custom; senão decrementa 1. Não verifica source/ammo atual, presença de enchant novamente ou retorno de tiro aceito nesse helper; o local de injeção no use define sua fase. Não acrescenta mana, espera de reload ou cooldown próprios; animação, desgaste e tiro efetivo pertencem ao host. [Recarga][hooks].

`markGeneratedArrows(Projectile,ItemStack)` só testa **presença** de CRESCENDO_SHOTS e `arrow instanceof AbstractArrow`, então pickup=CREATIVE_ONLY. Não distingue semanticamente tiro original/extra. Como o último lote é restaurado **antes de apagar os components**, esse lote pode ser criado depois sem esta marca; o lote inicial foi criado com o estado presente. Não prometer que todo projétil adicional é irrecuperável; recuperar itens depende também da arma/host/tipo de projectile. Firework/outro Projectile não-AbstractArrow não recebe essa marca por este método. [Marcação][hooks].

## Dados persistentes e compatibilidade opcional

`Ench.Components`: CRESCENDO_PROJECTILES usa ChargedProjectiles.CODEC/STREAM_CODEC e cacheEncoding; CRESCENDO_SHOTS é persistente com Codec.intRange(1,1024) e sync VAR_INT. **1024 é limite do codec persistente**, não clamp explícito do setter/MutableFloat no helper. Dados padrão L 1..5 ficam dentro desse intervalo. Não há cleanup local se uma arma já contendo charges perder o enchant; reload consome o estado guardado sem retestar component de enchant. Save/load/morte/troca de item continuam QA. [Components][components].

Compat opcional `mixin.SpellCrossbowMixin`, @Pseudo, alvo `com.hollingsworth.arsnouveau.common.items.SpellCrossbow`: injeta no RETURN do tryLoadProjectiles com **guarda servidor mas sem verificar o booleano de retorno**, e em getArrow RETURN com require 0 chama a marcação. Não certifica que a implementação Ars instalada tenha assinatura/ordem iguais, nem que preparar Crescendo em um retorno false resulte em carga válida. Herança do use/compat completo deve ser validado contra o host concreto. [Compat][ars].

## Parâmetros, limites e integração

| Eixo | Contrato e limite |
|---|---|
| Escala / caps | Default b=L por charge, truncamento após composição; max_level5 é metadata padrão. Sem cap próprio de b ou budget global de projéteis no helper. |
| Alvo / dano / geometria | Copia/restaura ChargedProjectiles; não escolhe alvo, range, LOS, dano, velocidade, trajetória ou AoE. **N/A nesta camada**, todos pertencem à arma/projétil do host. |
| Recurso / tempo | Munição inicial pelo load host; recargas extras usam estado guardado. Desgaste de cada tiro/cast de SpellCrossbow não foi reimplementado. Sem mana/cooldown novo local. |
| Mutabilidade | **B / componentes e mixins nativos identificados**; não conferem setter seguro de cargas por jogador/perk. Alterar número/ammo/marking **CONDITIONED**; não executar outro tiro/reload em observer. |
| Causalidade | Carga aceita→estado de projéteis/counter→disparo→restauro/decremento. Sem castUUID próprio; cada projectile/hit não deve gerar cobrança/mastery duplicada. |

Assinatura ocupada: múltiplos disparos por carga de besta, com contador e controle de pickup condicionado ao estado. Outra escola/VFX não cria magia independente. Apothic e host possuem charges/equipamento; RPG mantém progressão contratada e Black Arcana somente boundary validado.

## Validação N2 e QA delimitada

JSON exato + JAR: prepare **@31 intValue/@48 shots/@66 projectiles**; lambda de preparo **@23 modifyItemFilteredCount**; reload **@38 restauro/@51 e @59 removals/@76 decremento**; marking **@23 CREATIVE_ONLY**. Mixins e serializadores referenciados no [manifesto](../EXACT-1.6.2-N2-EVIDENCE.json). N2 cobre recurso, preparação/restauro e gates observados. QA separado: níveis 1..5, Multishot/arrows especiais/fireworks, pickup no primeiro/último lote, carga falha, ausência/dados inválidos, perda do enchant, save/reload e SpellCrossbow/Ars concreto. Não há PASS gameplay/compat pelo simples @Pseudo.

[keys]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L352-L365
[effects]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L261-L315
[non-treasure]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/minecraft/tags/enchantment/non_treasure.json#L1-L23
[resource]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/enchantment/crescendo_of_bolts.json#L1-L35
[mixin]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/mixin/CrossbowItemMixin.java#L19-L39
[hooks]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/enchantments/CrescendoHooks.java#L18-L71
[components]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L227-L238
[ars]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/mixin/SpellCrossbowMixin.java#L15-L35
