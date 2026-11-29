# Bloody Arrow

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:bloody_arrow` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | N/A — não declara interface adicional; flecha, orbes e posicionamento pertencem à raiz |
| Escola | `SchoolRegistry.BLOOD_RESOURCE` (Blood) |
| Raridade mínima declarada | `UNCOMMON` |
| Níveis declarados | 1–10 (`setMaxLevel(10)`) |
| Tipo de cast | `LONG` |
| Cooldown declarado | `8.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=35`, `manaCostPerLevel=5`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.bloodyarrow.BloodyArrow` |
| Auxiliares da mesma raiz | `BloodyArrowEntity`, `BloodyArrowOrbEntity`, `BloodOrbPlacement`, `EntityRegistry.BLOODY_ARROW`, `DamageMultiplierKey.BLOODY_ARROW` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` (faixa `[0, Integer.MAX_VALUE]`) é limite de config do servidor, não duração desta magia.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("bloody_arrow", BloodyArrow::new)` |
| Config | `UNCOMMON`, nível 10, cooldown `8.0`, `BLOOD_RESOURCE`, `CastType.LONG` |
| Coeficientes | `<init>`: `baseSpellPower=800`, `spellPowerPerLevel=150`, `baseManaCost=35`, `manaCostPerLevel=5`, `castTime=30` |
| Dano da flecha | `getSpellPower/100 * ApprenticeCodexServerConfig.damageMultiplier(BLOODY_ARROW)` |
| Orbes | `getOrbCount = 3 + spellLevel/2`; cura por orbe `getDamage*0.05` |
| Origem | `eye + forward + (0,-0.4,0)`; direção `getLookAngle()` |
| Flecha | `SPEED=2.5`, `LIFETIME=200`; sem gravidade até `tickCount==11`, depois `deltaMovement + (0,-0.05,0)` |
| Orbes | `200 + random.nextInt(41)` ticks; opacidade `clamp((expiresAt-gameTime-partialTick)/12,0,1)` |
| Solo | `BloodOrbPlacement`: âncora com profundidade `32`, fallback no caster profundidade `4`; varredura de raio até `0.75` em passos `0.5`, amostra `+1.25Y` |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/ac10_evidence/javap1011_ac10.txt` (53 classes, 1.219.665 bytes, EXIT=0, SHA-256 `AD16D420D22C80425B69204A2A27273F12BC26E682AB67091B9AE8403944D9F6`) e `scratch/ac10_evidence/javap1011_ac10_aux.txt` (144.421 bytes, EXIT=0, SHA-256 `76FC059F3B5EA0431B2E8CAD7DE16AAA56E390455C739626247E5DB29E590A7E`); segunda passa com `-constants` em `scratch/ac10_evidence/javap1011_ac10_second_pass.txt` (333.041 bytes, EXIT=0, SHA-256 `54E85BA9701F5B30C24F2440AF945BD456EA2825444F7CEF67CBBDFE67972735`). Decompilação de apoio: Vineflower 1.12.0: `scratch/ac10_sources.txt` (44 fontes, 322.229 bytes, SHA-256 `9F291084D4EC6234302E594B8CC7B03D600DAF0444F3BE11C2BD48A36B4514C4`), com fontes individuais em `scratch/vf_apprentice1011_ac10`. Em divergência, o bytecode prevalece. O ID textual `bloody_arrow` foi confirmado como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos e permanecem `NÃO VERIFICADOS`.

## 3. Casting / execução

1. `onCast` executa somente no servidor e cria `BloodyArrowEntity` com dano, contagem de orbes e cura já calculados.
2. A origem é deslocada para frente e `0.4` abaixo dos olhos; a direção é a mesma do olhar do caster.
3. A flecha viaja sem gravidade até o tick 11; depois recebe aceleração vertical negativa constante.
4. No impacto ou ao expirar, a flecha gera orbes: `orbCount*2` se o alvo morreu no impacto, senão `orbCount`.
5. Cada orbe escolhe uma posição de solo validada e cura o caster por `CombatTools.applySpellHealing(..., SchoolRegistry.BLOOD)` quando coletado.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | entidade atingida pela flecha; orbes curam o caster ao serem coletados |
| Filtro | validade de combate resolvida no impacto da entidade; a raiz não declara filtro próprio |
| Área | flecha pontual; orbes dispersos em posições de solo próximas do impacto |
| Dano / tipo de dano | `power/100 * BLOODY_ARROW`; cura por orbe `dano*0.05` |
| Tempo | cast `30` ticks; flecha até `200` ticks; orbe `200–240` ticks |
| Persistência | entidades em memória; sem NBT próprio demonstrado na raiz |

## 5. Resultado

- Flecha de sangue com cura dependente de orbes coletados no solo, não cura imediata na raiz.
- A morte do alvo dobra a quantidade de orbes; a contagem base escala com nível inteiro.
- Sem invocação permanente, área persistente ou efeito de status (`N/A` com justificativa: fluxo de flecha + orbes).

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `800 + 150*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Dano | `power/100 * BLOODY_ARROW`; default `1.0`, faixa `[0.1,10.0]`; instalado **NÃO VERIFICADO** |
| Orbes / cura | `3 + level/2` orbes; cura por orbe igual a `dano*0.05` |
| Velocidade / vida | flecha `2.5`, `200` ticks; orbe `200 + random.nextInt(41)` ticks |
| Mana | `35 + 5*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Cooldown | `8.0` s declarado; efetivo **NÃO VERIFICADO** |
| Cast time | `30` ticks no construtor, com `CastType.LONG` |

## 7. Possibilidades de perks

- **A — atributo nativo:** parâmetros respondem a `getSpellPower`, nível e aos multiplicadores declarados pelo host; valores efetivos dependem de config/atributos não verificados.
- **B — callback verificado:** os call sites listados pertencem à raiz/auxiliares observados; não são hook externo de mutação homologado.
- **C — adapter condicionado:** alterar dano, contagem, geometria ou estado de movimento exigiria substituir raiz/entidade/runtime com risco de duplicar disparos, cura ou transição. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`onCast cria flecha → flecha sem gravidade até tick 11 → impacto gera orbes (x2 se matou) → orbes validam solo e curam 5% do dano cada`.

## 9. Concepção de nova magia

Assinatura ocupada: projétil de sangue com coleta de orbes e cura proporcional ao dano entregue. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `UNCOMMON/10/8.0`, `BLOOD_RESOURCE`, `LONG`, `800/150/35/5/30`, dano `power/100*BLOODY_ARROW`, `3+level/2` orbes, cura `dano*0.05`, origem deslocada, `SPEED=2.5`, `LIFETIME=200`, gravidade após tick 11, dobra de orbes ao matar e geometria de solo confirmados no artefato 1.0.1.1.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ este lote cobre as dez raízes restantes do recorte observado; o universo integral do provider permanece `NÃO VERIFICADO` e `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

`raiz → BloodyArrowEntity → BloodyArrowOrbEntity/BloodOrbPlacement → cura SchoolRegistry.BLOOD`.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
