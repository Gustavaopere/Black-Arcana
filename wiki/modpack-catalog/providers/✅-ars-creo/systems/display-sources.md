# Create Display Sources for Ars infrastructure

State: `SOURCE-PINNED 5.4.0 / PRESENTATION-ONLY`

Ars Creo registers two Create Display Sources:

- `ars_creo:turret`: reads an Ars BasicSpellTurretTile and exposes stored spell name/display string; registered for Basic, Timer, Rotating and Enchanted turret blocks/BEs.
- `ars_creo:source_jar`: reads an Ars SourceJarTile and exposes current Source count.

These values feed Create Display Link/targets. They are observational UI/presentation data and are not a security, cast, resource or Arcane Danger authority surface.

Black Arcana must never use a display value as proof that a spell fired, Source was settled or a player owns the underlying system.

## Engenharia causal para perks — 17/10/2026

**Proveniência:** mod ID `ars_creo`, JAR instalado documentado `ars_creo-1.21.1-5.4.0.jar`, SHA-1 `22a6afd4fbe76354acc9c1ba076c89a94d120d94`. Código da versão `5.4.0`: `baileyholl/Ars-Creo@6a99d36fab441653478fc49de8f28164f0894eb2` (**SOURCE_CAUSALITY**, sem equivalência binária completa nem QA do pack). Referência histórica de outubro com Ars Nouveau `5.13.1` e Create `6.0.10`. A revisão abaixo usa `5.14.0`. **Ars Creo não registra glyph próprio: +0 IDs novos.**

**Create Display Sources — leitura observacional** — efeito do provider externo/integração Create, não nova raiz mágica.

| Eixo | Mecanismo no source pinado | Limite de perk |
|---|---|---|
| Registries | Duas `DeferredHolder<DisplaySource>`: `ars_creo:turret` e `ars_creo:source_jar`. O primeiro é anunciado para turret Basic/Timer/Rotating/Enchanted; o segundo para Source Jar tile/block. Não há registro de moving-cast em Rotating no setup exato. | Visibilidade Display Source não é permissão para cast. |
| Dados | TurretDisplaySource observa spell configurada, SourceJarDisplaySource usa `SourceJarTile.getSource()`. Formatação para lectern/Display Link depende do alvo Create. | UI pode estar obsoleta em ticks e não pode ser usada como prova de settle. |
| Limites UI | SourceJarDisplaySource retorna texto de espaço insuficiente com `stats.maxRows()<2`; sem alvo SourceJarTile retorna Stream.empty; dados são componentes de apresentação. | Não usar strings traduzidas como ResourceLocation de feitiço/atributo. |
| Autoridade | Não executa `spell.cast`, `takeSource`, nem teleporte/ritual no corpo das DisplaySources. Sem Target/Range/Damage/Projectiles. | N/A para perks de dano/XP. Dados de painel não provam efeito. |
| Compat e QA | Display BY_BLOCK e BY_BLOCK_ENTITY são registradas separadamente; podem apresentar comportamento diferente em contraption móvel que não possui BE world normal. | ⚠️ testar display em moving contraption, client screen e remote read. Fail-closed. |

**Âncoras verificáveis:** [CreateCompat.java](https://github.com/baileyholl/Ars-Creo/blob/6a99d36fab441653478fc49de8f28164f0894eb2/src/main/java/com/hollingsworth/ars_creo/CreateCompat.java#L25-L68) · [SourceJarDisplaySource.java](https://github.com/baileyholl/Ars-Creo/blob/6a99d36fab441653478fc49de8f28164f0894eb2/src/main/java/com/hollingsworth/ars_creo/common/display/SourceJarDisplaySource.java#L17-L55) · [TurretDisplaySource.java](https://github.com/baileyholl/Ars-Creo/blob/6a99d36fab441653478fc49de8f28164f0894eb2/src/main/java/com/hollingsworth/ars_creo/common/display/TurretDisplaySource.java#L13-L63).

**Aceitação pendente:** Display Link com turret sem spell/spell inválida, Source Jar 0/10000, Rotating turret sem cast, contraste com servidor, client chunk unload, target lectern, número mínimo de linhas. O RPG Skill Tree não controla o runtime Ars/Create. **0 adapters homologados, +0 IDs de magia.**

## Nível 2 — revisão de 14/12/2026

[Escopo e evidência reproduzível](../EXACT-5.4.0-N2-SCOPE.md) para Ars Creo 5.4.0, Ars Nouveau 5.14.0, Create 6.0.10 e NeoForge 21.1.250. Os números após `@` indicam offsets JVM decimais no método citado.

**Leitura técnica** para Minecraft 1.21.1 e Java 21. As leituras `ars_creo:turret` e `ars_creo:source_jar` apresentam composição ou saldo. A giratória tem ID `ars_nouveau:rotating_spell_turret` (@2443). Os demais IDs estão nas [torres](moving-spell-turrets.md) e [jarras](contraption-source-provider.md). **N/A** para níveis, custo, cooldown, dano ou posse de efeito. São componentes de texto recompostos para o destino Create, sem estoque ou ciclo de cast próprio. O número de linhas condiciona a apresentação. Os offsets dos IDs referem-se a `BlockRegistry.<clinit>` do Ars Nouveau. O efeito em execução no modpack permanece **NÃO VERIFICADO**.

- `CreateCompat.<clinit>` carrega o namespace @3 e os nomes `turret` @14 e `source_jar` @30. `setupDisplayBehaviors` associa por bloco e tipo de entidade as torres básica, temporizada, encantada e giratória. Para a jarra associa apenas `SOURCE_JAR` e `SOURCE_JAR_TILE`, sem registro separado para a criativa.
- Ambas as implementações de `provideText` conferem `stats.maxRows()` @1 **antes** de procurar a origem. Com menos de duas linhas devolvem o aviso de espaço, inclusive para a leitura de Source. `getComponents` retorna `Stream.empty()` @21 se a entidade estiver ausente ou incompatível. O destino comum recebe a lista, enquanto o púlpito recebe um componente com as linhas unidas por LF ou `EMPTY_LINE` no caso vazio.
- Em Ars Nouveau 5.14.0, `EnchantedTurretTile`, `TimerSpellTurretTile` e `RotatingTurretTile` derivam de `BasicSpellTurretTile`. `getCapability(BasicSpellTurretTile,Void)` @1–4 expõe `spellCaster`. `TurretDisplaySource.getComponents` lê a capability com contexto nulo @30, `getSpell` @33 e `isEmpty` @40. Mostra `no_spell` ou o nome @74 e a representação da composição @97. Um texto da torre giratória tampouco comprova que ela tenha comportamento móvel de disparo.
- `SourceJarDisplaySource.getComponents` @35 lê `SourceJarTile.getSource`. A tela mostra um valor pontual. Não contém delta, autor, reserva ou confirmação de pagamento. Nem o número exibido nem sua atualização devem gerar Mastery.

## Certificação técnica estática — 29/11/2026

**Estado:** ✅ contrato técnico estático concluído para o recorte desta família; ⚠️ apresentação/QA de cliente pendente.

- **Grau:** `PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY`.
- **Artefato:** `ars_creo-1.21.1-5.4.0.jar`, mod ID `ars_creo`, v5.4.0, SHA-1 `22a6afd4fbe76354acc9c1ba076c89a94d120d94`; source `baileyholl/Ars-Creo@6a99d36fab441653478fc49de8f28164f0894eb2`.
- **Evidência reproduzível:** [EXACT-BINARY-SYSTEMS-5.4.0.md](../EXACT-BINARY-SYSTEMS-5.4.0.md) registra classes, métodos, offsets `javap` e comandos; a cadeia causal permanece ancorada na [matriz](../PERK-CAUSAL-ENGINEERING-MATRIX-5.4.0.md) e na [auditoria](../TECHNICAL-AUDIT.md).
- **Ledger:** entrada `✅-ars-creo/systems/display-sources.md` em [PERK-READY-CERTIFICATIONS.json](../../../meta/PERK-READY-CERTIFICATIONS.json).
- **Limites:** `mutating_hook=NOT_VERIFIED`, `mutation=NO_MUTATION`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`; config efetiva, execução conjunta de Ars 5.14.0 e Create 6.0.10 e Survival sem teste físico. O certificado individual cobre esta família. A prova de escopo do provider é separada.
- **Limite material específico:** `ars_creo:turret` e `ars_creo:source_jar` expõem texto observacional; nenhum corpo auditado executa cast, settle de Source, teleporte ou ritual. Não usar UI como prova de efeito, posse ou progressão.
