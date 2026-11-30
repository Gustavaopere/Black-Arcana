# FlyCombatHelper — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / SEM CALLER NO ARTEFATO / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico registrada em [dossiê §1](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) (evidência suplementar; gate canônico `installed_artifact_identity=NOT_VERIFIED`)
- Classe: `net.raptorzizi.acolyte.entity.goals.FlyCombatHelper`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

`net.raptorzizi.acolyte.entity.goals.FlyCombatHelper` é uma classe auxiliar comum, superclass `Object`. **Não estende `Goal`**, não tem flags ou prioridade própria e não registra entidade, spell ou item. No inventário completo das **93 classes** do publisher 1.0.3, a busca dos símbolos de classe/construtor encontra somente a própria definição: **nenhum caller Acolyte observado**. A ficha descreve o contrato latente caso um caller instancie/chame o helper; não afirma que qualquer mob voa por ele no runtime. Referências externas ou reflexão não são excluídas pela busca.

Publisher: CurseForge `1534642 / 8098233`, Modrinth `S1u5j9dB / r0BSsxdc`. O conflito publisher ARR / TOML MIT permanece registrado sem inferir licença de redistribuição. Nenhum código, disassembly ou asset é reproduzido aqui.

## 2. Ativação, causalidade e condições

O construtor `(NeutralWizard mob, double radius, double speedModifier)V` armazena os três operandos (PCs 4–17) sem validar sinais, finitude ou null. O timer `moveTime` começa em 0 e `reset()V` zera os três componentes desejados (`xd`, `yd`, `zd`) e o timer (PCs 0–20); não zera a velocidade do mob, não altera gravidade e não limpa target.

`tick()V` (PCs 0–669) tem dois ramos. **Sem target** (0–129): consulta a altura `MOTION_BLOCKING` nas coordenadas X/Z convertidas por cast JVM (`d2i`, truncamento, sem `floor`). **Com target qualquer não nulo** (130–669): aceita o target sem `isAlive`, LOS, equipe, dono, claim ou filtro de dimensão próprio; obtém o RNG do mob e a distância Euclidiana 3D, renova os componentes desejados quando o timer expira e aplica aproximação de velocidade em cada chamada. Não há instanciação com valores efetivos no artefato, nem chamada a `reset` por construtor/remoção externos observados.

A renovação ocorre por `40 + random.nextInt(80)`, isto é, **40…119 chamadas ao helper**. Sem caller ou cadência conhecidos, esse intervalo não é convertido em ticks ou segundos físicos.

## 3. Efeitos primários e secundários

**Ramo sem target:** se `mob.y > altura + 0.1`, multiplica velocidade X/Z por **0,85**, escreve `max(−0,15, velocidadeY − 0,02)` e chama `setNoGravity(false)`; se `mob.y ≤ altura + 0.1`, escreve velocidade **(0,0,0)** e chama `reset`. Ambos os ramos retornam. Não há teste de chão/collision box, navegação, aterrissagem confirmada ou alvo vivo; no ramo parado não há chamada explícita de gravidade.

**Renovação com target:** sorteia componentes independentes `xd = Gauss × 0,3`, `yd = Gauss × 0,15`, `zd = Gauss × 0,3`. Quando a distância é **maior que 0,8 × radius**, no mesmo momento da renovação aplica viés com `u = (targetPos − mobPos).normalize()`: X/Z desejados viram `0,3 × anterior + 0,4 × u(X/Z)` e Y desejado vira `0,3 × anterior + 0,2 × uY`. Dentro/inclusive do limiar conserva a amostra Gaussiana; o teste só ocorre ao renovar. Não há órbita fixa, raio de confinamento ou pathfinding.

**Aproximação e limites (por chamada):** X/Z recebem `0,02 × signum(desejado − atual)` e Y recebe `0,01 × signum(...)`; depois limita magnitude horizontal a **0,25** por normalização proporcional e Y a **[−0,15, 0,15]**, escrevendo `setDeltaMovement`. São limites do valor escrito pelo helper; física, colisões e forças posteriores podem alterar o movimento observado.

**Orientação:** com magnitude horizontal > **0,05**, define `yBodyRot = graus(atan2(vz,vx)) − 90`. Em seguida relê posição/altura `MOTION_BLOCKING`: abaixo de `altura + 2` e `yd < 0` inverte `yd` para positivo; acima de `altura + 12` e `yd > 0` inverte para negativo. Essa correção atinge o **desejado para chamadas seguintes**, pois a velocidade da chamada já foi escrita. Finaliza com `setLookAt(targetX, targetEyeY, targetZ, 30, 30)`. O ramo com target não chama `setNoGravity(true)`; eventual ativação de voo/gravidade teria de vir do caller ou da entidade. Não há teste de blocos à frente, teto ou líquidos.

**Efeitos ausentes:** nenhuma chamada de ataque/cast, dano/cura, mana, munição, cooldown de magia, recast, stamina, item ou XP. O timer é de renovação de movimento, sem relação comprovada com ataques. **+0 magias Acolyte**; qualquer casting do `NeutralWizard` continua no Iron's.

## 4. Parâmetros e fórmulas exatas

| Parâmetro | Valor verificado e limite |
|---|---|
| Construtor | `(NeutralWizard, double radius, double speedModifier)`; `speedModifier` é **armazenado, jamais lido** por outro método desta classe — nenhuma escala de velocidade o usa no contrato observado. |
| `radius` | Controla somente o limiar de viés (`dist > 0,8 × radius`); não é limite duro de deslocamento, alcance de ataque ou detecção. |
| Renovação | `40 + nextInt(80)` → 40…119 chamadas. |
| Amostra desejada | `xd = 0,3·G`, `yd = 0,15·G`, `zd = 0,3·G` (Gaussianas independentes por renovação). |
| Viés ao target | X/Z = `0,3·anterior + 0,4·u`; Y = `0,3·anterior + 0,2·u`, somente quando `dist > 0,8·radius`. |
| Aproximação | X/Z `±0,02·signum`, Y `±0,01·signum` por chamada. |
| Clamps | magnitude horizontal ≤ **0,25**; Y ∈ **[−0,15, 0,15]**. |
| Sem target | limiar `y > altura + 0,1`; fator X/Z **0,85**; descida `max(−0,15, y−0,02)`; `setNoGravity(false)`; caso contrário `(0,0,0)` + `reset`. |
| Yaw / correção Y / olhar | yaw se `‖v_horiz‖ > 0,05`: `atan2(vz,vx)` em graus − 90; correção em `altura + 2` (yd<0) e `altura + 12` (yd>0); olhar `30/30` ao olho do target. |

Todos os valores são escritos no bytecode ou lidos de constantes; não são frequência observada, garantia de voo, cooldown efetivo ou dano.

## 5. Grafo técnico e consumidores

Cadeia latente: `(caller ausente) → FlyCombatHelper.tick → NeutralWizard.setDeltaMovement / yBodyRot / LookControl → física vanilla`. Como não há caller Acolyte no artefato, a cadeia não está conectada a nenhuma entidade, spell, perk ou evento observável neste provider. Os consumidores finais, se o helper for chamado, seriam a entidade e a física vanilla; a autoridade de gravidade/colisão permanece fora da classe. Nenhum consumidor Black Arcana existe na `main`.

## 6. Autoria, estado e persistência

Acolyte detém apenas a classe auxiliar e as fórmulas de velocidade; Iron's detém o `NeutralWizard` e seu casting; vanilla detém física/gravidade/colisão. Campos: `mob`, `radius`, `speedModifier` finais; `xd`, `yd`, `zd`, `moveTime` mutáveis. Não há NBT, serializer, synchronized entity data, packet, evento, callback de conclusão ou ligação automática ao ciclo de vida. A autoridade lógica cliente/servidor não é checada localmente; a responsabilidade seria do caller ausente. Não há savedata própria nem caster jogador aqui.

## 7. Interoperabilidade e design de perks

| Eixo | Limite observável |
|---|---|
| Identidade / ativação / RPG Skill Tree | Helper sem registry e sem caller Acolyte observado. Não é skill, perk ou magia utilizável; RPG Skill Tree continua autoridade de progressão/Mastery/gates. Não ativar o helper como efeito colateral do catálogo. |
| Targeting / proteção | Lê target existente; `radius` é viés de movimento, não filtro de claim/LOS. `WorldEffectPolicy` BA não fornece interceptação demonstrada desse deslocamento. |
| Dano / cura / efeitos | N/A local: não ataca nem aplica efeito. Magias/eventos do mob host são fronteiras separadas. |
| Custos / cast / recast | N/A local; sem reserva de mana ou pipeline de cast; +0 identidades mágicas. |
| Movimento / tempo / atributos | Fórmulas de delta provadas; `speedModifier` sem consumer. Sem gancho seguro validado para velocidade, gravidade ou alteração de `radius`/timer. |
| Animação / Epic Fight | Apenas body yaw/look; sem controller de animação. Coexistência e autoridade física não testadas. |
| Persistência / rede / dimensão | Sem save/packet/side guard próprios. Caller externo precisaria provar ciclo de vida, reset, chunks/dimensões e sincronização. |
| Eventos / Mastery / liquidação | Sem conclusão, dano ou callback que gere Mastery. Não premiar deslocamento por chamada nem criar segundo motor de voo. |

`mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.

## 8. Validação e pendências

Evidência F1–F8: `<init>` PCs 4–17; `reset` 0–20; `tick` 0–129 (sem target), 130–231 (renovação), 234–322 (viés), 325–485 (aproximação/clamps), 488–531 (yaw), 534–640 (correção Y), 643–666 (olhar), return 669. A segunda leitura crítica confirmou yaw `atan2−90`, correção `2/12` e olhar `30/30` em PCs 488–669; `speedModifier` tem apenas o `putfield` do construtor, nenhum `getfield` no dump. Callers: nenhum. Verificação cruzada de **27 checagens bytecode**, 0 falhas, no [dossiê](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) §3.

`NOT_TESTED`: caller efetivo no pack instalado, hash instalado, lado lógico, gravidade, colisões/teto/líquidos, alturas negativas, target removido, limites após física, unload/restart e sincronização. A presença da classe não prova voo ativo em nenhum mob. Nenhum adapter, runtime change ou certificação de hook foi criado.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | Classe auxiliar sem registry; nenhum caller no dump SHA-exato. | [dossiê](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) §2–3 |
| Comportamento | Dois ramos de `tick`, renovação, viés, aproximação e orientação lidos em bytecode. | Esta ficha, seções 2–3 |
| Parâmetros e escala | Construtor, 40+nextInt(80), 0,3/0,15/0,3, 0,4/0,2, 0,02/0,01, clamps 0,25/±0,15 em §4. | Esta ficha, §4; [dossiê](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) §3 |
| Alvo, área, duração | Sem AOE; target lido do caller ausente; `radius` é viés, não alcance; timer de renovação. | Esta ficha, seções 2–4 |
| Custos e aprendizagem | N/A: nenhum custo de mana/XP/Mastery nesta superfície. | Esta ficha, §7 |
| Integração e autoridade | Caller ausente → helper → `NeutralWizard` → física vanilla. | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode SHA-exato; runtime/caller e QA físico pendentes. | [dossiê](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) §3–5 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
