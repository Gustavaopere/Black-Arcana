# Goety 3.2.3 — `aging_brew_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático parcialmente verificado; física não testada.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `aging` — efeito de brew ativo do conjunto exato. Efeito registrado em `BrewEffects` e aplicado via `BrewEffectInstance`.
- **Tipo:** BrewEffect (efeito de brew/preparação mágica).
- **Posição no inventário:** N/A — efeitos de brew não têm posição de slot; são ativados por consumo da bebida.
- **Aquisição documental:** o JAR exato contém o construtor `AgingBrewEffect()` que chama `super("aging", (Integer)BrewConfig.AgingCost.get(), MobEffectCategory.NEUTRAL, 5329233)`. O efeito está disponível no registry `BrewEffects` e pode ser concedido ao beber uma poção com efeito envelhecimento.

## Ativação, causalidade e condições

- **Efeito instantâneo:** `isInstantenous()` retorna **true** — o efeito aplica imediatamente ao consumo.
- **Pode persistir:** `canLinger()` retorna **true** — o efeito pode permanecer ativo após o consumo inicial.
- **Gatilho:** consumir uma brew/poção com efeito aging.
- **Condições de cancelamento/alteração:** efeito aplica apenas em entidade não cliente (`!pTarget.level().isClientSide`). Se alvo for `Mob`, define `mob.setBaby(false)`, desmarcando o filhote.
- **Amplifier (nível):** O efeito recebe `pAmplifier` mas não altera comportamento no código observado; comportamento base é independente de nível.
- **Resultado de cada ramo relevante:** em servidor, se alvo for `Mob`, o status de "baby" é removido. Em cliente, nada acontece (guarda cliente/servidor).

## Efeitos primários e secundários

- **Efeito principal:** remove o status de "baby" do Mob alvo (`mob.setBaby(false)`). Isso faz com que o mob se comporte como adulto (tamanho completo, AI adulta).
- **Efeito secundário:** nenhum outro efeito observado no bytecode. Apenas a alteração de status `baby` é aplicada.
- **Separar solicitação de efeito de efeito realmente aceito/aplicado:** solicitação = consumo da brew; efeito aceito = aplicação do `applyEntityEffect` em servidor quando alvo é Mob.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `effect.goety.aging` (recurso `aging` registrado como `effect.goety.aging` pelo construtor padrão `BrewEffect`).
- **Custo de alma (soul cost):** `BrewConfig.AgingCost.get()` — valor padrão **100** (configurável via `agingCost` no range [1, Integer.MAX_VALUE]).
- **Cor do efeito:** `5329233` (0x51A2CB) — cor RGB aplicada ao ícone/partículas.
- **Categoria:** `MobEffectCategory.NEUTRAL` — não afeta hostile/peaceful diretamente.
- **Capacidade extra:** 0 (construtor `BrewEffect(effectID, soulCost, category, color)` sem capacityExtra).
- **Duração:** não especificada no bytecode observado; efeitos brew padrão usam duração definida pela bebida/registro.
- **Alcance:** toque/consumo (bebida).
- **Tipo de alvo:** Mob (verificado via `instanceof Mob`).
- **Dano/tipo de dano:** N/A — não causa dano; altera status de mob.
- **Cooldown:** N/A — não definido no efeito; recuperação depende da mecânica de brew.
- **Cargas:** N/A.
- **Limites e unidades:** `mob.setBaby(false)` — boolean, sem unidade numérica.

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.AgingBrewEffect`
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect`
- **Construtor:** `AgingBrewEffect()` chama `super("aging", (Integer)BrewConfig.AgingCost.get(), MobEffectCategory.NEUTRAL, 5329233)`.
- **Método principal:** `applyEntityEffect(LivingEntity pTarget, @Nullable Entity pSource, @Nullable Entity pIndirectSource, int pAmplifier)`
  - Verifica `!pTarget.level().isClientSide && pTarget instanceof Mob mob`
  - Se verdadeiro: `mob.setBaby(false)`
- **Registries/Recursos:** `BrewEffects` registry (registro de efeitos de brew); `BrewConfig.AgingCost` (configuração de custo de alma).
- **Callsites relevantes:** consumo de brew → `BrewEffectInstance` aplica efeito → `AgingBrewEffect.applyEntityEffect` → `mob.setBaby(false)`.
- **Offsets/instruções JVM** (do bytecode do JAR instalado):
  - Construtor: `aload_0`, `invokespecial BrewEffect(effectID, soulCost, category, color)`, `putfield/soulCost` etc.
  - `applyEntityEffect`: carga `pTarget`, `instanceof Mob`, `checkcast Mob`, `methodref mob.setBaby(boolean)`, `invokevirtual mob.setBaby(false)`.
- **Hashes:** `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79` (JAR SHA-256).

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (autor do mod Goety).
- **Owner/Caster:** não aplica (efeito é auto-aplicado ao consumir brew).
- **Target:** Mob afetado.
- **Atribuição de dano/NBT:** nenhum dano; altera campo `mob.isBaby()` (NBT `PersistenceRequired` não relevante; mudança de estado persistente enquanto mob vivo).
- **Sincronização de rede:** o efeito é sincronizado como qualquer outro MobEffect; mudança de `isBaby` é transmitida via dados de entidade.
- **Reload/descartar:** efeito persiste enquanto o mob vive; não há descarte explícito — o status `baby` é permanente enquanto o mob não mudar de dimensão ou ser reiniciado.
- **Mudança de dimensão:** o status de `baby` persiste across dimensions (é dado por NBT/entity data).

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** custo de alma (100), categoria do efeito (NEUTRAL), remoção do status baby.
- **Pontos de extensão existentes/potenciais:** nenhum hook mutador ou adapter provado. O comportamento pode ser observado por perks que monitoram status de mob "baby" ou crescimento.
- **Authority do provider:** Goety é a autoridade sobre custos, brew recipes e efeitos de brew. Black Arcana não cria bridge mutador nem segunda conjuração.
- **Riscos causalmente observáveis:** perks que alteram crescimento de mob ou status baby poderiam entrar em conflito ou ser afetados pelo efeito aging; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `AgingBrewEffect` no pacote `com.Polarice3.Goety.common.effects.brew`; método `applyEntityEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:**
  - `Get-FileHash -Algorithm SHA256 "goety-3.2.3.jar"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma presença de `AgingBrewEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s -c com.Polarice3.Goety.common.effects.brew.AgingBrewEffect` — confere assinaturas e offsets
  - Fonte: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/AgingBrewEffect.java`
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** comportamento de `pAmplifier` não investigado; efeito em clientes não-client-side não verificado; interação com outros brews/efeitos não testada.
- **Próximos testes necessários:** validação física em ambiente modpack (consumir brew aging, verificar se mob se torna adulto); teste com diferentes amplificadores; verificação de linger/ cliente-servidor sync.
- **Configurações/datapacks condicionais:** custo de alma configurável via BrewConfig; se configurado diferentemente do default 100, comportamento muda conforme config.