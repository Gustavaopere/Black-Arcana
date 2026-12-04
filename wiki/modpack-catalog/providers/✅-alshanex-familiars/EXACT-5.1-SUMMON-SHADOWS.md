# Summon Shadows no JAR de Alshanex's Familiars 5.1

`alshanex_familiars:summon_shadows` aparece como **Call the Shadows** em `en_us`. A evidência cobre a magia, a entidade invocada e os contratos de invocação, recast e combate delegados ao Iron's Spells. Os offsets são posições de instrução JVM dos métodos citados. [Ficha individual](spells/summon-shadows.md) · [Inventário da versão 5.1](PUBLISHER-5.1-INVENTORY.md)

## Artefatos e reprodução

| Artefato | Bytes | SHA-1 | SHA-256 |
| --- | ---: | --- | --- |
| [Alshanex's Familiars 5.1](https://www.curseforge.com/minecraft/mc-mods/alshanexs-familiars/files/9681347) | 27068800 | `063a3422929d55ff2d96f5a3b4822ef3d933ac8e` | `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2` |
| [Iron's Spells 3.16.4](https://www.curseforge.com/minecraft/mc-mods/irons-spells-n-spellbooks/files/9702219) | 13900016 | `6a3758ab1861176cebe5fb0b3b536a0b3f678213` | `c4db1ace9dc8b7440e53186c1f481d967af23a936abbcca372f6317cd354f9fd` |
| [FamiliarsLib 2.1](https://www.curseforge.com/minecraft/mc-mods/familiarslib/files/9681334) | 817995 | `01bc16e87f101c609e00c62d232470eb6eea1443` | `473ea6eafbdaa70b56c323667d055d6960cea3336deadf15df8d47e71d6ae10d` |

Execute na raiz do repositório com os três artefatos identificados acima. [Sonda](../../../../docs/qa/alshanex_51_summon_shadows.py) · [Manifesto](EXACT-5.1-SUMMON-SHADOWS.json)

```bash
python3 docs/qa/alshanex_51_summon_shadows.py \
  --alshanex alshanex.jar --irons irons.jar --familiarslib familiarslib.jar --verify
```

## Lançamento e formação

- `PetSpellRegistry.<clinit>` em 11–21 instancia `ShadowSummonSpell` em `SUMMON_SHADOW`. O construtor declara escola Blood, raridade Uncommon, nível máximo 6, cast `LONG` de 30 ticks base e cooldown nominal de 150 segundos. Com multiplicador de mana `M`, `AbstractSpell.getManaCost` calcula `trunc((50 + 10 × (nível − 1)) × M)`, de 50 a 100 nos níveis I–VI quando `M = 1`. `getEffectiveCastTime` em 16–54 calcula `round(30 × (2 − softCap(CAST_TIME_REDUCTION)))`. O cooldown base do host é de 3000 ticks antes dos modificadores. O poder base declarado é 10, com incremento de 3, e o corpo de `onCast` não lê esse poder.
- `ShadowSummonSpell.onCast` em 2–13 consulta o recast. Na execução inicial, em 25–46 define 400 ticks, raio de formação `1,5 + 0,185 × nível` e até uma tentativa por iteração, com `i < nível`. A partir da posição dos olhos, usa deslocamento horizontal pelo seno e cosseno de `(6,281 / nível) × i + yaw × 0,017453292`. A chamada `Utils.moveToRelativeGroundLevel` em 125 recebe 10 como argumento de busca. O raio é de posicionamento inicial e segue uma fórmula independente da seleção de alvos.
- O lançamento chama `SummonManager.initSummon` em 67, ajusta posição e rotação em 147–161 e tenta inserir a entidade em 167. O retorno de `addFreshEntity` é descartado em 170. No Iron's, `initSummon` em 2–12 estabelece proprietário e duração e acrescenta a entidade ao `SummonedEntitiesCastData`. `setOwner` envia `SetSummonOwnerEvent` após registrar o vínculo e antes da chamada de inserção. O host mantém UUIDs e soma a vida máxima das entradas. A quantidade inserida no mundo exige confirmação em jogo.

## Recasts e remoção

- `ShadowSummonSpell.getRecastCount` retorna 2. O cast inicial cria um `RecastInstance` com TTL inicial de 400 ticks, nível, origem e dados das invocações em 177–209. O construtor grava `remainingRecasts = totalRecasts − 1` em 15–18. O valor 2 inclui o cast inicial e deixa um relançamento. Com recast ativo, `onCast` segue diretamente à delegação em 213–221. No Iron's, `AbstractSpell.castSpell` registra o recast que já existia em 19, pula o débito de mana desse caminho em 63–74 e consome um uso em 180 quando a instância prévia continua ativa. `PlayerRecasts.decrementRecastCount` em 24–60 encerra esse relançamento como `USED_ALL_RECASTS`. O caminho genérico renova o TTL se sobrar saldo depois do decremento. O recast de jogador é processado por `MagicManager.tick` a cada 2 ticks do mundo. A duração das entidades usa o contador do servidor. O host posterga o cooldown inicial enquanto há recast ativo e o `onRecastFinished` base solicita o cooldown em 9 quando recebe a delegação.
- `ShadowSummonSpell.onRecastFinished` em 5–17 só delega ao método base do Iron's quando `SummonManager.recastFinishedHelper` retorna verdadeiro. O helper trata `COUNTERSPELL` em 1–19 com reinserção do recast, a remoção de entidades resolvidas no nível atual em 20–63 quando a razão difere de `TIMEOUT`, e a consulta ao Greater Conjurer's Talisman em 66–86 no timeout. A remoção do último UUID em `removeFromRecastData` também pode encerrar o recast com `USED_ALL_RECASTS`.
- `SummonManager.setDuration` em 21–54 registra o prazo no servidor. `levelTick` em 22–47 verifica a fila a cada 20 ticks com comparação estrita do prazo e, em 66–141, tenta resolver e remover as entidades. `ShadowEntity.onUnSummon` em 0–51 emite 25 partículas POOF no servidor e descarta a entidade. O processamento de remoção verifica `RemovalReason.shouldDestroy` e atualiza o estado de dono, expiração e recast. Em `saveSummonerData`, o Iron’s salva as sombras encontradas no nível atual do dono com `summon_duration_remaining = expirationServerTick − serverTickAtual` e as remove com `UNLOADED_WITH_PLAYER`. `onSummonerLogin` consome o snapshot por UUID, tenta inserir a entidade de volta e usa o saldo para a nova expiração. Essa restauração escreve a autoria diretamente. A recarga de chunks, a troca de dimensão e a restauração permanecem em QA física.

## Seleção de alvo e dano

- `EntityRegistry.<clinit>` em 235–245 registra `alshanex_familiars:summoned_shadow` com caixa de 0,6 × 1,0 e parâmetro de rastreamento 64. `ShadowEntity.createAttributes` em 3–54 define vida máxima 20, alcance de seguimento 64, velocidade 0,30, ataque 6, velocidade de ataque 3,8 e armadura 2. `getCurrentSwingDuration` retorna 11 ticks de animação. O alcance de seguimento, o rastreamento da entidade e a cadência de dano pertencem a mecanismos distintos.
- `ShadowEntity.registerGoals` em 21–66 define a velocidade de perseguição melee 1,2 e o seguimento do dono com velocidade 0,9 e parâmetros de distância 15, 5 e 25. Em 137–225 prioriza o atacante do dono, o alvo atacado pelo dono, o alvo atual do dono quando ele é mob e o atacante da própria sombra. O último caminho rejeita o dono. `isAlliedTo` em 2–20 considera tanto a aliança base como `IMagicSummon.isAlliedHelper`.
- `ShadowEntity.doHurtTarget` em 2–21 fornece a sombra como entidade direta e o invocador como causador ao tipo de dano do spell. O registro da escola Blood usa `irons_spellbooks:blood_magic`. `Utils.doMeleeAttack` em 1–85 lê ataque e knockback, ajusta o dano para alvo vivo com o caminho de encantamentos, chama `DamageSources.applyDamage` e condiciona reações ao resultado. O atributo 6 é um valor base. O dano efetivo, a autoria de cada kill e o crédito de Mastery dependem da resolução no servidor.
- `ShadowEntity.hurt` em 0–42 envia valor zero à superclasse quando a entrada é inferior à vida máxima atual. Com entrada igual ou superior, requer a tag de dano que ignora invulnerabilidade ou aprovação dos filtros do host. O Iron's também consulta sua regra de fogo amigo e o vínculo entre invocações. Esses ramos não demonstram imunidade integral em multiplayer.

## Uso pelo Summoner e obtenção

`SummonerPetEntity.createAttackGoal` em 73–95 configura `setSingleUseSpell` com atraso de 200–400 ticks e nível 1–4. `WizardAttackGoal.setSingleUseSpell` em 11 e 27 sorteia os dois intervalos com extremos inclusivos. `doSpellAction` em 4–29 valida o atraso, a flag e a magia. Em 34–51 marca o uso antes de solicitar o cast. O mob chama `onCast` diretamente com `CastSource.MOB`. Ele pode registrar um recast em seu `MagicData` local. A contagem de tempo e a sincronização de `PlayerRecasts` usam o `ServerPlayer` presente no fluxo de jogador. O compêndio referencia o mesmo ID.

`ShadowSummonSpell.allowCrafting` e `allowLooting` retornam falso, e o ID aparece na tag `station_only_roll`. O fluxo da estação ainda aplica filtros de elegibilidade e reroll. A obtenção efetiva depende da configuração e das condições do modpack. [Rota de obtenção e reprodução](EXACT-5.1-ICE-CHAMBER.md#rota-de-obtenção-e-reprodução)

## Limites de integração

O recorte sustenta `STATIC_TECHNICAL_CATALOG_ONLY`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED` e `mutation=NO_MUTATION`. Os pontos candidatos para uma futura integração são custo e tempo do cast do jogador, formação inicial, seleção e autoria de dano, duração das sombras e TTL do recast. Cada ponto tem seu próprio consumidor no bytecode. A integração executável precisa demonstrar seu hook no servidor e validar quantidade de sombras inseridas, condições de remoção, seleção em multiplayer e atribuição de dano e mortes no modpack.
