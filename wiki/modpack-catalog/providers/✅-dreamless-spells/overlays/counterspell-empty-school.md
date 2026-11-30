# Overlay: Counterspell -> Empty school

**Status do registro:** ✅ contrato técnico estático certificado em [bytecode SHA-exato](../EXACT-1.1.9-BYTECODE-SPELL-CONTRACTS.md); ⛔ integração/QA do overlay permanece `FAIL_CLOSED`. Esta não é uma quinta spell registrada pelo Dreamless.

## Escopo

Dreamless 1.1.9 inclui `CounterspellSpellMixin`, ativado por `src/main/resources/dreamless.mixins.json`.

Target:

`io.redspace.ironsspellbooks.spells.ender.CounterspellSpell`

Override:

`getSchoolType()` retorna `DSSSpells.Schools.EMPTY.get()`.

A intenção aparente é reclassificar o Counterspell do Iron's como magia Empty/anti-mago.

## Problema estrutural

Há duas declarações de escola Empty no source:

### Registry efetivamente registrado pelo entrypoint

`DSSSchoolRegistry.EMPTY`

O construtor principal chama `DSSSchoolRegistry.register(modEventBus)`.

### Registry referenciado pelo mixin

`DSSSpells.Schools.EMPTY`

`DSSSpells.Schools` cria outro `DeferredRegister<SchoolType> SCHOOLS`, mas não possui método de registro chamado pelo entrypoint e nenhuma chamada `SCHOOLS.register(eventBus)` foi localizada.

Ambos usam o mesmo resource id conceitual `dreamless_spells:empty`, mas são holders produzidos por registries distintos no código.

## Risco

O mixin está ativo e pode ser chamado sempre que o Iron's consulta a school de Counterspell. O holder retornado não possui evidência de ter sido bound ao registry.

Possíveis resultados que precisam de runtime QA, sem escolher um deles antecipadamente:

- holder access failure/crash;
- objeto não correspondente à school registrada;
- comportamento aparentemente correto por efeito de inicialização não observado no source;
- incompatibilidade com config/SchoolRegistry/attributes.

## Estado canônico

**FAIL-CLOSED. Counterspell NÃO deve ser considerado seguramente reclassificado como Empty até validação no JAR instalado.**

Na taxonomia do catálogo, Counterspell continua sendo uma spell nativa do Iron's com um **overlay Dreamless pendente de QA**, e não uma quinta spell registrada pelo Dreamless.

## Regra Black Arcana

Não:

- registrar terceira school Empty;
- mixinar Counterspell novamente;
- alterar school via event/config só para mascarar o holder;
- duplicar custo/cooldown/settlement de Counterspell.

Se o runtime confirmar que o mixin está quebrado, qualquer correção deve ser uma bridge/compat explícita, testada contra Iron's 3.16.3, mantendo um único `SchoolType` canônico (`DSSSchoolRegistry.EMPTY` ou outra decisão documentada).

## Testes obrigatórios

1. Abrir registry após startup e resolver `dreamless_spells:empty`.
2. Executar `CounterspellSpell#getSchoolType()` no dedicated server.
3. Confirmar ausência de holder-not-bound exception.
4. Comparar identidade/ID retornado com `SchoolRegistry.getSchool(dreamless_spells:empty)`.
5. Castar Counterspell e verificar power/resistance/damage classification/cooldown.
6. Testar interação com Mute e outros addons que observam Counterspell/school.

## Atualização de ABI exata 1.1.9 — 27/10/2026

A [auditoria do JAR físico dreamless_spells-1.1.9.jar](../EXACT-1.1.9-SPELL-CAST-AND-COUNTERSPELL-ABI-20261027.md) (SHA-1 `d51960bfb8af1aafa5d716ef9a48c3135f36b956`, run [#40499150605](https://github.com/Gustavaopere/Black-Arcana/actions/runs/40499150605)) confirmou estas relações de código **sem importar corpos de método**:

No JAR exato, `CounterspellSpellMixin.getSchoolType` referencia `DSSSpells$Schools.EMPTY`. `DSSSpells$Schools` declara seu próprio `SCHOOLS` (`DeferredRegister<SchoolType>`) e `EMPTY` (`Supplier<SchoolType>`), enquanto `DSSSchoolRegistry` declara separadamente `DSS_SCHOOLS` e `EMPTY`, com `register` referenciando `DeferredRegister.register`. A divergência de holder/registrador é **estruturalmente comprovada**; não se comprovaram crash, holder unbound ou caminho de startup executado. A integração permanece bloqueada até observar o `getSchoolType` real.

**Status histórico (27/10/2026):** `EXACT_BINARY_METHOD_REFERENCES` (estático) · `SOURCE_ALIGNED_NUMBERS_NOT_BINARY_PROVEN` · `physical_qa=NOT_TESTED` · `mutating_hook=NOT_VERIFIED`. Registro mantido apenas como histórico do probe de ABI; superado pela leitura de bytecode abaixo.

## Certificação de contrato técnico estático — 29/11/2026

Fonte: [dossiê de bytecode 1.1.9](../EXACT-1.1.9-BYTECODE-SPELL-CONTRACTS.md), lido do JAR `dreamless_spells-1.1.9.jar` (443.506 bytes; SHA-1 `d51960bfb8af1aafa5d716ef9a48c3135f36b956`; SHA-256 `0bba022b47c2a2c1fda896fb3c68e34f23364ef987970e0a29c87eb3b8162f47`).

- **Ativação comprovada:** `dreamless.mixins.json` é lido diretamente do JAR com `required=true`, `compatibilityLevel=JAVA_21`, `mixins=["CounterspellSpellMixin"]` e `injectors.defaultRequire=1`; `META-INF/neoforge.mods.toml` declara `config="dreamless.mixins.json"`.
- **Alvo e override comprovados:** `javap -p -v` mostra `@org.spongepowered.asm.mixin.Mixin(value=[class Lio/redspace/ironsspellbooks/spells/ender/CounterspellSpell;])`. `getSchoolType()` retorna `DSSSpells$Schools.EMPTY.get()` (offsets 0–11), sem `@Inject`: é substituição direta do método alvo.
- **Divergência estrutural comprovada:** `DSSSpells$Schools` cria `SCHOOLS` e `EMPTY` com cor `10729215`, `ALObjects$Sounds.DODGE`, `EMPTY_SPELL_POWER`, `EMPTY_SPELL_RESIST` e `DSSDamageTypes.EMPTY_MAGIC` (offsets 0–57), sem chamada a `SCHOOLS.register(...)`. `DSSSchoolRegistry` cria separadamente `DSS_SCHOOLS`, o mesmo resource id conceitual `dreamless_spells:empty`, cor `141414`, `SoundRegistry.EVOCATION_CAST` e os mesmos atributos/damage type (offsets 0–63); seu `register(IEventBus)` chama `DeferredRegister.register` e é chamado pelo entrypoint (offset 80).
- **Fronteira estrita:** holder unbound, crash, classpath efetivo, ordem de inicialização e retorno real de `getSchoolType()` em servidor não são provados. Não se afirma que Counterspell foi reclassificado com sucesso. Nenhuma terceira school, mixin adicional ou alteração de custo/cooldown foi criada.

**Status final:** ✅ `COMPLETE_PERK_READY` somente para o contrato estático observável; ⛔ integração permanece `FAIL_CLOSED`. `evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
