# Shield Bash — dano de ataque com escudo

**Dossiê N2 documental — 11/12/2026.** `technical_perk_dossier: 1`; objeto `ENCHANTMENT`; ID **`apothic_enchanting:shield_bash`**; provider Apothic Enchanting **1.6.2**, Minecraft 1.21.1/NeoForge. **+0 magias Black Arcana.** `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; nenhuma perk/bridge implementada.

Artefato inspecionado `ApothicEnchanting-1.21.1-1.6.2.jar`,5415666 bytes, SHA-1 **`2623af251d3ddeae1d8e710afa76afe753834bab`**, publisher [CurseForge 1063926/8797650](https://www.curseforge.com/minecraft/mc-mods/apothic-enchanting/files/8797650). Source oficial **`Shadows-of-Fire/Apothic-Enchanting@00fbcf00a2f42701645daf8906e54f67ec65a5dc`** declara 1.6.2; build NeoForge 21.1.187/Placebo 9.9.0/Apothic Attributes 2.4.0, frente ao inventário físico NeoForge 21.1.248/Placebo 9.9.2/Attributes 2.10.1 ([versões][versions]). O JSON desta ficha foi confrontado ao JAR exato; as âncoras abaixo cobrem somente métodos selecionados, sem equivalência integral source↔JAR ou execução física. [Escopo N2](../EXACT-1.6.2-N2-SCOPE.md), [evidência estruturada](../EXACT-1.6.2-N2-EVIDENCE.json).

O recurso fortalece dano de ataque de um escudo em mainhand e declara desgaste adicional no efeito pós-ataque. É uma combinação de efeitos **vanilla data-driven**; não há handler provider de bash que crie outro ataque ou use um cast Black Arcana ([json], [builder]).

## Identidade, parâmetros e fórmula

`Ench.Enchantments.SHIELD_BASH` é ResourceKey de Enchantment. O JSON usa `minecraft:damage` com AddValue e `minecraft:post_attack` com DamageItem. Esses tipos pertencem ao host Minecraft; o provider declara seus dados e exclusividade ([keys], [json]).

| Parâmetro | Default/fórmula | Limite |
|---|---|---|
| Nível |1–4 | Teto padrão do recurso; efeitos leem o nível entregue pelo host. |
| Item/slot | `#c:tools/shield`, **mainhand** | O dado não cria bônus de dano de bloqueio nem callback para offhand. |
| Adicional de dano | `A(L)=3.5+3.5×(L−1)=3.5L` | L1/2/3/4 →3.5/7/10.5/14 unidades adicionadas ao cálculo DAMAGE; não dano final garantido. |
| Desgaste pós-ataque | `W(L)=clamp(20−2×(L−1),1,1024)` | L1/2/3/4 →20/18/16/14; efeito `minecraft:damage_item`, enchanted=attacker, affected=attacker. |
| Seleção | weight=2; min_cost=`1+17×(L−1)` =1/18/35/52; max_cost=200 | Metadados de encantamento, sem custo próprio de mana/tempo por ataque. |
| Bigorna | anvil_cost=1 | Não representa XP fixo por proc ou a soma inteira da operação. |
| Exclusividade | `#minecraft:exclusive_set/damage` | Provider remove Sharpness dessa tag; não apresentar incompatibilidade absoluta com Sharpness por nome ([exclusive]). |

Dados e fórmulas foram extraídos do [JSON empacotado][json], semanticamente igual ao gerado no pin. O conjunto non_treasure inclui Shield Bash ([tags]). A exclusividade e supported tag efetivas podem ser modificadas por datapacks.

## Pipeline e fronteira host

`dev.shadowsoffire.apothic_enchanting.data.ApothEnchantmentProvider#bootstrap` declara o Enchantment com supported shield, mainhand, `EnchantmentEffectComponents.DAMAGE/AddValue` e `POST_ATTACK/DamageItem`. O segundo afeta o **atacante encantado**, portanto é custo sobre o item em uso nessa operação host; não um pedido de20HP contra o alvo ([builder]). Não há condição extra de bash/sneak/carga/cooldown escrita nesses entries do JSON.

O provider não chama `hurt` de um alvo para implementar este encantamento. A aplicação de DAMAGE/POST_ATTACK, ordem em relação ao ataque, mitigação, durabilidade efetiva/Unbreaking e condições de sucesso são consumers vanilla/NeoForge. Este N2 fecha **o contrato declarativo do recurso**, sem promover cada método host a prova física; um tooltip “+14” não certifica HP retirado. Não inventar source/DamageType de bash, AoE, knockback ou chance de stun.

**Âncoras compiladas provider:** `Ench$Enchantments.<clinit>()V`: literal `shield_bash`@128 e atribuição SHIELD_BASH@133. `ApothEnchantmentProvider.bootstrap(Lnet/minecraft/data/worldgen/BootstrapContext;)V`: chave@522, MAINHAND@555, DAMAGE@577, constante3.5/perLevel@584–586, POST_ATTACK@595, ATTACKER@598/601,20/−2@612–618, clamp1/1024@621–625, DamageItem@628 e register@634. Os efeitos executáveis aqui são do host, por isso não se declara um `ShieldBash.class` inexistente. [Lock N2](../EXACT-1.6.2-N2-EVIDENCE.json) delimita recursos/classes selecionados. Source da composição: [linhas155–170][builder].

## Engenharia de perks e QA

| Eixo | Contrato real | Limite |
|---|---|---|
| Dano/desgaste/nível | Valores lineares e clamped no JSON | `NATIVE_DATA`; seam por personagem/ataque `NOT_VERIFIED`. Não adicionar dano nem debitar item novamente em listener paralelo. |
| Slot/exclusividade | Mainhand e tags | `NATIVE_DATA`; mudar supported/slots/tags é alteração global de dados, não gate individual comprovado. |
| Alvo/owner | Attacker para post_attack; vítima segue ataque host | Sem seletor próprio de aliado/PvP ou alvo remoto. DamageType/source do ataque não são sobrescritos pelo JSON. |
| Cast/projétil/área | Nenhum cast time, mana, scheduler, projétil ou raio próprios | **N/A** velocidade/tamanho/pierce/área; não tratar uso de escudo como nova spell. |
| Mastery/proc-depth | Cadeia do ataque original | O post_attack e desgaste não são novos acertos/casts a premiar; sem token de dedup provider próprio. |

QA pendente: níveis 1/4, mainhand/offhand, escudo no supported tag real, custo com Unbreaking/creative/quebra; coexistência de Damage enchants/Sharpness e datapacks; ataque recusado/invulnerabilidade/PvP, ordem DAMAGE/POST_ATTACK e durabilidade no host exato. A falta dessa QA não altera os números declarados do N2, mas impede afirmar resultado físico ou hook mutante.

Apothic Enchanting conserva sua identidade, efeitos e pipeline; o host conserva os eventos/operações vanilla descritos. Black Arcana mantém cast, recursos, Corruption/Strain/Arcane Danger, Mastery e WorldEffectPolicy; RPG Skill Tree/Enshrouded só fornecem progressão ou modificadores por contrato explícito. Não reexecutar o efeito para simular parâmetro ausente, copiar estado provider ou premiar cada callback como novo cast.

**Validação e limite N2:** identidade e parâmetros do JSON empacotado, release source e callsites/ABI selecionados foram conferidos estaticamente. O recorte documental está delimitado; QA físico e adapter mutante são eixos separados. Source/metadata indicam MIT, enquanto assets/publisher têm restrições próprias; somente fatos, paráfrases e links imutáveis foram usados, sem importar implementação, traduções ou assets. Defaults não garantem datapacks/config efetivos nem aquisição Survival.

[versions]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/gradle.properties#L3-L21
[json]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/enchantment/shield_bash.json#L1-L54
[keys]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L369-L377
[builder]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/data/ApothEnchantmentProvider.java#L155-L170
[exclusive]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/minecraft/tags/enchantment/exclusive_set/damage.json#L1-L6
[tags]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/minecraft/tags/enchantment/non_treasure.json#L16-L21
