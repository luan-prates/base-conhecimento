---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Avançando"
aula: 4
titulo: "Pooling"
duracao: "02:18"
status: transcrita
conteudo_id: 18697
video_id: "914d67a4-d0fc-472f-ad52-a40fa73064f3"
temas: []
---

# Pooling

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Avançando](f426-m02-avancando.md)

← [Gerenciamento de conexões](../m02-avancando/f426-m02-a03-gerenciamento-de-conexoes.md) · [Ferramentas essenciais](../m02-avancando/f426-m02-a05-ferramentas-essenciais.md) →

## Transcrição

**[00:00]** Então vamos lá. Se a gente precisar então de altíssima demanda, o que a gente tem que fazer? A gente tem que obrigatoriamente usar uma solução de connection pooling. O que é o connection pooling? É um pool de conexões, um conjunto de conexões que são reutilizadas depois de cada requisição. Em vez de abrir e fechar durante a requisição, ela fica lá esperando. E você vai utilizar ela em vez de abrir uma nova. Vou fazer uma analogia bem boba aqui, bem simples. É como se fosse um táxi. Em vez de você chamar um táxi novo para cada viagem, é como se você tivesse uma frota de táxi te esperando para levar de um lugar para o outro.

**[00:49]** Você usa um e ele volta para o pronto. A próxima pessoa utiliza e reutiliza. E isso... vai reduzir drasticamente o tempo de espera de um táxi para o outro. Então isso reduz drasticamente a latência e o consumo de recursos. A gente não vai precisar abrir, fechar e ter processos de backend para cada requisição. O connection pooling pode ser implementado na aplicação, via driver, ou com ferramentas externas, sei lá, um Ricari, Ricari CP, por exemplo. Ou faz esse gerenciamento de conexões. Mas a melhor prática eu acho que é usar uma camada externa para gerenciamento de conexões.

**[01:38]** Em vez de você deixar isso dentro da sua aplicação, você tem uma camada dedicada a isso para fazer o gerenciamento, um connection pooler, vamos dizer assim. Uma ferramenta que faça só isso, que é dedicada a fazer isso. Vamos no próximo vídeo aqui falar um pouquinho dessas ferramentas, né? Eu comentei no vídeo anterior sobre o PGBouncer, vamos falar dele, entender um pouquinho como ele funciona também. Mas é isso, tá? O Connection Pool, então, é uma solução obrigatória para aplicações que exigem alta demanda, escala para vários usuários. Então, vamos aprofundar um pouquinho aqui nas ferramentas do próximo vídeo.

---

← [Gerenciamento de conexões](../m02-avancando/f426-m02-a03-gerenciamento-de-conexoes.md) · [Ferramentas essenciais](../m02-avancando/f426-m02-a05-ferramentas-essenciais.md) →
