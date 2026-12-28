---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Domain Services"
aula: 5
titulo: "Realizando cálculo com OrderService"
duracao: "03:00"
status: transcrita
conteudo_id: 7696
video_id: "37daff11-8bb3-46f1-8872-ecf2ac319105"
temas: []
---

# Realizando cálculo com OrderService

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Domain Services](f319-m07-domain-services.md)

← [Definindo OrderService](../m07-domain-services/f319-m07-a04-definindo-orderservice.md) · [Definindo políticas de Reward](../m07-domain-services/f319-m07-a06-definindo-politicas-de-reward.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente definiu aqui como que vai ser esse nosso serviço. Agora eu preciso criar esse serviço, a gente vai implementar esse cara aqui, é bem simples, mas o nosso teste ele tem que bater. Então eu vou fazer o seguinte, eu vou criar aqui um order.service.ts, export default class OrderService, aqui pra gente, olha só galera, parece mentira né? Olha o que o Copilot fez aqui, ele criou um static total onde a gente recebe uma lista de order, ele retorna um number, ele vai dar um reduce aqui pra gente, que é um acumulador de cada ordem e ele vai somar o total de cada ordem aqui pra gente. Galera, essa aqui o Copilot acertou, vamos só importar a ordem aqui que a gente precisa, tá? E uma vez que a gente importa essa ordem aqui pra gente, ele tá falando que não consegue somar os nossos tipos de ordem com o número, deixa eu tentar entender, ele tá pegando aqui pra gente o total, orders.total, orders.reduce, acumulador, onde, ah, aqui ó, esse cara aqui é um método. Show de bola, foi quase, foi quase, mas vamos

**[01:46]** ver se agora galera, então a gente consegue ter o total de cada ordem nossa. Como que eu sei que esse cara aqui realmente tá funcionando? Vou voltar pro meu teste, tá? Vou importar o nosso OrderService aqui, e vamos ver se esse cara vai funcionar, eu tenho que rodar meus testes e tem que ter esse valor, então vamos nessa aqui, eu vou dar um run aqui pra gente, vamos nessa, ele tá verificando, rodou e passou. Então galera, conseguimos implementar mais um OrderService aqui pra gente, tá? E esse camarada tá conseguindo fazer essa soma. Então perceba que esse aí é um exemplo bem clássico do que a gente poderia utilizar em relação ao Domain Service, tá? Espero que você tenha entendido, espero que tenha cada vez ficado mais claro aí pra você, tá? E daqui pra frente a gente vai continuar com os nossos padrões. Um grande abraço pra você, tudo de bom, e até o nosso próximo vídeo.

---

← [Definindo OrderService](../m07-domain-services/f319-m07-a04-definindo-orderservice.md) · [Definindo políticas de Reward](../m07-domain-services/f319-m07-a06-definindo-politicas-de-reward.md) →
