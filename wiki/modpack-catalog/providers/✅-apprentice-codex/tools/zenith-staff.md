# Staff of Zenith

✅ Contrato técnico estático concluído · N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Identidade

Item `apprenticecodex:zenith_staff` de Apprentice's Codex 1.0.1.1 (#038). Nome oficial em `assets/apprenticecodex/lang/en_us.json`, chave `item.apprenticecodex.zenith_staff`. **Interpretação funcional** — Eleva a potência escolar até a melhor escola do portador e encarece magias de escolas fora do empate superior.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Ativação e aceitação

`ZenithStaffPowerHelper.isActive` exige o cajado em uma das mãos e ausência de DIVINE_POSSESSION. `resolvePowerSnapshot` visita escolas registradas, lê `getPowerFor` e começa em 1. Valores acima do máximo + 10⁻⁹ renovam a lista. Empates nessa tolerância entram se acima de 1 + 10⁻⁹. Sem bônus preserva o valor solicitado. Caso contrário `resolveSchoolPower` usa o maior entre ele e o máximo. `AbstractSpellMixin` passa por `MagiAgentSuitEffects` ou escola fornecida pelo arco, `DivinePossessionPowerHelper` e por fim `SpellgunCastContext.resolveSchoolSpellPower`, que ainda pode alterar a potência.

## Efeitos, custos e parâmetros

Tier (3, −3), encantabilidade 22, SPELL_POWER +0,10 ADD_MULTIPLIED_BASE. `ZenithStaffServerConfig.manaCostMultiplier` padrão 5 (1–100). Para escola fora das mais fortes por identidade ou ID, custo C positivo passa a `max(1, round(C × max(1, multiplicador)))`. Não há multiplicação de custos nulos.

`SpellPreCastEvent` valida no ServerPlayer se a fonte consome mana, sem recast e sem isenção criativa. Sobre o custo da magia no nível do evento, `SpellManaCostDiscounts` aplica descontos conhecidos de Craftsmans Delight e Protection Spell Supporter quando cabíveis, nessa ordem, com piso 0. Cancela se o saldo não cobrir o valor multiplicado. `SpellOnCastEvent` volta a consultar a escola e multiplica o custo positivo então presente, sem repetir todos os filtros do Pre. O débito é do pipeline de Iron’s. Alvo passivo é o portador. Dano, duração, área, recarga e projétil próprios do ajuste são N/A.

## Autoria, estado e sincronização

Não salva a escola mais forte. Recalcula a cada consulta com os atributos atuais do conjurador. Mudanças de mão ou outros eventos podem fazer validação e custo final divergirem. `ZenithStaffConfigSyncEvents` replica a configuração ao cliente, sem lhe atribuir o débito.

## Interoperabilidade

Uma perk deve manter coerência entre Pre e OnCast e verificar a escola efetiva, que pode diferir da informada pelo evento. Mastery uma vez por execução elegível, sem bônus por escola empatada. A proposta é hipotética. O provider mantém a decisão nativa. Black Arcana define a política de perks e Mastery, RPG Skill Tree cuida da progressão e Enshrouded da apresentação. Sem integração mutadora homologada.

## Evidências e validação

[Classe do item na revisão de referência](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/zenithstaff/ZenithStaff.java) · `registry.ItemRegistry.<clinit>` BCI 2194–2205 para `ZENITH_STAFF`. Reproduzir com `javap -c -p -s` em `jp.aquafactory.apprenticecodex.item.zenithstaff.ZenithStaff` e nos consumidores indicados, seguindo [escopo e comandos](../EXACT-1.0.1.1-N2-SCOPE.md) e [hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json).

- `ZenithStaff` · `ZenithStaff()` · BCI 0–45
- `ZenithStaffPowerHelper` · `double resolveSchoolPower(SchoolType, LivingEntity, double)` · BCI 0–42
- `ZenithStaffPowerHelper` · `ZenithStaffPowerHelper$PowerSnapshot resolvePowerSnapshot(LivingEntity)` · BCI 0–158
- `ZenithStaffManaCostEvent` · `void onSpellPreCast(SpellPreCastEvent)` · BCI 0–145
- `ZenithStaffManaCostEvent` · `void onSpellCast(SpellOnCastEvent)` · BCI 0–48
- `ZenithStaffServerConfig` · `ZenithStaffServerConfig define(ModConfigSpec$Builder)` · BCI 0–39

Execução no pack, configuração efetiva e QA física — **NÃO VERIFICADO**. Em servidor com cliente, testar empates, troca de mão durante o cast, Divine Possession e saldo no limiar do custo.
