---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Validando a Entidade de Plano + TDD"
aula: 6
titulo: "Criando um trait para as entidades"
duracao: "02:14"
status: transcrita
conteudo_id: 12781
video_id: "db9ae7ff-2c1d-4941-881e-7c63a9807195"
temas: []
---

# Criando um trait para as entidades

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Validando a Entidade de Plano + TDD](f340-m06-validando-a-entidade-de-plano-tdd.md)

← [TDD validar a mudança dos valores da entidade](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a05-tdd-validar-a-mudanca-dos-valores-da-entidade.md) · [Criando interface de repositório da entidade do plano](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a07-criando-interface-de-repositorio-da-entidade-do.md) →

## Transcrição

**[00:00]** Antes de partir para as demais entidades, o que a gente pode fazer? Vamos abrir aqui a nossa entidade de plano, a gente tem a nossa entidade de plano aqui, e perceba que esse processo aqui de criar nossos, vamos dizer, esse método mágico GET e esse de IG, a gente pode repetir isso, até mesmo para facilitar, e facilitou bastante, a gente pode repetir isso em todas as nossas entidades. Nós podemos e vamos. Então o que a gente pode fazer? Eu posso criar um trade para reaproveitar isso em todas as entidades. É uma estratégia que eu utilizo, fica super válida, e a gente vai ter um teste para garantir que não vai quebrar nada ao fazer isso. Como algo que eu vou utilizar em todas as entidades, onde a gente coloca, aqui dentro desse DWORD, eu posso criar aqui dentro de domain, já que é algo específico de domain, vou criar aqui nossas trades, aí eu posso chamar aqui, por exemplo, methods, então normalmente eu coloco methods, magic, trades, trade, entro no namespace, vou colocar o namespace, for, DWORD, domain, trades, aqui a gente cria a nossa trade, com este nome, e tudo aquilo que é comum para todas as entidades, a gente arrasta para aquela trade. Arrasta para cá. Vou rodar o meu teste agora, eu quero que ele fale, acho importante essa filosofia que o próprio Martin Fowler bate bastante nela, ele fala bastante isso, se você fazer os testes falhar, olha só, ele vai falhar, perfeito, falhou, e agora

**[01:44]** a gente vai fazer passar, para isso, basta simplesmente vir aqui, e dar um use, em todas as nossas entidades, vai dar um use no nosso methods, magic, trades. Apenas isso. Vamos ver. Fiz isso, voltou a funcionar normalmente, então com isso agora a gente tem todos os methods magic, ou seja, tudo aquilo que eu posso reutilizar em todas as entidades, centralizado aqui nessa trade. É um recurso exclusivo do PHP, realmente é muito bom. É isso aí, e bora continuar.

---

← [TDD validar a mudança dos valores da entidade](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a05-tdd-validar-a-mudanca-dos-valores-da-entidade.md) · [Criando interface de repositório da entidade do plano](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a07-criando-interface-de-repositorio-da-entidade-do.md) →
