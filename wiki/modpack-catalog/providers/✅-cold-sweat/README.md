# Cold Sweat - 2.4.5 (JAR físico instalado)

Status: `✅ CATALOGED / EXACT PHYSICAL 2.4.5 / ZERO_SEMANTIC_TEMPERATURE_SURVIVAL_INFRA / +0 STRICT / RUNTIME QA SEPARATE`

## Identidade física (evidência atual)

- JAR físico (MODS_PATH): `ColdSweat-2.4.5.jar`
- modId: `cold_sweat` (META-INF/neoforge.mods.toml)
- versão: `2.4.5` (NeoForge 1.21.1, loader [4,), dep neoforge [21.1.181,))
- SHA1: `4e598de6bb2d792ac3855bee445081c9456b613b`
- SHA256: `94998dcaa29fe02ef1c610b775c0134ecece4249271773af216be6c8ff0c0f17`
- size: `2749625` bytes

## Divergência de versão (registrada)
- Modlist declara: `ColdSweat-2.4.3.1.jar` / `2.4.3.1` (entrada #102, neoforge-rpg-skilltree modlist).
- JAR físico instalado: `ColdSweat-2.4.5.jar` / `2.4.5`.
- Contrato estático reancorado no JAR físico 2.4.5. Não afirmar paridade binária 2.4.3.1==2.4.5. O universo semântico-mágico permanece 0.

## Resultado semântico
Cold Sweat é provider de temperatura/sobrevivência (body temperature, insulation, thermal emitters, utilitários). Não expõe spells/glyphs/rituais/ações mágicas discretas próprias.

- provider-owned semantic magic identities: **0**
- strict semantic delta: **+0**
- universo fechado: `ZERO_SEMANTIC_TEMPERATURE_SURVIVAL_INFRA`

## Evidência
- [`EXACT-2.4.5-PHYSICAL-ARTIFACT-AUDIT.md`](EXACT-2.4.5-PHYSICAL-ARTIFACT-AUDIT.md) — inventário estrutural e fechamento de universo.
- [`SEMANTIC-SURFACE-DISPOSITION.md`](SEMANTIC-SURFACE-DISPOSITION.md) — disposição das superfícies ativas.
- [`EXACT-2.4.3.1-ARTIFACT-AUDIT.md`](EXACT-2.4.3.1-ARTIFACT-AUDIT.md) — baseline histórico 2.4.3.1 (mantido para rastreabilidade).

## Limites
- Sem QA físico/runtime. Sem hooks mutadores homologados. NO_MUTATION / fail-closed.
- Cold Sweat mantém autoridade sobre temperatura/insulação/estado térmico; Black Arcana não duplica ledger de temperatura.
