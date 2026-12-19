# Create: Dreams n' Desires — 2.3a-BETA

Status: `✅ CATALOGED / EXACT PHYSICAL=PUBLISHER ARTIFACT / ZERO_SEMANTIC_CREATE_AUTOMATION_TOOLS_CONTENT / +0 STRICT / BYTECODE-VERIFIED LEVEL 2 / RUNTIME QA SEPARATE`

## Current physical identity

- sibling physical row: **#223**;
- JAR: `DnDesires-1.21.1-2.3a-BETA.jar`;
- mod id: `dndesires`;
- runtime: `2.3a-BETA`;
- Minecraft / loader: 1.21.1 / NeoForge;
- physical SHA-1: `72635119b4bcc49b050c50d6cbb1abb02bb3982a`;
- physical SHA-256: `d3f7f2384e8327c81671f2d48df15a0bba98ef04b727a430079cfc9145a7a379`;
- bytes: `1,249,099`.

Create: Dreams n' Desires is a broad Create addon for machines, logistics, kinetic equipment, tools, food and related content. Exact-current inspection (bytecode audit of all 227 classes) does not expose a provider-owned spell, ritual, glyph, mana, arcane, teleport or portal action roster.

## Exact publisher-artifact closure

NON-MERGE evidence PR **#560** audits Modrinth project/version `JmybsfWs / bqMxf6Ua` (same 2.3a-BETA release line as CurseForge project/file `864781 / 8037481`) and hard-gates the downloaded artifact against the physical pack fingerprint.

- audit HEAD: `0eb6d0c454305c69fecf3ffb099dad094425e2c8`;
- exact-artifact run: `37168676372` — **SUCCESS**;
- evidence artifact: `11290453324`;
- evidence digest: `sha256:5be20be6f160b129ba71df82959761592d6f787f3c67680eb635ca81211f76a3`;
- publisher SHA-1: `72635119b4bcc49b050c50d6cbb1abb02bb3982a`;
- publisher SHA-256: `d3f7f2384e8327c81671f2d48df15a0bba98ef04b727a430079cfc9145a7a379`.

Result: exact publisher/physical equality is proven.

## Semantic disposition

**`ZERO_SEMANTIC_CREATE_AUTOMATION_TOOLS_CONTENT`** — +0 delta semântico estrito.

| Surface category | Count | Disposition |
|---|---|---|
| Kinetic fan processing (Industrial Fan + 4 types) | 5 | `EXCLUDED_KINETIC_FAN_PROCESSING` |
| Kinetic transmission/control (gearshift, gearbox, controller, crank, multimeter) | 6 | `EXCLUDED_KINETIC_TRANSMISSION` / `EXCLUDED_KINETIC_CONTROL` / `EXCLUDED_KINETIC_DISPLAY` |
| Kinetic processing (mixer, press) | 2 | `EXCLUDED_KINETIC_PROCESSING` |
| Power generation (Stirling Engine) | 1 | `EXCLUDED_MACHINE_INFRA` |
| Automated combat (Spud Sentry) | 1 | `EXCLUDED_AUTOMATED_TECH_COMBAT` |
| Logistics machines (Smart Hopper, Bore, Fluid Gauge, Fluid Hatch, Roll Table) | 5 | `EXCLUDED_LOGISTICS` / `EXCLUDED_LOGISTICS_FLUID` |
| Tools (Handheld Saw, Handheld Drill, Gatling Breaker) | 3 | `EXCLUDED_TECH_TOOL` |
| Food (5 Milkshake variants) | 5 | `EXCLUDED_FOOD_EFFECT` |
| Storage/ammo/upgrades (Kinetic Battery, Ammo, Upgrades, Creative Motor) | 6 | `EXCLUDED_KINETIC_STORAGE` / `EXCLUDED_KINETIC_AMMO` / `EXCLUDED_TECH_UPGRADE` / `EXCLUDED_CREATIVE_INFRA` |
| Decoration (Casings) | 2 | `EXCLUDED_DECORATION` |
| Compat/bridge (DispenserMixin, Sable mixins) | 2 | `EXCLUDED_COMPAT_INTERACTION` / `EXCLUDED_COMPAT_BRIDGE` |
| Vanilla enchantment tags | 3 tags | `EXCLUDED_EXTERNAL_ENCHANTMENT_INFRA` |

**Provider-owned magical action roster: 0.**

## Authority boundary

- **Create** = kinetics, fan processing, fluid systems, tool contracts (base).
- **DnDesires** = extensions of Create contracts: additional kinetic blocks, fan processing types, logistics machines, tools, food.
- **Sable / other mods** = owners of any magical semantics encountered via compat mixins.
- **Black Arcana** must not reinterpret Create/DnD kinetics/logistics/food/tool surfaces as magical identities.

## Fronteira de catálogo

Escopo: **STATIC_TECHNICAL_CATALOG_ONLY** (Level 2 — contrato técnico estático).

- **NO_MUTATION** / fail-closed: nenhum hook mutador, adapter, bridge ou runtime implementado.
- **Clean-room**: apenas documentação própria + evidência mínima permitida.
- Contratos estáticos certificados não promovem hooks mutadores nem QA físico.
- Provider spec `051-create-dreams-n-desires.md` → `JÁ FOI`.

## Arquivos do catálogo (esta pasta)

| Arquivo | Descrição |
|---|---|
| `EXACT-2.3a-BETA-ARTIFACT-AUDIT.md` | Auditoria exata do JAR físico (hashes, estrutura, metadados, registries, bytecode, comandos reproduzíveis) |
| `SEMANTIC-SURFACE-DISPOSITION.md` | Disposição semântica detalhada, busca limitada, 34 superfícies técnicas, justificativas |
| `README.md` | Este arquivo — visão geral do provider v2.3a-BETA com identidade física, pin exato, disposição, fronteira |
| `INDEX.md` | Índice do catálogo marcando ✅ CATALOGADO, escopo fechado, 100% barras, resumo de fechamento, índice de arquivos |