# Compatibilidade e perfuração do tridente

**Apothic Enchanting 1.6.2 · Nível 2 · contrato técnico estático.**

`TridentItemMixin.supportsEnchantment` aceita o resultado da classe base e também `minecraft:sharpness`, `minecraft:looting` e `minecraft:piercing`. O suporte ao item é um gate distinto da tag de item primário usada na mesa. O arco lógico próprio da perfuração aparece no projétil `ThrownTridentMixin`.

1. No final do construtor do tridente lançado, o lado servidor lê `EnchantmentHelper.getPiercingCount` com a stack de pickup como arma e munição e grava o contador convertido em `byte`.
2. No início de `onHitEntity`, se o nível for positivo, cria o set de IDs quando necessário e cancela processamento para ID já contido. O mixin guarda a velocidade corrente antes do impacto.
3. No final de `onHitEntity`, registra o ID atingido. Enquanto o tamanho do set for ≤ nível de perfuração, limpa `dealtDamage` e restaura a velocidade. Isso delimita a continuação solicitada pelo provider. Colisão, validade do alvo e dano permanecem com o host.

Com nível efetivo convertido positivo, o caminho permite ao host processar novos alvos distintos após os primeiros impactos. O mixin não introduz raio, novo tipo de dano, mana, cooldown nem custo extra por impacto. A quantidade de alvos realmente atingidos depende da trajetória, das colisões e da execução do mixin. A receita converte Inert Trident em tridente vanilla com as condições próprias de [Infusão de tridente](../infusions/trident.md).

Para perks e Mastery, cada impacto precisa preservar a identidade do projétil, do dano e do dono da arma no host. As verificações estáticas cobrem a whitelist, as injeções e o estado interno da perfuração. PvP, colisões e composição com outros mixins seguem pendentes em jogo. [Escopo e reprodução](../EXACT-1.6.2-N2-SCOPE.md) · [Selo](../EXACT-1.6.2-N2-EVIDENCE.json) · [ThrownTridentMixin](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/mixin/ThrownTridentMixin.java)
