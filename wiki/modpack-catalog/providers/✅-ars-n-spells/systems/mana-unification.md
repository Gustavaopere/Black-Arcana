# Mana Unification

## Evidence boundary

This page preserves the detailed Ars 'n' Spells NeoForge 1.21.1 **3.3.0 source baseline** at `otectus/ars-n-spells@a9930223c96806e5d748ea69d02f9a32cab62de9`, with later release boundaries layered on top. The physical pack now runs `ars_n_spells-3.3.4.jar`; public source reaches 3.3.3, while 3.3.4 payment ownership is publisher-release-bounded.

Exact 3.3.4 internal routing/payment signatures are not claimed without binary/source parity evidence.

## Five provider-owned modes

The NeoForge baseline defines:

| Mode | Config name | Baseline role |
|---|---|---|
| `ISS_PRIMARY` | `iss_primary` | Iron's pool is primary |
| `ARS_PRIMARY` | `ars_primary` | Ars pool is primary |
| `HYBRID` | `hybrid` | provider-defined shared/unified pool behavior |
| `SEPARATE` | `separate` | separate pools with provider-defined dual-cost handling |
| `DISABLED` | `disabled` | no mana unification |

At the source baseline `ISS_PRIMARY`, `ARS_PRIMARY` and `HYBRID` are classified by the provider as shared-pool modes. `SEPARATE` is the dual-cost mode.

## Settlement authority

The official NeoForge 3.3.0 release commit documents major correctness hardening around cross-cast cost settlement:

- cost quotes are repeatable and are not charged during quote calculation;
- a cast uses one immutable quote and commits it once at the native payment boundary;
- carrier type determines book-versus-scroll billing semantics instead of trusting serialized cast-source metadata;
- cross-casting reports the real delegated Ars resolver result;
- routing state is published as one provider snapshot rather than independently drifting mode fields.

These are provider contracts, not Black Arcana algorithms to reproduce.

## Black Arcana boundary

Black Arcana must not create:

- another generic Ars↔Iron's combined mana pool;
- another conversion ratio ledger for the same casts;
- another dual-cost debit in `SEPARATE` mode;
- an independent refund after the provider has committed;
- a second max-mana synchronization path;
- a UI-derived assumption about which pool is authoritative.

For a cast routed by Ars 'n' Spells, resource facts must come from an explicit verified provider boundary or from the provider's settled outcome. Similar-looking mana values are not permission to recompute the transaction.

Black Arcana's own Corruption, Strain and Arcane Danger remain separate channels and must never be collapsed into Ars 'n' Spells mana.
## Current 3.3.4 payment boundary

The exact 3.3.4 publisher release states that native cast payment ownership is consolidated at the final host cast lifecycle, with replaced native debit suppressed, final cost listeners running once, shared effect/channel/scroll/cooldown lifecycle, and measured debit/refund recovery. Black Arcana must therefore treat provider payment settlement as authoritative and must not re-debit Ars/Iron's resources for the same routed cast. Exact internal hook signatures remain fail-closed.

## Contrato técnico estático — certificação 3.4.5 (artefato SHA-exato)

Artefato: `ars_n_spells-3.4.5.jar`, SHA-1 `d11957e862798c47b41fb0cee175bf3e4ef57676`, SHA-256 `646560ae1eec91af1886fe1963efb0a7e26df443b4fe7fa0099abb3f57a71cd7`. Evidência agregada: [EXACT-BINARY-3.4.5.md](../EXACT-BINARY-3.4.5.md). As seções 3.3.4/3.3.3 acima são histórico superado e não sustentam esta certificação.
1. **Identidade e proveniência:** raiz `com.otectus.arsnspells.bridge.BridgeManager` com `config.ManaUnificationMode`; provider `ars_n_spells` 3.4.5 SHA-exato. A unificação é do provider, não do Black Arcana.

2. **Ativação, causalidade e condições:** `enable_mana_unification` default `true` (javap 943–946). Modos declarados: `iss_primary`, `ars_primary`, `hybrid`, `separate`, `disabled`. `BridgeManager.Routing` publica uma snapshot única de rota; `ModeChangeCleanup` e `AnsFeatureCleanup` limpam estado ao trocar de modo. `hybrid_mana_bar` default `irons` (`ars` alternativo) afeta apenas apresentação.

3. **Efeitos primários e secundários:** roteia custos e créditos de mana entre os pools nativos conforme o modo, incluindo conversão e splitting em `separate`. Efeitos finais de mana pertencem aos hosts; o bridge não cria terceiro pool.

4. **Parâmetros e fórmulas exatos:** `conversion_rate_ars_to_iron` e `conversion_rate_iron_to_ars` default `1.0`, faixa `0.01..10.0` (javap 1005–1019). `dual_cost_ars_percentage` e `dual_cost_iss_percentage` default `0.5`, faixa `0..1` (javap 1048–1062). `default_max_mana` default `100.0`, faixa `1..100000`, usado apenas como fallback quando o nativo não informa valor (javap 1079–1084).

5. **Grafo técnico e consumidores:** `BridgeManager.getBridge()` → `IManaBridge` (`ArsNativeBridge`, `IronsBridge`, `ManaRegenBridge`) → `NativeManaAccess`/`NativeManaSync` → pools nativos. `ManaTrace` registra débitos; `SharedPoolCeiling` limita pools compartilhados; `casting.CastLedger` consome a mesma rota para assentamento de custo. Hooks de enforcement 3.4.5: `mixin.ars.MixinManaCapability` e `mixin.ars.MixinManaRegenTick` (lado Ars, com `ArsRegenTickScope`/`ArsManaDisplay`) e `mixin.irons.MixinIronsMagicDataMana`/`MixinIronsManaRegen` (lado Iron's, com `IronsRegenScope`/`NativeManaAccess`), mais `AnsModifierIdentities`/`ModeChangeCleanup` para limpeza determinística de modificadores.

6. **Autoria, estado e persistência:** rota é server-owned e publicada como snapshot; mudanças de modo acionam limpeza. Sincronização de barra e estado de cliente são apresentação; persistência de config efetiva não foi verificada (`NÃO VERIFICADO`).

7. **Interoperabilidade e design de perks:** taxas e percentuais são parâmetros de leitura legítimos. Black Arcana não deve criar pool combinado, segunda tabela de conversão, segundo débito em `separate` ou refund após commit do provider. `NO_MUTATION`/fail-closed.

8. **Validação e pendências:** `javap -classpath <jar> -p -s -c -constants com.otectus.arsnspells.bridge.BridgeManager`; `AnsConfig` 3.4.5 linhas citadas; dossiê 3.4.5. Config efetiva da instalação e medição de mana em cliente real `NOT_TESTED`.

**Estados separados:** ✅ contrato estático 3.4.5 no JAR exato; ⚠️ config efetiva da instalação `NÃO VERIFICADO`; ⚠️ hook mutador `NOT_VERIFIED` / `NO_MUTATION` / fail-closed; ⚠️ QA físico `NOT_TESTED`; ⛔ implementação/adapter na `main` não reivindicada. Autoauditoria não é revisão independente.
