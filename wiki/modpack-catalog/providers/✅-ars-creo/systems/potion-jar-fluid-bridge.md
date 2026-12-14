# Potion Jar ↔ Create potion-fluid bridge

State: `SOURCE-PINNED 5.4.0 / ROUNDING QA PENDING`

Ars Creo registers NeoForge `Capabilities.FluidHandler.BLOCK` on the Ars Nouveau Potion Jar BlockEntityType, backed by `PotionTank`.

Exact conversion constants:

- Ars potion units -> mB: `2.5`;
- mB -> Ars potion units: `0.4`.

Capacity is `int(maxFill * 2.5)`. Fill/drain use ceiling when converting mB back into jar units. Only Create's Potion source fluid with `POTION_CONTENTS` accepted by the Ars jar is valid.

This is a capability adapter, not a second potion inventory. The Ars Potion Jar remains authority for potion type/count; Create/NeoForge fluid transport owns transfer requests.

Rounding at small transfer sizes and interaction with other fluid handlers require runtime QA.

## Engenharia causal para perks — 17/10/2026

**Proveniência:** mod ID `ars_creo`, JAR instalado documentado `ars_creo-1.21.1-5.4.0.jar`, SHA-1 `22a6afd4fbe76354acc9c1ba076c89a94d120d94`. Código da versão `5.4.0`: `baileyholl/Ars-Creo@6a99d36fab441653478fc49de8f28164f0894eb2` (**SOURCE_CAUSALITY**, sem equivalência binária completa nem QA do pack). Referência histórica de outubro com Ars Nouveau `5.13.1` e Create `6.0.10`. A revisão abaixo usa `5.14.0`. **Ars Creo não registra glyph próprio: +0 IDs novos.**

**Potion Jar ↔ Create — conversão transacional** — efeito do provider externo/integração Create, não nova raiz mágica.

| Eixo | Mecanismo no source pinado | Limite de perk |
|---|---|---|
| Capacidade/tipos | `PotionTank` representa `FluidTank` com capacity `(int)(jar.getMaxFill()×2.5)`; só aceita Create POTION source, `POTION_CONTENTS` presente e `jar.canAccept(...)`. FluidStack retornado deriva de `PotionFluidHandler.getFluidFromPotion(jar.getData(),...)`. | Não criar inventário BA ou novo tipo de poção; Jar Ars é authority. |
| Proporção | `POTION_TO_MB=2.5`, `MB_TO_POTION=0.4`; getFluidAmount faz cast int de jarAmount×2.5; preenchimento e remoção usam `Mth.ceil(mB×0.4)`. Ex.: pedido 1 mB corresponde a **1 unidade Ars** debitada/creditada, cujo equivalente nominal é 2.5 mB. | Rounding é source; não tratar conversão como 1:1 ou arredondamento simétrico. |
| Simulate fill | Simulação devolve `min(capacity,requested)` quando jar vazia, senão `min(capacity-getFluidAmount(),requested)`; não altera jar. | Sem prova de que execução consome a mesma quantidade que foi simulada. |
| Execute fill/observação | Com jar vazia: `amountToAdd=ceil(requested×0.4)` e `jar.add(data,amountToAdd)` então retorna **requested**; com conteúdo: calcula `filled=capacity-getFluidAmount` mas chama `jar.add(data,ceil(requested×0.4))` **antes** de reduzir `filled` se requested<filled. O corpo não limita amountToAdd pelo filled e `jar.add` retorna `void`. | ⚠️ possível discrepância de mB retornados vs unidades alteradas; os limites do host estão detalhados abaixo. Testar sem alegar duplicação/overflow comprovados. |
| Drain | drain(maxDrain) limita a getFluidAmount, obtém FluidStack e na execução chama `jar.remove(ceil(drained×0.4))`. Não há clamp negativo local para maxDrain (depende host). | ⚠️ teste atômico de 1,2,3,5 mB, SIMULATE/EXECUTE, cap e modo da máquina. |
| Segurança de automação | Capacidade é snapshot na construção do wrapper; não há papel de progressão/Target/Hitbox/DamageType. Alterações no jar ocorrem em entidades/fluido de terceiros. | ⛔ não adicionar perks de duplicação, storage externo ou refund no wrapper. |

**Âncoras verificáveis:** [PotionTank.java](https://github.com/baileyholl/Ars-Creo/blob/6a99d36fab441653478fc49de8f28164f0894eb2/src/main/java/com/hollingsworth/ars_creo/common/PotionTank.java#L14-L105) · [CreateCompat.java](https://github.com/baileyholl/Ars-Creo/blob/6a99d36fab441653478fc49de8f28164f0894eb2/src/main/java/com/hollingsworth/ars_creo/CreateCompat.java#L30-L49).

**Aceitação pendente:** Matriz (jar vazia, quase cheia, cheia, mistura incompatível; mB 1,2,3,4,5,capacity±1; simulate→execute, drain→fill, automação Create repetida); provar conservação das unidades e rejeição completa, sem física duplicada no RPG. O RPG Skill Tree não controla o runtime Ars/Create. **0 adapters homologados, +0 IDs de magia.**

## Nível 2 — revisão de 14/12/2026

[Escopo e evidência reproduzível](../EXACT-5.4.0-N2-SCOPE.md) para Ars Creo 5.4.0, Ars Nouveau 5.14.0, Create 6.0.10 e NeoForge 21.1.250. Os números após `@` indicam offsets JVM decimais no método citado.

**Leitura técnica** para Minecraft 1.21.1 e Java 21. A capacidade de `ars_nouveau:potion_jar` (@1293) traduz o estoque da jarra para fluido. **N/A** para autor de cast, alvos, dano, potência de efeito, duração, chance e cooldown. A transferência não aplica a poção. Uma mudança na conversão afeta simultaneamente armazenamento exposto e transporte, inclusive em automação sem jogador. Os offsets dos IDs referem-se a `BlockRegistry.<clinit>` do Ars Nouveau. O efeito em execução no modpack permanece **NÃO VERIFICADO**.

### Potion Jar — consumidor e volume efetivo

Em Ars Creo 5.4.0, `ArsCreo.registerCapability` @1–18 registra `Capabilities.FluidHandler.BLOCK` em `BlockRegistry.POTION_JAR_TYPE`. `lambda$registerCapability$1` @0–8 cria `new PotionTank(jar)` sem consultar a direção recebida. A quantidade e o tipo pertencem a `PotionJarTile` do Ars Nouveau 5.14.0. As fórmulas abaixo pressupõem estado regular, sem outra escrita durante a chamada, `0 ≤ A = currentFill ≤ 10 000` e pedido positivo `R` em mB.

* `PotionJarTile.getMaxFill` @0 retorna 10 000 unidades Ars. `PotionTank.<init>` @2–16 fixa a capacidade inicial `C = int(2,5 × 10 000) = 25 000 mB`. `getFluidAmount` @4–12 expõe `V(A) = floor(2,5 × A)`. `isEmpty` @4–15 testa `A ≤ 0`.
* `PotionTank.fill` @0–44 devolve zero para stack vazia ou inválida, antes de consultar a ação. `lambda$new$0` @1–10 testa `incoming.getFluid().isSame(AllFluids.POTION.getSource())`. `isFluidValid` @2–36 exige esse predicado, `POTION_CONTENTS` e `jar.canAccept(data,1)`. Em seguida `fill` @34–37 chama `canAccept(data,R)` com **o valor bruto em mB**, antes da conversão.
* `PotionJarTile.canAccept` @0–57 e `validContentTypeForJar` @0–25 recusam dados nulos e conteúdos para os quais `PotionContents.is` identifica `WATER` ou `MUNDANE`. Uma jarra vazia desbloqueada aceita o conteúdo válido sem testar a quantidade. Se houver conteúdo ou trava, exige `n ≤ 10 000 − A` e `PotionUtil.arePotionContentsEqual(data,jar.data)`. Esse helper @0–68 rejeita nulos e compara dois `HashSet<MobEffectInstance>` de `getAllEffects()` por `Set.equals`, sem comparar diretamente a cor, o ID da poção ou a ordem dos efeitos.
* Após as validações, `fill(SIMULATE)` @45–90 informa `min(C − V(A), R)` sem escrita. Em `EXECUTE` @91–194, `q = Mth.ceil(0,4 × R)` é calculado sobre o pedido. Se `A = 0`, chama `add(data,q)` @127 e retorna `R` @134. Com conteúdo, chama `add` @174 e informa `min(C − V(A), R)` usando o espaço anterior à adição. `PotionJarTile.add(PotionContents,int)` retorna `void`. Quando `A = 0`, atualiza os dados se diferentes ou vazios @0–33. Nos dois ramos grava `A' = min(10 000, A + q)` @36–78 e chama `updateBlock` @82, descartando o booleano @85.
* `PotionTank.drain(int, action)` @0–29 usa `D = min(R, V(A))`, sem limite inferior local. A stack é criada antes da remoção e somente `EXECUTE` com `D > 0` chama `remove(ceil(0,4 × D))` @31–55. `PotionJarTile.remove` @0–39 grava `A' = max(0, A − ceil(0,4 × D))`, limpa `data` ao zerar se destravada e chama `updateBlock`. A trava conserva o tipo ao esvaziar e permite retirada. `saveAdditional` @7–44 e `loadAdditional` usam `potionData`, `locked`, `currentFill`. `collectImplicitComponents` @5–59 emite `POTION_JAR` se travada ou se há quantidade não nula e dados diferentes de `EMPTY`.
* Tanto `getFluid` @4–14 quanto `drain` @19–26 reconstroem a saída como `BottleType.REGULAR`. Create 6.0.10, `PotionFluidHandler.getFluidFromPotion` @0–35, devolve fluido de água para `WATER` regular, condição excluída na entrada normal. Para os outros conteúdos, `PotionFluid.of` @4–37 grava a fonte de poção, o conteúdo e o tipo de frasco. A ponte não conserva um subtipo splash/lingering de entrada.

| Operação com conteúdo compatível | Retorno do handler | Efeito da execução na jarra e em V |
|---|---|---|
| `fill` com `A=0` destravada, `R=1` | 1 mB | 0 → 1 unidade, 0 → 2 mB |
| `fill` com `A=9 999`, `R=2` | 0 em ambos os modos | Falha no segundo `canAccept` porque 2 > 1, embora sobrem 3 mB nominais |
| `fill` com `A=9 999`, `R=1` | 1 mB | 9 999 → 10 000 unidades, 24 997 → 25 000 mB |
| `fill` com `A=0` destravada, `R=25 001` | Simular informa 25 000. Executar diretamente o mesmo pedido informa 25 001 | `q=10 001` limitado a 10 000 unidades, 0 → 25 000 mB |
| `drain(int)` com `A=2`, `R=1` | Stack de 1 mB | 2 → 1 unidade, 5 → 2 mB |

São resultados derivados do bytecode por chamada. O pedido acima da capacidade pressupõe um chamador que não reduza `R` após simular. Não há comprovação de duplicação, perda no circuito completo ou conservação física. Uma perk não pode creditar, reembolsar ou premiar pela quantidade retornada como se fosse a diferença de estoque.

### Drenagem tipada na rede Create

`FluidTank.<init>(int,Predicate)` @5–8 inicia o campo herdado `fluid` com `FluidStack.EMPTY`. `PotionTank` escreve na jarra sem atualizar esse campo. `FluidTank.getFluidInTank` @1 usa despacho virtual de `getFluid()`, mas `getSpace` @6 lê o campo, podendo informar toda a capacidade. A sobrecarga herdada `drain(FluidStack,action)` @0–28 compara o pedido com esse mesmo campo via `FluidStack.isSameFluidSameComponents`. Sem escrita externa no campo, um pedido de poção não vazia retorna `EMPTY` @18 e não alcança a drenagem numérica. Os hashes das duas classes do NeoForge 21.1.250 constam no [manifesto](../EXACT-5.4.0-N2-EVIDENCE.json).

Em `com.simibubi.create.content.fluids.FluidNetwork.tick`, @817–826 seleciona `SIMULATE` ou `EXECUTE`. @868–934 percorre tanques e tenta `drain(FluidStack,action)` se fluido e componentes coincidem. Se o resultado for vazio, @943–985 tenta `drain(int,action)` e compara novamente os componentes **depois** da chamada. Assim, a recusa tipada isolada não prova que a tubulação falhará. No destino, @1212–1237 chama `fill`, @1239–1278 contabiliza o retorno e @1301–1308 deduz o saldo para a próxima passagem. A QA deve distinguir chamada direta, rede Create e outros handlers e comparar o estoque em ambas as pontas. `mutating_hook=NOT_VERIFIED`, `NO_MUTATION`, `physical_qa=NOT_TESTED`.

## Certificação técnica estática — 29/11/2026

**Estado:** ✅ contrato técnico estático concluído para o recorte desta família; ⚠️ arredondamento/conservação em runtime pendente.

- **Grau:** `PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY`.
- **Artefato:** `ars_creo-1.21.1-5.4.0.jar`, mod ID `ars_creo`, v5.4.0, SHA-1 `22a6afd4fbe76354acc9c1ba076c89a94d120d94`; source `baileyholl/Ars-Creo@6a99d36fab441653478fc49de8f28164f0894eb2`.
- **Evidência reproduzível:** [EXACT-BINARY-SYSTEMS-5.4.0.md](../EXACT-BINARY-SYSTEMS-5.4.0.md) registra classes, métodos, offsets `javap` e comandos; a cadeia causal permanece ancorada na [matriz](../PERK-CAUSAL-ENGINEERING-MATRIX-5.4.0.md) e na [auditoria](../TECHNICAL-AUDIT.md).
- **Ledger:** entrada `✅-ars-creo/systems/potion-jar-fluid-bridge.md` em [PERK-READY-CERTIFICATIONS.json](../../../meta/PERK-READY-CERTIFICATIONS.json).
- **Limites:** `mutating_hook=NOT_VERIFIED`, `mutation=NO_MUTATION`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`; config efetiva, execução conjunta de Ars 5.14.0 e Create 6.0.10 e Survival sem teste físico. O certificado individual cobre esta família. A prova de escopo do provider é separada.
- **Limite material específico:** `2.5`/`0.4` e `Mth.ceil` são do wrapper; a jar Ars continua authority de identidade/quantidade. Diferença entre mB reportados e unidades aplicadas é hipótese condicionada a `canAccept`/`add`, não duplicação comprovada.
