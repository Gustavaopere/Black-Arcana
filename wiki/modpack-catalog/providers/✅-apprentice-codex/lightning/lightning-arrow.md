# Lightning Arrow

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:lightning_arrow` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | N/A — flight, colisão, entidade e pacote de impacto pertencem à raiz |
| Escola | `SchoolRegistry.LIGHTNING_RESOURCE` (Lightning) |
| Raridade mínima declarada | `UNCOMMON` |
| Níveis declarados | 1–10 (`setMaxLevel(10)`) |
| Tipo de cast | `LONG` |
| Cooldown declarado | `8.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=40`, `manaCostPerLevel=10`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.lightningarrow.LightningArrow` |
| Auxiliares da mesma raiz | `LightningArrowEntity`, `LightningArrowFlight`, `LightningArrowCollision`, `LightningArrowImpactPacket`, `EntityRegistry.LIGHTNING_ARROW`, `DamageMultiplierKey.LIGHTNING_ARROW` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` (faixa `[0, Integer.MAX_VALUE]`) é limite de config do servidor, não duração desta magia.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("lightning_arrow", LightningArrow::new)` |
| Config | `UNCOMMON`, nível 10, cooldown `8.0`, `LIGHTNING_RESOURCE`, `CastType.LONG` |
| Coeficientes | `<init>`: `baseSpellPower=1000`, `spellPowerPerLevel=200`, `baseManaCost=40`, `manaCostPerLevel=10`, `castTime=30` |
| Dano | `getSpellPower/100 * damageMultiplier(LIGHTNING_ARROW)` |
| Alcance | `getRange()=64.0`; origem `eye+forward+(0,-0.4,0)` |
| Voo | `LightningArrowFlight.SPEED=5.0`; NBT `X/Y/Z/DX/DY/DZ/Speed/Range/Seed` |
| Entidade | `TRAIL_TICKS=4`, `noGravity/noPhysics`; `STOP_TICKS=1` e descarte em `age>=4` |
| Colisão | `RADIUS=1.0`, `EPSILON=1.0E-7`; AABB `inflate(1.0)`; `hitTargets` por UUID |
| Rede | pacote de impacto em raio `96.0`; culling usa `traveledDistance-20` e `inflate(1.0)` |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/ac10_evidence/javap1011_ac10.txt` (53 classes, 1.219.665 bytes, EXIT=0, SHA-256 `AD16D420D22C80425B69204A2A27273F12BC26E682AB67091B9AE8403944D9F6`) e `scratch/ac10_evidence/javap1011_ac10_aux.txt` (144.421 bytes, EXIT=0, SHA-256 `76FC059F3B5EA0431B2E8CAD7DE16AAA56E390455C739626247E5DB29E590A7E`); segunda passa com `-constants` em `scratch/ac10_evidence/javap1011_ac10_second_pass.txt` (333.041 bytes, EXIT=0, SHA-256 `54E85BA9701F5B30C24F2440AF945BD456EA2825444F7CEF67CBBDFE67972735`). Decompilação de apoio: Vineflower 1.12.0: `scratch/ac10_sources.txt` (44 fontes, 322.229 bytes, SHA-256 `9F291084D4EC6234302E594B8CC7B03D600DAF0444F3BE11C2BD48A36B4514C4`), com fontes individuais em `scratch/vf_apprentice1011_ac10`. Em divergência, o bytecode prevalece. O ID textual `lightning_arrow` foi confirmado como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos e permanecem `NÃO VERIFICADOS`.

## 3. Casting / execução

1. `onCast` cria `LightningArrowEntity` no servidor com origem deslocada, direção do olhar, alcance `64` e dano calculado.
2. O flight guarda posição, direção, velocidade `5.0`, alcance e seed; todos esses campos são serializados em NBT.
3. A entidade viaja sem gravidade e sem colisão física padrão; a colisão é resolvida por varredura geométrica própria.
4. Cada alvo atingido é registrado por UUID para evitar aplicação duplicada; o impacto dispara o pacote de cliente.
5. `stop()` marca `STOP_TICKS=1` e a entidade é descartada no quarto tick.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | entidade válida no segmento de voo até `64` blocos |
| Filtro | `hitTargets` por UUID dentro da varredura de colisão da raiz |
| Área | varredura tubular com raio `1.0` e `EPSILON=1.0E-7`; visual de impacto em raio `96.0` |
| Dano / tipo de dano | `power/100 * LIGHTNING_ARROW`; tipo de dano da raiz |
| Tempo | cast `30` ticks; voo com rastro de `4` ticks e parada em `1` tick |
| Persistência | flight serializado em NBT; entidade transitória |

## 5. Resultado

- Nicho ocupado: flecha de relâmpago de voo rápido e colisão geométrica dedicada.
- O pacote de impacto cobre apresentação em raio amplo; o dano permanece pontual por alvo atingido.
- Sem AOE persistente, cura ou invocação (`N/A` com justificativa: projétil de impacto único).

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `1000 + 200*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Dano | `power/100 * LIGHTNING_ARROW`; default `1.0`, faixa `[0.1,10.0]`; instalado **NÃO VERIFICADO** |
| Alcance / velocidade | `64.0` blocos; `SPEED=5.0` |
| Colisão | raio `1.0`, epsilon `1.0E-7`, AABB inflada `1.0` |
| Mana | `40 + 10*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Cooldown | `8.0` s declarado; efetivo **NÃO VERIFICADO** |
| Cast time | `30` ticks no construtor, com `CastType.LONG` |

## 7. Possibilidades de perks

- **A — atributo nativo:** parâmetros respondem a `getSpellPower`, nível e aos multiplicadores declarados pelo host; valores efetivos dependem de config/atributos não verificados.
- **B — callback verificado:** os call sites listados pertencem à raiz/auxiliares observados; não são hook externo de mutação homologado.
- **C — adapter condicionado:** alterar dano, contagem, geometria ou estado de movimento exigiria substituir raiz/entidade/runtime com risco de duplicar disparos, cura ou transição. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`onCast cria flight SPEED=5 → varredura RADIUS=1.0 com dedupe por UUID → impacto/pacote → STOP_TICKS=1 → descarte no tick 4`.

## 9. Concepção de nova magia

Assinatura ocupada: projétil elétrico rápido com colisão own-derived e pacote de impacto separado. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `UNCOMMON/10/8.0`, `LIGHTNING_RESOURCE`, `LONG`, `1000/200/40/10/30`, dano `power/100*LIGHTNING_ARROW`, alcance `64`, `SPEED=5.0`, NBT completo, `TRAIL_TICKS=4`, `RADIUS=1.0`, `EPSILON=1.0E-7`, `STOP_TICKS=1` e raio de pacote `96.0` confirmados no artefato 1.0.1.1.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ este lote cobre as dez raízes restantes do recorte observado; o universo integral do provider permanece `NÃO VERIFICADO` e `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

`raiz → LightningArrowEntity/LightningArrowFlight → LightningArrowCollision → LightningArrowImpactPacket`.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
