---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "Lock pessimista e otimista"
aula: 1
titulo: "Introdução"
duracao: "01:04"
status: transcrita
conteudo_id: 17840
video_id: "96104952-251e-4337-b15d-c51c109c2242"
temas: []
---

# Introdução

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [Lock pessimista e otimista](f420-m04-lock-pessimista-e-otimista.md)

← [Dispatch de eventos no Unit of Work](../m03-unit-of-work/f420-m03-a03-dispatch-de-eventos-no-unit-of-work.md) · [Identificando race conditions](../m04-lock-pessimista-e-otimista/f420-m04-a02-identificando-race-conditions.md) →

## Transcrição

**[00:00]** Bom pessoal, nós implementamos então na última sessão o Unit of Work lá no nosso projeto, porém nós ainda não chegamos a falar sobre resolução de problemas de concorrência, que é a última parte da definição desse padrão, é uma parte muito importante, por isso nós estamos inclusive dedicando uma sessão exclusivamente para ela. Porém nós iremos falar especificamente sobre resolução de concorrência, de problemas de concorrência, utilizando... dois mecanismos distintos, que é o lock otimista e o lock pessimista. Se fosse para nós entrarmos em mais detalhes, falarmos sobre race condition de uma forma mais detalhada, nós teríamos que provavelmente entrar ali em níveis de isolamento de uma transação no banco de dados, que difere às vezes de um banco de dados para outro.

**[00:46]** Então é um assunto bastante complexo e abrangente. E não é o nosso objetivo... entrar em detalhes de implementação de banco de dados. Nós iremos focar aqui nesses dois mecanismos, lock pessimista e lock otimista, utilizando, claro, o exemplo da nossa aplicação.

---

← [Dispatch de eventos no Unit of Work](../m03-unit-of-work/f420-m03-a03-dispatch-de-eventos-no-unit-of-work.md) · [Identificando race conditions](../m04-lock-pessimista-e-otimista/f420-m04-a02-identificando-race-conditions.md) →
