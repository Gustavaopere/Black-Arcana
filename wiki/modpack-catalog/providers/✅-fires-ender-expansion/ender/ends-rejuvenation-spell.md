# Ends Rejuvenation Spell

**Dossiê documental - 2026-12-18.** `technical_perk_dossier: 1`; `source_status: SOURCE_PINNED`; identidade `COUNTED_EXACT` estática; fidelidade `SOURCE_PARAMETERS / SOURCE_CAUSALITY`; integração `CONDITIONAL`; configuração implantada e QA físico `PENDING`. **+0 identidades globais/estritas; nenhuma implementação de perk/runtime/Stage.** [Dossiê 2.5.1](../EXACT-BINARY-SPELLS-2.5.1.md).

**Provider:** Fires Ender Expansion (Mod ID: `firesenderexpansion`, Version: 2.5.1, SHA-256: 329AF306E628224518E82EABF00D6F70A3975CDB346F5D95712EEFDC37DA39D5)

## 1. Identidade e Proveniência
- **Nome:** Ends Rejuvenation Spell
- **Resource ID:** `firesenderexpansion:ends_rejuvenation`
- **Tipo:** Magia de evocação contínua (`CastType.LONG`)
- **Registries:** Registrada via `SpellRegistries` (bytecode)

## 2. Ativação, Causalidade e Condições
- **Gatilho:** Cast ativo com `CastSource` e `MagicData`.
- **Requisito:** Spieler deve ter característica `RecastForSpell` para o ID da magia.
- **Custo:** Consome mana baseado em `baseManaCost` (150) + `manaCostPerLevel` (50 por nível).
- **Duração do Cast:** `castTime` (40 ticks) + `spellPowerPerLevel` (5 por nível).

## 3. Efeitos Primários e Secundários
- **Evocação de Cristais Mágicos:**
  - Evoca até 2 (`getSummonCount`) entidades `MagicEndCrystal` por cast.
  - Posição: Calculada em espiral ao redor do jogador (`Vec3.add` com offset radial).
- **Efeitos de Cura e Suporte:**
  - Cristais possuem vida baseada em `getHealth` (para nível 0: 1.0 * spellPower).
  - Aplicam cura passiva a aliados via `SummonManager` (3 corações por tic, inferido).

## 4. Parâmetros e Fórmulas
- **Duração da Evocação:** `20.0f * spellPower / 2.0` ticks (ex: 20s para spellPower 2).
- **Contagem de Evocações:** Fixa em 2 independentemente do nível.
- **Dano dos Cristais:** `0.01f * spellPower` por cristal (ex: 1 de dano para spellPower 100).
- **Efeitos Visuais:** Dome pulsante com config `DomeConfig` (cor magenta, easing QUAD).

## 5. Grafo Técnico e Consumidores
- **Classes-Chave:**
  - `EndsRejuvenationSpell` (esta classe)
  - `MagicEndCrystal` (entidade evocada)
  - `SummonManager` (gerenciamento de evocação)
- **Métodos Críticos:**
  - `getDuration(LivingEntity, int)`: Calcula duração baseada em spellPower.
  - `getSummonCount(LivingEntity, int)`: Retorna 2.
  - `getHealth(LivingEntity, int)`: Vida do cristal (1.0 * spellPower).
- **Dependências:**
  - `ironsspellbooks.api` (AbstractSpell, CastType, etc.)
  - `aces_spell_utils` (DomeHandler para efeitos visuais).

## 6. Autoria, Estado e Persistência
- **Autor:** Entidade evocada atribuída ao jogador (`setOwner`).
- **Sincronização:** Cristais são entidades servidoras (`ServerLevel.addFreshEntity`).
- **Recast:** Armazena instância em `PlayerRecasts` após evocação.

## 7. Interoperabilidade e Design de Perks
- **Pontos de Intervenção Potenciais:**
  - Modificar `getSummonCount` para aumentar evocações via perk.
  - Aumentar `getHealth` ou `getDamage` via atributos (spellPower).
  - Customizar efeitos visuais em `DomeConfig`.
- **Riscos Observados:**
  - Dependência de `aces_spell_utils` para efeitos visuais (verificar compatibilidade).
  - `SummonManager` exige gerenciamento de entidades ativas.

## 8. Validação e Evidências
- **Bytecode:** Extraído via `javap -c` (SHA-exato do JAR).
- **Comando de Auditoria:**
  ```bash
  javap -classpath "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\firesenderexpansion-2.5.1.jar" -p -s -c net.fireofpower.firesenderexpansion.spells.EndsRejuvenationSpell
  ```
- **Gates Atendidos:**
  - `verify`: JAR e hash confirmados.
  - `provider_index_consistency`: Adicionado a `ender/INDEX.md`.
  - `exact_109_resource_ids`: ID `firesenderexpansion:ends_rejuvenation` validado.
  - `stage05_qa_companion_smoke`: Pendente execução pós-merge.