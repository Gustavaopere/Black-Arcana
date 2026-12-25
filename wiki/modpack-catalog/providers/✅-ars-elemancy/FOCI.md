# Ars Elemancy 1.18.3 — focos

As sete [famílias](EQUIPMENT-CATALOG.md) se distinguem pelas bases aceitas. O foco tem três seleções independentes.

1. Na montagem de cada parte, `ISpellModifierItem` soma amplificação por item compatível. Em `getBoostMultiplier`, o despacho usa o nome da escola. Os sete campos individuais de configuração têm padrão 1,0. O builder recebe `2 × buff`.
2. Para preço, `Events.focusDiscount` escolhe o primeiro foco das mãos ou, na ausência, um Curio. Uma parte compatível basta para o desconto sobre o custo bruto. O resultado truncado modifica o preço corrente.
3. Na escolha de variantes dos efeitos, `SchoolFocusMixin` conserva o sucesso prévio e pode reconhecer outro foco no inventário equipado. A resolução de um glifo pode mudar mesmo sem o desconto daquele item.

[Consumidores e exemplos](HOST-CONSUMERS.md) · [Predicados dos glifos](MIXIN.md) · [Curios e status](CURIOS.md) · [Offsets](EXACT-BINARY-EQUIPMENT-1.18.3.md). A cada 20 ticks o foco equipado pode pedir efeitos ambientais ao servidor. Esse callback não inicia uma magia.
