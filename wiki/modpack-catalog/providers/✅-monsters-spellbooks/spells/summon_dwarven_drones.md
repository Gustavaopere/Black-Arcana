# Monsters Spellbooks 0.0.16.3 — `monstersspellbooks:summon_dwarven_drones`

Estado: **⚠️ CONTRATO TÉCNICO ESTÁTICO PARCIAL (nível 2 delimitado) / `COUNTED_EXACT` identidade estática de registry / ⚠️ NÃO CERTIFICADO COMPLETE_PERK_READY**. Id/registro comprovados no JAR SHA-exato 0.0.16.3; comportamento, parâmetros, targeting, custos, cooldown, dano e QA permanecem **NÃO VERIFICADO**.

## 1. Identidade e proveniência

- **Mod/provider:** Monsters & Spellbooks (`monstersspellbooks`) v0.0.16.3, NeoForge 1.21.1.
- **Objeto:** spell `monstersspellbooks:summon_dwarven_drones` (root `summon_dwarven_drones`), família organizacional na fonte `technomancy`.
- **Constante em `ModSpellRegistry`:** `SUMMON_DWARVEN_DRONES`.
- **Classe da fonte pública:** `SummonDwarvenDronesSpell`.
- **Classe compilada SHA-exata 0.0.16.3:** `net.redreaper.monsterspellbooks.spells.technomancy.SummonDwarvenDronesSpell` ([dados da auditoria](../../../../docs/qa/monsters_spellbooks_00163_exact_registry_ids.json)).
- **Proveniência (artefato):** `monstersspellbooks-0.0.16.3.jar`, SHA-1 `b3aa89fd081bf4bfaf8d0f4380bcdc393c66ab0e` (modlist + CurseForge file 8788560). Mod id `monstersspellbooks`.
- **Fonte de verdade (estática):** `ModSpellRegistry` registra 98 spells conforme [SPELL-CATALOG.md](../../SPELL-CATALOG.md) / [SPELL-CARDS-RELEASE-INTERVAL-0.0.16.3.md](../../SPELL-CARDS-RELEASE-INTERVAL-0.0.16.3.md).
- **Confiança:** `COUNTED_EXACT` para identidade de registry estático do JAR SHA-exato 0.0.16.3 (identidade obtida de `getSpellResource` compilado; nenhum comportamento deduzido do nome); sem comprovação de gameplay, config ou Survival.

## 2. Ativação, condições e causalidade

- **Ativação:** cast via framework do Iron's Spells 'n Spellbooks (host). Gatilho exato/input: **NÃO VERIFICADO**.
- **Custos iniciais / mana / cooldown:** **NÃO VERIFICADO**.
- **Condições runtime (mana, cooldown, enabled...):** **NÃO VERIFICADO** (dependência documental do Iron's; comportamento efetivo no modpack não testado).

## 3. Efeitos primários e secundários

- **Primário/secundário:** não comprovados pela base documental aqui utilizada; não inferir do nome nem duplicar o casting/mana do Iron's.
- **Estados alterados / danos / projéteis / AOE:** **NÃO VERIFICADO**.

## 4. Parâmetros e fórmulas

| Parâmetro | Valor | Fonte |
|---|---|---|
| registry id | `monstersspellbooks:summon_dwarven_drones` | `getSpellResource` do JAR SHA-exato 0.0.16.3 |
| classe | `SummonDwarvenDronesSpell` | `ModSpellRegistry` / auditoria binária |
| família organizacional (fonte) | `technomancy` | SPELL-CATALOG.md |
| classe compilada SHA-exata 0.0.16.3 | `net.redreaper.monsterspellbooks.spells.technomancy.SummonDwarvenDronesSpell` | auditoria binária (dados da auditoria) |
| escola / configuração individual | `NÃO VERIFICADO` | — |
| custos, cooldown, duração, alcance, dano, scaling | `NÃO VERIFICADO` | — |

## 5. Grafos técnicos e consumidores

- **Registry/ID:** `monstersspellbooks:summon_dwarven_drones` (owner Monsters & Spellbooks).
- **Consumidores/dependências:** Iron's Spells 'n Spellbooks (casting pipeline/mana/cooldown/scroll infra); possível relação com provimento de feitiços no modpack via registry do provider.
- **Hooks Black Arcana:** nenhum. `NO_MUTATION`.

## 6. Autoria, estado e persistência

- **Autoria:** RedReaper28. Licença divergente (publisher MIT; metadados da fonte All Rights Reserved).
- **Estado:** estático delimitado; **não certificado COMPLETE_PERK_READY**.
- **Persistência/runtime:** **NÃO VERIFICADO**.

## 7. Interoperabilidade e design de perks

- **Superfície segura:** apenas identidade estática (ID/classe/família/gate estrutural documentado). Sem hook/mixin.
- **Riscos:** mecânica real, custo e efeitos desconhecidos; não mapear perk por nome.
- **NO_MUTATION / fail-closed.**

## 8. Validação e pendências

- **Validado:** identidade estática de registry no JAR SHA-exato 0.0.16.3 (SHA-1 `b3aa89fd081bf4bfaf8d0f4380bcdc393c66ab0e`); 98 registros do `ModSpellRegistry` reconciliados com o inventário de fonte; `+0` novas raízes.
- **Não verificado:** execução em jogo, config efetiva, aquisição, custos/cooldown/dano/efeitos, compatibilidade multiplayer/client.
- **Próximo passo seguro:** extração read-only de campos/defaults da classe de spell (bytecode) para parâmetros; depois QA.
- **Fontes factuais:** [inventário](../../SPELL-CATALOG.md), [proveniência](../../EVIDENCE-AND-PROVENANCE.md), [limites de runtime](../../RUNTIME-AND-SAFETY.md).
