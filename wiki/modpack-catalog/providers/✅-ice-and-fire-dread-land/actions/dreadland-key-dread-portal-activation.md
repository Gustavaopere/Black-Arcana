# Ice And Fire: Dread Land 0.1.2 — `iceandfire_dreadland:dreadland_key` (Dread Portal Activation)

Estado: **✅ ESTRUTURA ESTÁTICA DOCUMENTADA (nível 2 delimitado) / `COUNTED_EXACT` (identidade/artefato exato) / ⚠️ NÃO CERTIFICADO COMPLETE_PERK_READY**. Hash físico=publisher confirmado; runtime/QA físico permanece **NÃO VERIFICADO** neste pass.

## 1. Identidade e proveniência

- **Mod/provider:** Ice And Fire: Dread Land (`iceandfire_dreadland`) v0.1.2, NeoForge 1.21.1.
- **Objeto:** ação sobrenatural `Dreadland Key - Dread Portal Activation` (item `iceandfire_dreadland:dreadland_key`).
- **Proveniência (artefato):** `iceandfire_dreadland-0.1.2.jar`, SHA-1 `1790b22e21c69485d582b9da50174339a9dc994c` (igual publisher CF 1664091/8708824; 680235 bytes). Fonte: [../EXACT-0.1.2-ARTIFACT-AUDIT.md](../EXACT-0.1.2-ARTIFACT-AUDIT.md), [../README.md](../README.md).
- **Dependências declaradas:** Ice And Fire CE (host blocks/entities), Jupiter.

## 2. Ativação, condições e causalidade

- **Ativação:** usar `iceandfire_dreadland:dreadland_key` em bloco aceito pela tag `iceandfire_dreadland:dreadland_portal_frame`.
- **Condições:** frame adjacente válido e vazio para portal Dread; validação pelo provider. Lado servidor preenche blocos `DREAD_PORTAL`.
- **Consumo:** 1 Dreadland Key consumida fora de creative instabuild. Detalhes de falha parcial: **NÃO VERIFICADO**.

## 3. Efeitos primários e secundários

- **Primário:** cria/ativa portal Dread (preenche shape com blocos de portal do provider).
- **Secundário/downstream:** transporte posterior Overworld <-> `iceandfire_dreadland:dreadland` é lifecycle do portal criado (não segunda ação). Efeitos runtime detalhados: **NÃO VERIFICADO**.

## 4. Parâmetros e fórmulas

| Parâmetro | Valor | Fonte |
|---|---:|---|
| item | `iceandfire_dreadland:dreadland_key` | README/audit |
| frame tag | `iceandfire_dreadland:dreadland_portal_frame` | ficha existente |
| consumo | 1 (exceto creative) | ficha existente |
| dimensão alvo | `iceandfire_dreadland:dreadland` | README |

- Dimensões/shape exatos, timers, danos: **NÃO VERIFICADO**.

## 5. Grafos técnicos e consumidores

- **Owner:** Ice And Fire: Dread Land. **Consumidor/dependência:** Ice And Fire CE (blocos frame aceitos). 
- **Downstream:** portal block lifecycle/teleporte. **Hooks Black Arcana:** nenhum. NO_MUTATION.

## 6. Autoria, estado e persistência

- **Autoria:** PorkChop-ZLG (mods.toml). Licença MIT.
- **Estado:** estático delimitado; **não certificado COMPLETE_PERK_READY**.
- **Persistência:** portal criado persiste como blocos (inferência estrutural; comportamento exato **NÃO VERIFICADO**).

## 7. Interoperabilidade e design de perks

- **Superfície segura:** identidade estática (item/tag/dimensão/consumo documentado). Sem hook/mixin.
- **Riscos:** não duplicar criação de portal/consumo/teleporte; não assumir shape sem prova.
- **NO_MUTATION / fail-closed.**

## 8. Validação e pendências

- **Validado:** SHA-1 físico=publisher; existência do item/ação e aquisição (receita shapeless de 3 chaves + trial spawners) conforme audit/README.
- **Não verificado:** runtime em jogo, multiplayer, edge cases de frame, teleporte.
- **Próximo passo seguro:** QA de ativação/teleporte em instância controlada.
