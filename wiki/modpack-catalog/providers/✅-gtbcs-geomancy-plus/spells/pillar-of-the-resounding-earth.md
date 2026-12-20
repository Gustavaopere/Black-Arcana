# GTBC's Geomancy Plus 1.1.0-1.21.1 — `gtbcs_geomancy_plus:pillar_of_the_resounding_earth`

Estado: **✅ ESTRUTURA ESTÁTICA DOCUMENTADA (nível 2 delimitado) / `COUNTED_EXACT` (identidade estática de registry) / ⚠️ NÃO CERTIFICADO COMPLETE_PERK_READY**. ID/classe/registro comprovados no JAR hash-matched; mecânica runtime, custos, cooldown, dano, targeting e QA permanecem **NÃO VERIFICADO**.

## 1. Identidade e proveniência

- **Mod/provider:** GTBC's Geomancy Plus (`gtbcs_geomancy_plus`) v1.1.0-1.21.1, NeoForge 1.21.1.
- **Objeto:** spell `gtbcs_geomancy_plus:pillar_of_the_resounding_earth` (root `pillar_of_the_resounding_earth`), família Geo.
- **Classe concreta:** ``PillarOfTheResoundingEarthSpell``.
- **Proveniência (artefato):** `gtbcs_geomancy_plus-1.1.0-1.21.1.jar`, SHA-1 `67e9652799f35f1fbd09968da6f400d0229f5599` (modlist física + CurseForge file 7041615, hash igual). Mod id `gtbcs_geomancy_plus`.
- **Fonte de verdade (estática):** `GGSpells` registra 12 spells (12 registerSpell, 0 branches) conforme [EXACT-BINARY-SPELLS-1.1.0-1.21.1.md](../EXACT-BINARY-SPELLS-1.1.0-1.21.1.md) / [SPELL-CARDS-1.1.0-1.21.1.md](../SPELL-CARDS-1.1.0-1.21.1.md).
- **Confiança:** `COUNTED_EXACT` para identidade no registry binário estático do JAR hash-equal; sem comprovação de gameplay, config ou Survival.

## 2. Ativação, condições e causalidade

- **Ativação:** cast via framework do Iron's Spells 'n Spellbooks (host). Gatilho exato/input: **NÃO VERIFICADO**.
- **Aquisição / gate sustentado:** Os dez Geo herdam os gates Iron's de crafting/enabled/player (`allowCrafting`, `isEnabled`, `canBeCraftedBy`) sem override provider-native observado; rota estrutural de foco por `mowziesmobs:bluff_rod` e `#gtbcs_geomancy_plus:geo_focus`.
- **Política de cast-time:** 1.1.0: a release registra exceção à redução de cast-time, para evitar descompasso de animação; não forçar redução por adaptador.
- **Condições runtime (mana, cooldown, enabled, canBeCraftedBy efetivo em jogo):** **NÃO VERIFICADO** (herança de gates Iron's declarada documentalmente; comportamento efetivo no modpack não testado).

## 3. Efeitos primários e secundários

- **Primário/secundário:** não comprovados pela base documental aqui utilizada; não inferir do nome nem duplicar o casting/mana do Iron's.
- **Estados alterados / danos / projéteis / AOE:** **NÃO VERIFICADO**.

## 4. Parâmetros e fórmulas

| Parâmetro | Valor | Fonte |
|---|---:|---|
| registry id | `gtbcs_geomancy_plus:pillar_of_the_resounding_earth` | GGSpells / auditoria binária |
| classe | ``PillarOfTheResoundingEarthSpell`` | GGSpells / auditoria binária |
| família | `Geo` | SPELL-CARDS |
| aquisição/gate estrutural | Os dez Geo herdam os gates Iron's de crafting/enabled/player (`allowCrafting`, `isEnabled`, `canBeCraftedBy`) sem override provider-native observado; rota estrutural de foco por `mowziesmobs:bluff_rod` e `#gtbcs_geomancy_plus:geo_focus`. | SPELL-CARDS / README |
| cast-time | 1.1.0: a release registra exceção à redução de cast-time, para evitar descompasso de animação; não forçar redução por adaptador. | SPELL-CARDS |

- Custos (mana), cooldown, dano, duração, alcance, scaling: **NÃO VERIFICADO**.

## 5. Grafos técnicos e consumidores

- **Registry/ID:** `gtbcs_geomancy_plus:pillar_of_the_resounding_earth` (owner GTBC's Geomancy Plus). 
- **Consumidores/dependências:** Iron's Spells 'n Spellbooks (casting pipeline/mana/cooldown/scroll infra); GTBC SpellLib (dependência declarada); possível integração de loot/foco Mowzie's Mobs para Geo conforme docs.
- **Hooks Black Arcana:** nenhum. NO_MUTATION.

## 6. Autoria, estado e persistência

- **Autoria:** GametechBC (GTBC). Licença All Rights Reserved (mods.toml/docs).
- **Estado:** estático delimitado; **não certificado COMPLETE_PERK_READY**.
- **Persistência/runtime:** **NÃO VERIFICADO**.

## 7. Interoperabilidade e design de perks

- **Superfície segura:** apenas identidade estática (ID/classe/família/gate estrutural documentado). Sem hook/mixin.
- **Riscos:** mecânica real, custo e efeitos desconhecidos; não mapear perk por nome.
- **NO_MUTATION / fail-closed.**

## 8. Validação e pendências

- **Validado:** identidade estática pelo registry `GGSpells` e hash-match do JAR (SHA-1 `67e9652799f35f1fbd09968da6f400d0229f5599`); auditoria CI #38332395627 citada.
- **Não verificado:** execução em jogo, config efetiva, aquisição Survival, custos/cooldown/dano/efeitos, compat multiplayer/client.
- **Próximo passo seguro:** extração read-only de campos/defaults da classe de spell (bytecode) para parâmetros; depois QA.
