# Ars Elemancy 1.18.3 — braceletes

[As sete fichas](equipment/bangles/INDEX.md) separam os deltas do portador dos pedidos feitos sobre a vítima. Em `ElemancyBangle.getAttributeModifiers`, Air, Earth, Fire e Water cobrem as bases reais. Há ainda ramos para Anima (`MAX_HEALTH +4`) e Summon (`SUMMON_POWER +2`). Nenhuma das sete identidades inclui essas duas bases na composição observada. As operações são `ADD_VALUE`.

Os valores condicionais de velocidade são avaliados na consulta dos modificadores. [Curios](CURIOS.md) descreve IDs, sobrescrita e atualização. No [tratamento do dano](HOST-CONSUMERS.md), a arma ou o glifo que gerou a fonte continua sendo a origem do ataque. A aplicação de fogo, congelamento ou Snare pelo listener é distinta do bônus numérico do builder, ausente para Elemancer por causa do mapa de poder. [Offsets do JAR](EXACT-BINARY-EQUIPMENT-1.18.3.md).
