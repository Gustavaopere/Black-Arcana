# Sharpness — sobrescrita de recurso vanilla

**Apothic Enchanting 1.6.2 · Nível 2 · contrato técnico estático.**

O JAR empacota `data/minecraft/enchantment/sharpness.json` sob o ID `minecraft:sharpness`. Registra nível máximo nominal V, peso 10, custo de bigorna 1 e faixa nominal de potência `1 + 11 × (L − 1)` a `21 + 11 × (L − 1)`. O provider publica também uma remoção de `minecraft:sharpness` de `minecraft:exclusive_set/damage`. O conjunto efetivo depende dos demais recursos carregados.

A stack suportada usa `minecraft:enchantable/sharp_weapon`, com `minecraft:enchantable/sword` primário e slot `mainhand`. O efeito `minecraft:damage` soma **`1 + 0,5 × (L − 1)`** ao cálculo hospedeiro. O recurso não acrescenta filtro de entidade interna, área, projétil, cooldown ou custo por golpe. O mixin do tridente acrescenta suporte ao item, com o consumidor/impacto pertencente ao host. [Tridente](../systems/trident-piercing.md)

O efeito usa a arma no caminho de dano do host. A autoria do hit, seu dano final e o crédito de progressão exigem seus próprios fatos. O selo confirma a sobrescrita e a alteração de tag no JAR. Prioridade de datapack, composição com caps, hooks de perks e QA em jogo seguem pendentes. [Escopo e reprodução](../EXACT-1.6.2-N2-SCOPE.md) · [Selo](../EXACT-1.6.2-N2-EVIDENCE.json) · [JSON](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/minecraft/enchantment/sharpness.json)
