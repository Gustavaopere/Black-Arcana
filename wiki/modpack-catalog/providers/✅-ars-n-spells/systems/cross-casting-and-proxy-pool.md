# Cross-Casting and Proxy Pool

## Evidence boundary

The [3.3.4 physical binary proof](../EXACT-BINARY-RITUALS-3.3.4.md) ([CI #38336011675](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38336011675)) **✅ confirms** pool size 8, prefix `ars_n_spells:ars_cross_`, and Iron's-conditional registrar bootstrap. **Eight transport-only slots add zero standalone magic actions.** Payload/cast/payment behavior below remains 3.3.0 source baseline and is not proven by this registry audit.

## Finite native-wheel proxy pool

With Iron's Spellbooks present, the baseline registers eight real Iron's `AbstractSpell` objects:

- `ars_n_spells:ars_cross_1`
- `ars_n_spells:ars_cross_2`
- `ars_n_spells:ars_cross_3`
- `ars_n_spells:ars_cross_4`
- `ars_n_spells:ars_cross_5`
- `ars_n_spells:ars_cross_6`
- `ars_n_spells:ars_cross_7`
- `ars_n_spells:ars_cross_8`

`CrossModSpellComponents.PROXY_POOL_SIZE` is **8** at the source baseline.

These registry objects are infrastructure. A bound Ars spell claims a proxy slot so Iron's native wheel can resolve a legitimate registered id; the actual spell recipe/payload remains serialized Ars data associated with the carrier/book entry.

## Semantic count

- Real Iron's registry objects contributed for proxy transport: **8 baseline objects**.
- Distinct standalone semantic spells represented by the fixed proxy identities themselves: **0**.
- Maximum distinct Ars entries representable in one native Iron's wheel through this pool at the baseline: **8**.

The same proxy id may represent different serialized Ars payloads on different carriers/books; counting `ars_cross_3` as a fixed offensive spell would therefore destroy causal identity.

## Accounting boundary

The baseline source explicitly treats the proxy as a zero-cost/placeholder transport identity whose real cost, school and cooldown belong to the delegated Ars cast. Provider-side accounting avoids attributing ordinary Iron's affinity/cooldown/progression/mana to the placeholder as though it were the actual payload.

Black Arcana must preserve the same causal distinction:

1. one user action selects one bound Ars payload;
2. Iron's native wheel resolves a proxy transport id;
3. Ars 'n' Spells delegates to the Ars cast pipeline;
4. resource/school/cooldown outcome belongs to the provider-routed real cast;
5. Black Arcana must not create a second cast/proc because it observed both proxy and delegated payload.

## Network and authority rule

A client-selected wheel entry is not authority for cost, payload, progression or success. Any Black Arcana integration must consume a verified server/provider result and must not introduce a second C2S path that bypasses Ars 'n' Spells carrier/proxy validation.

If no safe 3.3.4 hook exists to correlate proxy and delegated cast identities, integration remains fail-closed rather than risking double processing.

## Contrato técnico estático — certificação 3.4.5 (artefato SHA-exato)

Artefato: `ars_n_spells-3.4.5.jar`, SHA-1 `d11957e862798c47b41fb0cee175bf3e4ef57676`, SHA-256 `646560ae1eec91af1886fe1963efb0a7e26df443b4fe7fa0099abb3f57a71cd7`. Evidência agregada: [EXACT-BINARY-3.4.5.md](../EXACT-BINARY-3.4.5.md). As seções 3.3.4/3.3.3 acima são histórico superado e não sustentam esta certificação.
1. **Identidade e proveniência:** raiz semântica `com.otectus.arsnspells.spell.CrossCastingHandler`, com transporte nativo em `spell.irons.ArsCrossProxyRegistry`; provider `ars_n_spells` 3.4.5 SHA-exato. Não é uma família de oito magias: `POOL_SIZE = 8` e os IDs `ars_cross_1..8` são slots de proxy no wheel nativo de Iron's.

2. **Ativação, causalidade e condições:** `CrossCastingHandler.serverHandleCast(ServerPlayer,ItemStack,InteractionHand,Action,UUID[,CastTargetHint])` é o ponto servidor; `onRightClickItem`/`onRightClickBlock` são gatilhos de cliente. `NetworkRequestGuard` aplica `network_request_rate_per_second` default `10` (faixa `1..20`) e `network_request_burst` default `4` (faixa `1..20`), com IDs repetidos ignorados por 60 s. `cross_cast_blacklist` filtra portadores.

3. **Efeitos primários e secundários:** delega o cast ao resolvedor Ars ou ao host Iron's conforme `CrossSpellType`, usando `castArsSpell(...)`/`castIronsSpell(...)`. Efeitos finais pertencem ao host; o proxy apenas transporta o pedido. Não há dano próprio, projétil próprio ou efeito duplicado.

4. **Parâmetros e fórmulas exatos:** `ArsCrossProxyRegistry.POOL_SIZE = 8` (campo `public static final int`, bytecode). `spellId(int)` gera `ars_cross_<n>` no namespace `ars_n_spells`. `cross_cast_cost_multiplier` default `1.25`, faixa `0.5..5.0` (javap 2060–2065), aplicado ao custo antes da dedução pela rota `BridgeManager`. `max_ars_cross_spells_per_irons_spellbook` default `-1`, faixa `-1..64`, limitado a 8 pela callsite `effectiveProxyCeiling`.

5. **Grafo técnico e consumidores:** `CrossCastingHandler` → `CrossModSpell`/`CrossSpellType` → `CastTargetResolver`/`ValidatedCastTarget` → `ArsCastDispatcher` ou `castIronsSpell` → `BridgeManager`/`casting.QuoteService` → host. `onArsSpellCost(SpellCostCalcEvent)` participa do custo; `ArsCrossProxyHiding` oculta scrolls de proxy em criativo. Componentes da mesma raiz (3.4.5): `CrossCastValidator`/`CrossCastContext`/`CastValidationScope`/`CarrierFingerprint`/`CrossCastTrace`/`CrossCastRequestPayload`/`NetworkRequestGuard` (admissão/validação/rastreamento), `ArsCrossProxySpell` + `ProxyCarrierResolver` (cast nativo do slot proxy Iron's -> `CrossCastingHandler.castArsSpell`) e `CrossModSpellComponents`/`CrossModSpellList`/`PreservingRecordCodec`/`IronsSpellLookup` (estado/codificação/lookup). `MixinIronsCastValidation` envolve `AbstractSpell.canBeCastedBy` em `CastValidationScope` (bypass de mana só na checagem). Todos pertencem a esta raiz semântica única (cross-cast/proxy pool), sem ficha separada.

6. **Autoria, estado e persistência:** o portador carrega `CrossModSpell` em NBT (`encodeArsSpell`/`decodeArsSpell`, `ModDataComponents`); o pedido de rede carrega UUID de correlação. Estado de sessão e sincronização dependem do host e não foram estendidos (`NÃO VERIFICADO`).

7. **Interoperabilidade e design de perks:** pontos observáveis são `serverHandleCast`, `onArsSpellCost`, o `POOL_SIZE` e os limites de rede. Perks devem ler o resultado do host, não re-executar cast nem recontar os 8 proxies como magias. `NO_MUTATION`/fail-closed até boundary real homologado.

8. **Validação e pendências:** `javap -classpath <jar> -p -s -c com.otectus.arsnspells.spell.CrossCastingHandler` e `...spell.irons.ArsCrossProxyRegistry` (`POOL_SIZE = 8` confirmado); `AnsConfig` 3.4.5. Config efetiva, latência e QA multiplayer `NOT_TESTED`.

**Estados separados:** ✅ contrato estático 3.4.5 no JAR exato; ⚠️ config efetiva da instalação `NÃO VERIFICADO`; ⚠️ hook mutador `NOT_VERIFIED` / `NO_MUTATION` / fail-closed; ⚠️ QA físico `NOT_TESTED`; ⛔ implementação/adapter na `main` não reivindicada. Autoauditoria não é revisão independente.
