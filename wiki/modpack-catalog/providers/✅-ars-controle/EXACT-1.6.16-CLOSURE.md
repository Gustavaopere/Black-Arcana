# Ars Controle 1.6.16 — fechamento do universo catalogável

**Estado:** ✅ universo integral delimitado e certificado no Nível 2 (9 glifos + 6 sistemas/itens).
`claim_scope=STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`.

## 1. Artefato e proveniência

- JAR físico auditado: `ars_controle-1.21.1-1.6.16.jar`, 313828 bytes.
- SHA-1 `795567371450debec83fe634fd0114c295f7da5a`; SHA-256 `595990b532b7e8cf23a5897c39edcdd9add52f208be9517ff7304e3b35361441`.
- Revisão de fonte fixada: `Vonr/Ars-Controle@14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0` (`ver: 1.6.16`).
- Ambiente declarado: Minecraft 1.21.1, NeoForge, Java 21. O JAR foi tratado como dados: não foi executado nem modificado.

## 2. Método reproduzível

- `Get-FileHash` no JAR físico confirmou os hashes acima; `jar tf` listou 258 entradas.
- As classes de registro foram descompiladas apenas como apoio com `java -jar tools/vineflower.jar` para `scratch/ars_controle_registry_decomp/`.
- `dev/qther/ars_controle/registry/ACRegistry.java`: `register(IEventBus)` registra `Blocks`, `Tiles`, `Items`, `Tabs`, `Components`, `Attachments` e os nove spell parts por `Glyphs.registerAll()`.
- `dev/qther/ars_controle/registry/ACNames.java` fixa os identifiers usados abaixo.

## 3. Inventário integral (15 objetos independentes)

Glifos (9): `filter_above`, `filter_below`, `filter_level`, `filter_not`, `filter_or`, `filter_random`, `filter_xnor`, `filter_xor`, `precise_delay`.
Fichas: `glyphs/filter-above.md`, `glyphs/filter-below.md`, `glyphs/filter-level.md`, `glyphs/filter-not.md`, `glyphs/filter-or.md`, `glyphs/filter-random.md`, `glyphs/filter-xnor.md`, `glyphs/filter-xor.md`, `glyphs/precise-delay.md`.

Sistemas/itens (6): `portable_brazier_relay`, `remote`, `scryers_linkage`, `temporal_stability_sensor`, `scroll_holder`, `warping_spell_prism`.
Fichas: `systems/portable-brazier-relay.md`, `systems/remote.md`, `systems/scryers-linkage.md`, `systems/temporal-stability-sensor.md`, `systems/warp-scroll-holder.md`, `systems/warping-spell-prism.md`.

Componentes técnicos auxiliares não formam identidades independentes e não entram no denominador: `Attachments` (`relay_uuid`, `association`, `block_target`, `entity_target`), `Components` (`remote_data`, `portable_brazier`), `Tabs` (`general`) e `Tiles` (`warping_spell_prism`, `scryers_linkage`, `scroll_holder`). Eles aparecem nas fichas e nos documentos agregados do provider como consumidores/estado, sem ficha própria.

## 4. Delimitação e reaberturas

O inventário binário da versão/hash acima coincide com as 15 fichas já certificadas nos PRs #1277 e #1302. Nenhum objeto novo foi identificado e nenhuma certificação válida foi reaberta. O fechamento cobre exclusivamente o universo estático dessa versão; dependências opcionais ausentes ou configurações de instância não são presumidas como objetos adicionais.

## 5. Limites da prova

Esta evidência não afirma hook mutador homologado, implementação em runtime, QA físico, compatibilidade com datapacks externos nem identidade binária com cópia instalada em outro computador. `NO_MUTATION`/fail-closed permanecem vigentes para integrações futuras.
