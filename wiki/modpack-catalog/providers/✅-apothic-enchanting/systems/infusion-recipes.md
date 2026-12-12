# Infusão da mesa e preservação de componentes

**Apothic Enchanting 1.6.2 · Nível 2 · contrato técnico estático.**

O provider registra tipo de receita de infusão e serializers `apothic_enchanting:infusion` e `apothic_enchanting:keep_nbt_infusion`. O JAR possui 18 receitas da primeira forma e uma da segunda. Cada receita declara ingrediente de entrada, resultado, mínimos de Eterna/Quanta/Arcana e máximos opcionais.

| Campo | Contrato |
| --- | --- |
| Match | `InfusionRecipe.matches` exige os três mínimos inclusive e rejeita valor acima de máximo quando o máximo é maior que −1. A construção rejeita mínimo acima de máximo definido. O ingrediente pode usar item, tag ou condição de componente. |
| Prioridade | `findMatch` ordena candidatas por mínimo de Eterna decrescente e escolhe a primeira compatível. Empate não recebe segunda chave nesse comparador. `findItemMatch` verifica o ingrediente sem validar estatísticas. Isso habilita a tentativa de mostrar infusão antes de a mesa atingir os valores. |
| Execução | Com match integral, `getEnchantmentList` insere na terceira opção a sentinela `apothic_enchanting:infusion` de nível 1 e substitui a seleção regular do slot. `slotsChanged` limita o custo mostrado a `min(custoDaTerceiraOpção, max(ceil(eternaMínima), 3))`. No clique, o menu recalcula o match com Eterna pessoal, Quanta e Arcana. |
| Custo e alvo | Usa uma stack de entrada com contagem 1, o item de saída a substitui, e o clique nativo usa XP da oferta e três unidades de combustível da tag `Tags.Items.ENCHANTING_FUELS` fora do criativo. A fonte chama o débito de XP e o tracking antes da nova busca. Se a busca falhar nesse ponto, retorna antes de trocar a stack ou consumir o combustível. A ocorrência em jogo depende de estado e ordenação do menu. |
| Persistência | `InfusionRecipe.assemble` copia a saída declarada. `KeepNBTInfusionRecipe.assemble` copia a saída e aplica/valida o patch de componentes não vazio da entrada. A Ender Library é a única receita desse serializer no JAR. |

O alvo é a stack na mesa e as condições se referem ao snapshot de estatísticas do jogador e do entorno. A receita não agenda lançamento, projétil, dano ou cooldown. A matriz completa e os limites individuais estão nas [19 fichas de receitas](../infusions/INDEX.md).

### Exemplo com frascos de mel

Com Quanta e Arcana de pelo menos 25, o mesmo `minecraft:honey_bottle` pode gerar [1 frasco de experiência](../infusions/xp-bottle.md) com Eterna de 20 até menos de 60, [8](../infusions/xp-bottle-2.md) de 60 até menos de 100, e [32](../infusions/xp-bottle-3.md) em 100. Esses intervalos vêm da ordem de seleção sobre as três receitas distribuídas. Os JSONs individuais não definem os tetos de 60 e 100 para as duas primeiras.

## Integração e evidência

Black Arcana, RPG Skill Tree e Enshrouded podem usar identidade de receita, input, Eterna pessoal, resultado e liquidação como fatos distintos. O resultado mantém a autoridade nativa do menu e a ação não concede por si só crédito de Mastery. O replay verifica os dois serializers, os JSONs no JAR exato e os métodos de match/assemble. Hooks mutadores, JEI em jogo e ordenação após reload seguem pendentes de QA. [Escopo e reprodução](../EXACT-1.6.2-N2-SCOPE.md) · [Selo](../EXACT-1.6.2-N2-EVIDENCE.json) · [InfusionRecipe](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/table/infusion/InfusionRecipe.java)
