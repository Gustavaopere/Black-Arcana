# Lock On Ray

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:lock_on_ray` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | N/A — cast data, curva, laser e pacotes pertencem à raiz |
| Escola | `SchoolRegistry.HOLY_RESOURCE` (Holy) |
| Raridade mínima declarada | `LEGENDARY` |
| Níveis declarados | 1–3 (`setMaxLevel(3)`) |
| Tipo de cast | `CONTINUOUS` |
| Cooldown declarado | `12.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=15`, `manaCostPerLevel=5`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.lockonray.LockOnRay` |
| Auxiliares da mesma raiz | `LockOnRayCastData`, `LockOnRayCurve`, `LockOnRayLaserEntity`, `LockOnRayEvents`, `LockOnRayTrailRenderEvent`, `SyncTargetingDataPacket`, `DamageMultiplierKey.LOCK_ON_RAY` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` (faixa `[0, Integer.MAX_VALUE]`) é limite de config do servidor, não duração desta magia.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("lock_on_ray", LockOnRay::new)` |
| Config | `LEGENDARY`, nível 3, cooldown `12.0`, `HOLY_RESOURCE`, `CastType.CONTINUOUS` |
| Coeficientes | `<init>`: `baseSpellPower=200`, `spellPowerPerLevel=50`, `baseManaCost=15`, `manaCostPerLevel=5`, `castTime=100` |
| Dano | `getSpellPower/100 * damageMultiplier(LOCK_ON_RAY)` |
| Trava | `CombatTools.findLookCombatTarget(caster, 48.0, 1.0)`; alvo nulo falha o pré-cast |
| Disparo | `++elapsedTicks >= 20 && (elapsedTicks-20) % 4 == 0` |
| Origem do laser | `eye + (0,-0.4,0) + look*0.5` |
| Interrupção | `canBeInterrupted=false` com `NETHERITE_SWINGCAST_STAFF` ou `CONCENTRATION_AMULET` |
| Laser | `LIFETIME=40`; `arrivalTicks=5+round(offset.length()/16.0)` |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/ac10_evidence/javap1011_ac10.txt` (53 classes, 1.219.665 bytes, EXIT=0, SHA-256 `AD16D420D22C80425B69204A2A27273F12BC26E682AB67091B9AE8403944D9F6`) e `scratch/ac10_evidence/javap1011_ac10_aux.txt` (144.421 bytes, EXIT=0, SHA-256 `76FC059F3B5EA0431B2E8CAD7DE16AAA56E390455C739626247E5DB29E590A7E`); segunda passa com `-constants` em `scratch/ac10_evidence/javap1011_ac10_second_pass.txt` (333.041 bytes, EXIT=0, SHA-256 `54E85BA9701F5B30C24F2440AF945BD456EA2825444F7CEF67CBBDFE67972735`). Decompilação de apoio: Vineflower 1.12.0: `scratch/ac10_sources.txt` (44 fontes, 322.229 bytes, SHA-256 `9F291084D4EC6234302E594B8CC7B03D600DAF0444F3BE11C2BD48A36B4514C4`), com fontes individuais em `scratch/vf_apprentice1011_ac10`. Em divergência, o bytecode prevalece. O ID textual `lock_on_ray` foi confirmado como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos e permanecem `NÃO VERIFICADOS`.

## 3. Casting / execução

1. O pré-cast limpa dados antigos, trava um alvo em `48` blocos e grava `LockOnRayCastData`; sem alvo, envia erro e retorna `false`.
2. `onServerPreCast` resolve o alvo e envia `SyncTargetingDataPacket` ao jogador.
3. Cada tick de cast verifica se o alvo continua válido; se inválido, `cancel()` limpa o estado e interrompe o cast.
4. A partir do tick 20 e a cada 4 ticks, `tickAndShouldFire()` cria `LockOnRayLaserEntity` na origem deslocada.
5. A conclusão limpa o alvo; o laser resolve o dano na entidade, com apresentação por curva/pacote de rastro.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | `LivingEntity` resolvida pela trava de olhar em `48` blocos |
| Filtro | `CombatTools.findLookCombatTarget(caster,48.0,1.0)`; alvo nulo rejeita o cast |
| Área | sem AOE; laser guiado até o alvo travado |
| Dano / tipo de dano | `power/100 * LOCK_ON_RAY`; tipo de dano da raiz |
| Tempo | cast `100` ticks; primeiro disparo no tick `20`, repetição a cada `4` ticks |
| Persistência | alvo em `LockOnRayCastData`; laser por `40` ticks |

## 5. Resultado

- Nicho ocupado: raio contínuo com trava persistente e pulsos periódicos, não feixe contínuo de dano.
- O dano é aplicado por laser separado; a raiz apenas escolhe alvo e cadência.
- Sem cura, AOE ou area denial (`N/A` com justificativa: feixe pontual travado).

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `200 + 50*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Dano | `power/100 * LOCK_ON_RAY`; default `1.0`, faixa `[0.1,10.0]`; instalado **NÃO VERIFICADO** |
| Trava / alcance | `findLookCombatTarget(...,48.0,1.0)` |
| Cadência | primeiro disparo em `20` ticks; intervalo `4` ticks |
| Mana | `15 + 5*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Cooldown | `12.0` s declarado; efetivo **NÃO VERIFICADO** |
| Cast time | `100` ticks no construtor, com `CastType.CONTINUOUS` |

## 7. Possibilidades de perks

- **A — atributo nativo:** parâmetros respondem a `getSpellPower`, nível e aos multiplicadores declarados pelo host; valores efetivos dependem de config/atributos não verificados.
- **B — callback verificado:** os call sites listados pertencem à raiz/auxiliares observados; não são hook externo de mutação homologado.
- **C — adapter condicionado:** alterar dano, contagem, geometria ou estado de movimento exigiria substituir raiz/entidade/runtime com risco de duplicar disparos, cura ou transição. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`pré-cast trava alvo em 48 → sync → tick >=20 e a cada 4 dispara laser → laser chega em 5+round(offset/16) ticks e aplica dano → conclusão limpa trava`.

## 9. Concepção de nova magia

Assinatura ocupada: laser travado com pulsos fixos e exceções de interrupção por item/Curio. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `LEGENDARY/3/12.0`, `HOLY_RESOURCE`, `CONTINUOUS`, `200/50/15/5/100`, dano `power/100*LOCK_ON_RAY`, trava `48/1.0`, cadência `20+4k`, origem `eye-0.4Y+look*0.5`, exceções de interrupção, `LIFETIME=40` e `arrivalTicks=5+round(offset/16)` confirmados no artefato 1.0.1.1.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ este lote cobre as dez raízes restantes do recorte observado; o universo integral do provider permanece `NÃO VERIFICADO` e `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

`raiz → LockOnRayCastData/LockOnRayEvents → LockOnRayLaserEntity/LockOnRayCurve → SyncTargetingDataPacket`.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
