---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Api Gateway"
modulo: "Balanceamento de carga"
aula: 9
titulo: "Hands-on de tipos de balanceadores Pt.2"
duracao: "03:56"
status: transcrita
conteudo_id: 16244
video_id: "190aa6cd-363e-4e9f-8fd2-1148f605ffe3"
temas: []
---

# Hands-on de tipos de balanceadores Pt.2

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Api Gateway](../f408-api-gateway.md) › [Balanceamento de carga](f408-m03-balanceamento-de-carga.md)

← [Hands-on de tipos de balanceadores Pt.1](../m03-balanceamento-de-carga/f408-m03-a08-hands-on-de-tipos-de-balanceadores-pt-1.md) · [Hands-on de tipos de balanceadores Pt.3](../m03-balanceamento-de-carga/f408-m03-a10-hands-on-de-tipos-de-balanceadores-pt-3.md) →

## Transcrição

**[00:00]** Bom, o provisionamento já finalizou. Acho que agora, como a topologia não é muito diferente do exemplo anterior, eu vou só mostrar para vocês como ficou a configuração do Application Load Balancer nesse contexto. Então, vou vir aqui em EC2. Vamos vir aqui em Load Balancers, aqui está o nosso Load Balancer, que é Round and Round, e aqui você pode ver que a regra padrão está com fixa de responsa, onde ele vai responder com 404, caso ele não der, match com nenhum critério de roteamento e aqui na tabela de rotas a gente pode ver que tem o path pattern users ou users qualquer outra URL adicional, ele vai redirecionar para um nó 2 seguindo se ele também for um dns apilaboratorio.com.br e para o laboratorio.com.br, se caso vier só esse DNS aqui sem o subdomínio, ele direciona para o nome.

**[01:18]** E aqui está a regra padrão. Voltando aqui para as nossas instruções, então a primeira coisa que eu vou fazer, eu vou exportar as conversões de DNS e IP como a gente já vinha fazendo nos nossos exemplos. E aqui está o DNS e o IP público desse DNS. Vamos fazer aqui um teste para ver se está dando 404. Então, eu estou usando o DNS aqui que eu trouxe, que é o DNS do Load Balancer. E vou tentar fazer uma chamada diretamente para o DNS. Então, aqui ele já respondeu como 404. E eu vou fazer o mesmo teste para o path bar users que a gente tem ali na nossa configuração do load base de rotamento. Então ele respondeu como 404 também.

**[02:18]** Aqui, para a gente poder resolver como a gente não tem para esse contexto esse DNS de fato publicado, então eu estou usando o comando curr com a visão de configuração de resolve, onde eu passo para ele qual é o DNS porta, o endereço de IP que eu exportei daquele DNS. Então, quando eu mandar com esse DNS na URL, ele vai e a definição de porta que é 80, que é implícita por ser uma chamada HTTP, então ele vai trocar esse DNS porta pelo endereço de IP e ele vai acabar mandando no header a definição desse DNS aqui pra gente poder fazer o teste então a definição desse DNS aqui para a gente poder fazer o teste.

**[03:19]** Então, vamos executar aqui. Então, como estava previsto lá, o Node 2 respondeu e vamos fazer o mesmo teste para aplicar a rota para o laboratório.com.br, que teoricamente ele deveria cair no Node 1. E ele caiu no Node 1. Bom, para esse laboratório seria isso. Vamos só fazer o cleanup do nosso ambiente. Após executar o comando aqui, somente certifique-se de voltar aqui no CloudFormation e verificar que ele está com delete in progress.

---

← [Hands-on de tipos de balanceadores Pt.1](../m03-balanceamento-de-carga/f408-m03-a08-hands-on-de-tipos-de-balanceadores-pt-1.md) · [Hands-on de tipos de balanceadores Pt.3](../m03-balanceamento-de-carga/f408-m03-a10-hands-on-de-tipos-de-balanceadores-pt-3.md) →
