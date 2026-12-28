---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "Unit of work"
aula: 1
titulo: "Definição"
duracao: "07:38"
status: transcrita
conteudo_id: 17837
video_id: "6e8466fc-d55f-4253-87a0-c7d957e42649"
temas: []
---

# Definição

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [Unit of work](f420-m03-unit-of-work.md)

← [Eventos de Domínio](../m02-eventos-de-dominio/f420-m02-a02-eventos-de-dominio.md) · [Implementação](../m03-unit-of-work/f420-m03-a02-implementacao.md) →

## Transcrição

**[00:00]** Pessoal, nessa aula nós começaremos a falar sobre o padrão Unit of Work, que é um padrão muito importante, muito interessante, porém bem simples. Nós não teremos provavelmente muita dificuldade em entendê -lo. Bom, esse padrão aparece no livro do Martin Fowler, aquele Patterns of Enterprise Application Architecture, que é um livro bem famoso dele, e ele traz a seguinte definição. O Unit of Work mantém uma lista de objetos afetados por uma transação de negócio. e coordena a gravação das mudanças e a resolução de problemas de concorrência. Um cenário bem comum é que quando nós estamos ali em um determinado use case, nós estamos executando uma lógica de negócio, independente do padrão arquitetural que você esteja utilizando, é bem comum que a gente interaja com vários objetos.

**[00:48]** Então a gente cria ali um pedido, um item de pedido, enfim, nós precisamos atualizar o estoque, tudo dentro daquele... E nós geralmente interagimos com repositórios. Nós utilizamos os repositórios para persistir os nossos objetos. Esses repositórios geralmente são criados em torno dos agregados. Então, às vezes, nós vamos ter interação com diversos repositórios. Mas nós queremos que essas interações, que essas alterações que acontecem, sejam executadas dentro de uma única transação. Porém, nós não queremos também que a nossa camada de aplicação controle essas transações. A nossa camada de aplicação não tem que se preocupar com regra de banco de dados, com lógica de banco de dados e esse tipo de coisa.

**[01:38]** Mas ela deseja que aquela operação seja executada de uma forma atômica, de uma forma isolada, consistente, enfim, garantindo o ácido que nós já conhecemos. Nesse caso, nós precisamos tomar alguns cuidados, porque o nosso fluxo geralmente é esse. Nós temos um use case, nós salvamos, por exemplo, um pedido em um repositório, nós vamos aqui utilizar várias vezes esse exemplo de pedidos, que é um exemplo bem conhecido. Então, nós salvamos ali um pedido no repositório, e aqui eu estou considerando um banco de dados relacional, e o nosso repositório faz a inserção em orders, às vezes ele pode inserir também uma tabela de order. Items ou alguma coisa assim do tipo. E depois ele comita. Beleza. Nós temos aqui a operação sendo executada com sucesso.

**[02:25]** Porém, nós queremos também que dentro dessa mesma transação o nosso estoque seja atualizado. Afinal de contas, eu tenho um novo pedido e eu preciso dar baixa aqui no estoque. Então, o meu use case vai lá e chama o repositório de estoque. Quando nós tentamos atualizar aqui o estoque, tentamos comitar, então nós temos um problema. sei lá, aconteceu algum problema, algum problema de rede, ou então nós tivemos ali um cenário de race condition, tá? E aí nós vamos ter um erro. O problema é que eu já persisti, eu já comitei aquele pedido. Eu não deveria ter feito isso, né? Porque eu quero uma transação atômica. Eu quero que ou tudo isso aconteça ou nada disso aconteça. Afinal de contas eu quero manter ali a consistência das minhas informações.

**[03:13]** Portanto, colocar o commit dentro dos repositórios não é uma boa ideia. Porque o repositório não tem ideia do contexto transacional. Então nós precisamos de alguma forma de que o use case consiga coordenar, ele consiga pelo menos dizer quando inicia uma transação e quando finaliza. Geralmente a transação se inicia logo no começo da execução e finaliza ali no final da execução. Porém, isso tem que ter um controle explícito da nossa parte. E aí que entra esse padrão do Unit of Work. Agora nós vamos criar aqui um wrapper em torno dos nossos repositórios. Então o nosso use case continua interagindo com os repositórios, porém, ele pode dizer para o Unit of Work o momento de comitar.

**[04:01]** Tudo o que aconteceu, todas essas interações aqui com o repositório, elas ficam salvas em memória, elas não são enviadas imediatamente para... o banco de dados, então os repositórios coordenam isso, eles mantêm essas informações em memória, e depois o nosso Unit of Work é responsável por disparar de fato aquelas alterações, por começar a enviar os comandos SQL, ou seja lá qual for o mecanismo de persistência, e ao final ele faz o commit daquela transação. Então nós temos tudo o que aconteceu, todas as mudanças em todos os agregados, agrupados ali, em uma única transação, em uma única unidade de trabalho. E bom, pode parecer simplesmente uma abstração para nós permitirmos a camada de use case gerenciar a transação.

**[04:51]** Porém, vai além disso. Até porque quando nós trabalhamos com DDD, geralmente nós vamos ter um único agregado sendo alterado naquela transação. Pelo menos essa daqui é a regra, tá? Se nós lermos ali o livro do Von Vernon, ele vai falar sobre isso. Nem sempre isso vai acontecer. Se nós tivermos, por exemplo, uma restrição de infraestrutura, onde nós não queremos processar aquilo de forma assíncrona, porque nós não temos um mecanismo de mensageria, pode ser que a gente faça isso de forma assíncrona. Então, existem várias exceções. E aí, ter um Unit of Work é praticamente obrigatório. Porém, mesmo se nós seguirmos essa regra, a risca de alterar um único agregado, porque se eu tenho uma única alteração aqui em Orders, eu posso simplesmente comitar dentro de OrderRepository, porque eu sei que eu não vou ferir aquela consistência transacional, já que o meu agregado delimita a minha fronteira transacional.

**[05:51]** Porém, utilizando o Unit of Work, eu posso também fazer algumas outras coisas interessantes. Eu posso primeiro... centralizar ali alguma lógica de auditoria. Então, se eu precisar, por exemplo, atualizar para todas as entidades alteradas, eu quiser adicionar um campo de última data de atualização. Eu posso fazer isso no Unit of Work. Eu posso criar ali alguns logs, por exemplo. Ou então, mais interessante ainda, eu posso controlar um seguinte aspecto, que é o de emissão de eventos. Então, quando eu altero qualquer coisa no meu domínio, eu vou emitir eventos de domínio, Geralmente eu emito eventos de domínio. Esses eventos de domínio, muitas vezes eles precisam ser publicados num sistema de mensageria, num Kafka, num RabbitMQ.

**[06:44]** Bom, mas eu tenho o seguinte problema, eu posso garantir ali a consistência da minha transação, a atomicidade da minha transação no banco de dados, porém como garantir que os eventos publicados serão de fato enviados para... aquele sistema de mensageria. E se eu cometo a minha transação no banco de dados, mas não consigo emitir os meus eventos por algum motivo, por um erro de rede, às vezes o meu Kafka está indisponível naquele momento, então eu vou ter informações persistidas no banco de dados, porém eu vou ter eventos que não foram emitidos. Então tem aí uma outra inconsistência que o Unit of Work, a implementação correta do Unit of Work junto com um outro padrão vai nos ajudar. A solucionar, tá? Então, essa daqui é a lógica do Unit of Work, mas é claro que nós vamos ver um exemplo prático disso.

---

← [Eventos de Domínio](../m02-eventos-de-dominio/f420-m02-a02-eventos-de-dominio.md) · [Implementação](../m03-unit-of-work/f420-m03-a02-implementacao.md) →
