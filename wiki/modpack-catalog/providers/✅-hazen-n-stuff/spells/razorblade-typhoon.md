# Hazen N Stuff 1.4.0.14 — `hazennstuff:razorblade_typhoon` (Razorblade Typhoon)

Estado: **✅ ESTRUTURA ESTÁTICA DOCUMENTADA (nível 2 delimitado) / COUNTED_SOURCE_PINNED + identidade binária estática confirmada (JAR hash-matched) / ⚠️ NÃO CERTIFICADO COMPLETE_PERK_READY**. ID/classe/família/raridade/max-level comprovados por fonte pinada + auditoria binária estática; custos/cooldown/dano/efeitos runtime/QA permanecem **NÃO VERIFICADO**.

## 1. Identidade e proveniência

- **Mod/provider:** **Hazen N Stuff** (`hazennstuff`) v`1.4.0.14`, NeoForge 1.21.1.
- **Objeto:** spell `hazennstuff:razorblade_typhoon` (Razorblade Typhoon), classe `RazorbladeTyphoonSpell`.
- **Família/school authority:** **Hydro — Ace's Spell Utils**.
- **Proveniência (artefato):** hazennstuff-1.4.0.14.jar, SHA-1 3be20bacb44c1923348ab6f61b685eec6aacfdcd (modlist física).
- **Fonte de verdade:** source pinado Hazentouvel/Hazen_N_Stuff@5fcaf39cf399609f6c1c87d14f8d4807098c9cce (1.4.0.14 beta) + auditoria binária estática SHA-matched (38/38 IDs); ver [../SOURCE-1.4.0.14-SPELL-INVENTORY.md](../SOURCE-1.4.0.14-SPELL-INVENTORY.md) e [../README.md](../README.md).
- **Estado semântico:** `COUNTED_SOURCE_PINNED`. **Contribuição estrita:** `1`.

## 2. Ativação, condições e causalidade

- **Ativação:** cast via Iron's Spells 'n Spellbooks (host). Gatilho exato/input: **NÃO VERIFICADO**.
- **Aquisição / gate:** No provider-specific special player craft gate is recorded for this identity; it uses the inspected host/default craftability and enabled-state contract at provider source level.
- **Focus/school boundary:** Provider focus extension: `aces_spell_utils:hydro_focus` includes `hazennstuff:arcane_sea_shell`; Hazen also adds the Hydro focus tag to Iron's `school_focus`.
- **Condições runtime (mana, cooldown, enabled, canBeCraftedBy efetivo):** **NÃO VERIFICADO**.

## 3. Efeitos primários e secundários

- **Mecânica/dano/efeitos/targeting:** **NÃO VERIFICADO** (sem extração de comportamento runtime nesta ficha; evitar inferência por nome).
- **Notas:** This identity is one of the 38 active registrations in the exact 1.4.0.14 source-pinned `HnSSpellRegistries`. The provider registry has no active conditional-registration branch, mod-presence gate or config reference around the active spell set.

## 4. Parâmetros e fórmulas

| Parâmetro | Valor | Fonte |
|---|---:|---|
| registry id | `hazennstuff:razorblade_typhoon` | source pinado / auditoria binária |
| classe | `RazorbladeTyphoonSpell` | source pinado |
| família/school | **Hydro — Ace's Spell Utils** | source pinado |
| min rarity | `UNCOMMON` | source pinado |
| max level | `10` | source pinado |

- Custos (mana), cooldown, dano, duração, alcance, scaling, fórmulas: **NÃO VERIFICADO**.

## 5. Grafos técnicos e consumidores

- **Registry/ID:** `hazennstuff:razorblade_typhoon` (owner Hazen N Stuff).
- **Consumidores/dependências:** Iron's Spells 'n Spellbooks (host casting/registry); HazentouveLib (famílias Shadow/Cosmic/Radiance). The owning school authority above remains authoritative for school/focus infrastructure. Iron's remains authority for host casting, mana, cooldown and generic spell-registry settlement. Hazen N Stuff remains authority for this provider spell's behavior. Black Arcana must not replay provider damage, projectile, summon, effect, resource or cooldown settlement.
- **Dedup:** The registered spell is counted once under Hazen N Stuff ownership. Its projectiles, effects, focus items, spell containers, equipment and other implementation/support objects do not create additional spell identities by themselves.
- **Hooks Black Arcana:** nenhum. NO_MUTATION.

## 6. Autoria, estado e persistência

- **Autoria:** Hazentouvel (Hazen N Stuff). Licença: PolyForm Shield (conforme source pinado/README).
- **Estado:** estático delimitado; **não certificado COMPLETE_PERK_READY**.
- **Persistência/runtime:** **NÃO VERIFICADO**.

## 7. Interoperabilidade e design de perks

- **Superfície segura:** apenas identidade estática (ID/classe/família/rarity/max-level/gates documentados). Sem hook/mixin.
- **Riscos:** mecânica/custos/efeitos desconhecidos; não mapear perk por nome.
- **NO_MUTATION / fail-closed.**

## 8. Validação e pendências

- **Validado:** identidade estática (source pinado 1.4.0.14 + auditoria binária SHA-matched 38/38). Rarity, max level, registry ID, class, family/authority and special gate state are source-pinned catalog facts. Deployed host config, numerical balance, live cast behavior, multiplayer attribution, world/protection behavior and lifecycle remain runtime QA.
- **Não verificado:** execução em jogo, config efetiva, custos/cooldown/dano/efeitos, balance, multiplayer/protection/lifecycle.
- **Próximo passo seguro:** extração read-only de defaults de custo/cooldown/level da classe (bytecode) com evidência; depois QA.
