# Exsanguination

**✅ Contrato técnico estático certificado — publishers 2.1.13 e 2.3.0 (provas separadas) — 05/12/2026.** Status nocivo independente, compartilhado por diferentes produtores; sangramento periódico que solicita dano mágico. Não é um cast, ritual ou nova raiz da métrica histórica de magias estritas.

## 1. Identidade e proveniência

- Alex's Mobs Continued; mod ID alexsmobs; Minecraft 1.21.1 / NeoForge / Java 21.
- ID `alexsmobs:exsanguination`; classe `com.github.alexthe666.alexsmobs.effect.EffectExsanguination` estende MobEffect.
- [Publisher Modrinth W1GpuQLg](https://modrinth.com/mod/alexs-mobs-continued/version/W1GpuQLg): alexsmobs-2.3.0-neoforge-1.21.1.jar, 27.476.475 bytes, SHA-1 334e83466ebbe1f9261cbe0a313066142c283472, SHA-256 6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898. Coincide com fingerprint físico histórico de 29/11; modlist publicada ainda 2.1.13. Não houve releitura local.
- Classfile SHA-256 8943a9af7d445578bda267a45a6cca48ad0fbb1f4cfbeea03f12e64ca79184f4, idêntico no publisher 2.1.13 (SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8). Relatório inclui registros e produtores dos dois artefatos.
- AMEffectRegistry.<clinit> @262–273 registra exsanguination e armazena Supplier EXSANGUINATION; bootstrap #14 liga lambda$static$14()MobEffect, que instancia a classe. Construtor: HARMFUL, cor decimal 15552849, lastDuration inicial −1. Chave descritiva alexsmobs.potion.exsanguination.

## 2. Ativação e produtores

Consumidor: tick do MobEffect registrado. O censo tipado do relatório closure examina as classes do provider e encontra quatro classes com referência direta ao campo EXSANGUINATION ou à classe do efeito, incluindo registry e a própria implementação. Dois produtores de gameplay comprovados:

| Produtor | Condição e callsite | Efeito solicitado |
|---|---|---|
| ServerEvents.onLivingAttack(LivingIncomingDamageEvent)V | Defensor usando Shield of the Deep; source.getEntity é LivingEntity atacante a distância ≤4, sem efeito (hasEffect @103, branch @106). Não exige bloqueio aceito. | MobEffectInstance 60 ticks, amplifier 2 @109–134, resultado descartado. [Escudo](../actions/shield-of-the-deep.md). |
| EntityFrilledShark.tick()V | Ataque do tubarão; AMCompat.hurt @224 retorna true (ifeq @227). | MobEffectInstance 60 ticks, amplifier 2 @230–255; resultado descartado. Sem teste explícito de hasEffect nesse ramo. |

Dano inicial do Frilled Shark usa ATTACK_DAMAGE.getBaseValue e DamageSources.mobAttack @204–224; não é o dano do status. A IA do mob é escopo distinto. O scan de referências tipadas diretas do provider não exclui comandos, APIs genéricas, datapacks, terceiros ou referências indiretas.

## 3. Efeito, fórmula e parâmetros

shouldApplyEffectTickThisTick(int duration,int amplifier): boolean grava duration em lastDuration (@2); retorna true apenas para duração positiva e múltipla de 20 (@5–21). O amplifier não determina cadência.

applyEffectTick(LivingEntity target,int amplifier): boolean solicita target.hurt(target.damageSources().magic(), dano) @2–26.

- Dano pedido em pontos de vida: **min(amplifier + 1, Math.round(lastDuration / 20.0f))**, convertido a float. Arredondamento Java de float; não divisão inteira. Sem spell power ou nível de magia próprios.
- Cadência: uma solicitação nos valores positivos divisíveis por 20 ticks da duração restante, caso o host invoque o callback segundo esse predicado.
- Exemplo: duração nativa 60 ticks e amplifier 2 (nível visual III). Sob sequência 60, 40, 20 e lastDuration correspondente, solicita 3, 2, 1 pontos (total nominal 6, três corações), antes de mitigação, imunidade ou rejeição. Não garantir três impactos aceitos.
- @30–70 solicita três partículas DAMAGE_INDICATOR por callback, posição aleatória na entidade e velocidade zero. Booleano de hurt descartado; partículas não comprovam dano aceito. Retorno true @70–71.
- Sem AOE, projétil, movimento, seleção autônoma, custo de mana, carga ou cooldown próprio: tais operações não existem nos quatro métodos declarados. Duração e amplifier vêm do produtor/host.

## 4. Autoria, estado e persistência

Alvo: LivingEntity portadora. DamageSources.magic() não recebe owner do escudo/tubarão; não atribuir o dano periódico ao atacante original nem garantir crédito de Mastery. Aceitação, atualização, sincronização e expiração de MobEffectInstance permanecem com o host. lastDuration é campo da instância MobEffect, não estado indexado por alvo. Sem métodos próprios de NBT/rede/reload; não inferir restauração, isolamento entre alvos ou segurança de interleaving. Não há guard de lado explícito no corpo de applyEffectTick; dispatch físico do host não testado.

## 5. Grafo técnico e interoperabilidade

AMEffectRegistry.EXSANGUINATION → MobEffectInstance (ServerEvents/EntityFrilledShark) → lifecycle host → EffectExsanguination.shouldApplyEffectTickThisTick → EffectExsanguination.applyEffectTick → LivingEntity.hurt. Duração, amplifier, gate do produtor, cadência, fórmula e fonte de dano são pontos observáveis para futura investigação de perks. Não são hooks mutadores homologados. Não aplicar segundo status/dano, duplicar desgaste ou fabricar autoria. Guarda do escudo, dano de mordida e status têm contratos distintos.

## 6. Validação

[Auditoria compartilhada](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [CI 47009911632, job 143924769661](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47009911632/job/143924769661) · [artifact 15675140022](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47009911632/artifacts/15675140022). Job SUCCESS; hashes dos publishers conferidos em CI. ZIP e closure.json abertos e SHA-256 recalculados nesta retomada: 1c9ba72f2e72372ae826ff48759c7a2aa761fbffb81c8a1468d67f4da161e9ed e 4b8ae298c9244eb9838a464f5cb8665fe474e0a9d44e65291b4049c3229c81c0. Relatório retém 41/41 instruções de applyEffectTick e 13/13 de shouldApplyEffectTickThisTick, offsets e símbolos resolvidos.

Code SHA-256: applyEffectTick 5790bc4f7b2f07997d39f258a0956635b00bfc03286c353c3029fcffb2ffaae1; shouldApplyEffectTickThisTick 4bb75b2ba2d5de3269b77f988b5c8cc66696f0c1b39e03dc268263a919f427ca; registry factory e27aefb5034de868cb3a201c3a2c229a494f8a78890b8fafa74738e4fe4ea778; FrilledShark.tick ac1ed716cd43800caab29652cce5ac6a7ea718316e8e5ca71a63dbec4ed35507; ServerEvents.onLivingAttack 0d1f8d92b4b1b4ba0edbd355a679cbfce276233f95385d11ce7572403a304126.

Reprodução com Java 21 e auditor existente, JARs publisher nos hashes do dossiê:
```sh
python3 docs/qa/alexsmobs_230_differential.py --old old.jar --new new.jar --javap "$JAVA_HOME/bin/javap" --output report.json --closure-output closure.json
```

Contrato estático do efeito nativo delimitado; aceitação de hurt, imunidades, interleaving, multiplayer e integração de perks não testados. STATIC_TECHNICAL_CATALOG_ONLY / SHA_EXACT_BINARY_BEHAVIOR / mutating_hook=NOT_VERIFIED / physical_qa=NOT_TESTED / perk_certification=NOT_CERTIFIED / NO_MUTATION. Universo integral não fechado.

## Reancoragem N2 no publisher 2.1.13 — 05/12/2026

Publisher primário da modlist, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`.

Classfile idêntico, registry e bootstrap da factory confrontados no closure.json de ambos os JARs (artifact 15675140022). Quatro classes com referências diretas em cada publisher; Shark.tick Code ac1ed716cd43800caab29652cce5ac6a7ea718316e8e5ca71a63dbec4ed35507; onLivingAttack Code 0d1f8d92b4b1b4ba0edbd355a679cbfce276233f95385d11ce7572403a304126; AMCompat.hurt cinco instruções, projeção resolvida igual. Dois produtores e fórmula provados na ficha.

CI 47596734222 job 145915367503 SUCCESS; artifact 15965670524 ZIP SHA-256 dc779351e07146a3322ef755ea1d792389939a97d9e1036d4c257e326f1aad58; remaining.json SHA-256 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json SHA-256 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b. Comparação direta com independent.json 2.3.0 (artifact 15962321343). O registro de 2.3.0 acima permanece histórico válido; a seleção do ledger agora é 2.1.13. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
