# Steadfast

**⚠️ Contrato técnico parcial — Apotheosis 8.9.0, JAR físico.**

## Identidade e proveniência

ID apotheosis:boots/ability/steadfast; codec apotheosis:attribute_toggle; affix_type ability; Minecraft 1.21.1; JAR Apotheosis-1.21.1-8.9.0.jar, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e. Recurso data/apotheosis/affixes/boots/ability/steadfast.json, SHA-256 b5a58394b73f4b276f0446ea6c65f2430c09489749edf22e57995dc7a22cc8d1. [Dossiê físico](../../../EVIDENCE-8.9.0-PHYSICAL-DRIFT.md). Divergência da modlist 8.8.0; sem promoção de certificados antigos.

## Ativação, parâmetros e efeito

Habilidade de botas que alterna a supressão dos bônus de minecraft:generic.movement_speed, minecraft:generic.step_height. Raridades apotheosis:mythic; pesos declarados {"pinnacle": {"quality": 0.75, "weight": 20}}; exclusões ["apotheosis:boots/ability/unhurried", "apotheosis:boots/ability/surefooted"]. Independente do nível do afixo. Apenas botas equipadas em FEET alimentam getWornAttributes. handleToggle(ServerPlayer) suprime todos se nenhum suprimido, senão libera todos. getCappedValue limita o valor vivo por min(valor, cap calculado com base e modificador de sprint retido). Não implica zerar atributo. Ver offsets e fórmula no dossiê.

## Targeting, estado e integração

Alvo: próprio jogador. Dano, cura, projétil, AOE e alcance ofensivo N/A. Sem custo/cooldown explícito no corpo handleToggle; rota integral de input/payload não comprovada. Attachment AttributeToggles armazena Set suprimido; prune retém apenas atributos das botas atuais; sync é chamado nas mudanças observadas. Persistência, cache em troca de equipamento e consumidores finais pendentes. Pontos observáveis: AttributeToggleAffix.handleToggle, getWornAttributes, AttributeToggles.getCappedValue e LivingEntityMixin.

## Validação e pendências

JSON e bytecode físico inspecionados. Fechar registro do attachment, input/payload, consumidores de movimento/step e leitores materiais. NO_MUTATION / fail-closed / NOT_VERIFIED / NOT_TESTED.
