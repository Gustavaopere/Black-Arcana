# Protection — sobrescrita de recurso vanilla

**Apothic Enchanting 1.6.2 · Nível 2 · contrato técnico estático.**

O JAR empacota `data/minecraft/enchantment/protection.json` sob o ID `minecraft:protection`. Registra nível máximo nominal IV, peso 10, custo de bigorna 1 e faixa nominal de potência `1 + 11 × (L − 1)` a `12 + 11 × (L − 1)`. O provider também publica uma remoção de `minecraft:protection` da tag `minecraft:exclusive_set/armor`. O conjunto efetivo depende dos demais recursos carregados.

Armadura na tag `minecraft:enchantable/armor` e slot `armor` fornecem `minecraft:damage_protection` pelo efeito aditivo **`1 + 1 × (L − 1)`**. O predicado exige que a fonte não tenha `minecraft:bypasses_invulnerability`. O alvo do cálculo é o portador da armadura quando o host resolve a proteção. O JSON não define projétil, área, cooldown ou pagamento por golpe. O valor do efeito é argumento do cálculo host, e a perda final de vida depende das demais etapas.

O resultado pode combinar com outros efeitos de mitigação conforme a compatibilidade e o nível efetivo resolvido. Black Arcana, RPG Skill Tree e Enshrouded devem distinguir o pipeline de proteção vanilla das suas próprias resistências e consequências. O selo confirma a sobrescrita e a alteração de tag na distribuição; a prioridade do datapack, caps e QA de combate seguem pendentes. [Escopo e reprodução](../EXACT-1.6.2-N2-SCOPE.md) · [Selo](../EXACT-1.6.2-N2-EVIDENCE.json) · [JSON](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/minecraft/enchantment/protection.json)
