---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Criação de monolitos modulares"
modulo: "Estruturando um monolito modular"
aula: 2
titulo: "Estratégia de dados"
duracao: "07:55"
status: transcrita
conteudo_id: 16830
video_id: "31ed6aab-62bd-4a0f-bfa1-782aff211b51"
temas: []
---

# Estratégia de dados

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Criação de monolitos modulares](../f421-criacao-de-monolitos-modulares.md) › [Estruturando um monolito modular](f421-m02-estruturando-um-monolito-modular.md)

← [Conceitos de camadas de domínio e serviço](../m02-estruturando-um-monolito-modular/f421-m02-a01-conceitos-de-camadas-de-dominio-e-servico.md) · [Implementando arquitetura modular](../m02-estruturando-um-monolito-modular/f421-m02-a03-implementando-arquitetura-modular.md) →

## Transcrição

**[00:00]** vamos entender um pouco mais agora quais as problemáticas de você ter uma integridade referencial entre tabelas de domínios apartados e antes disso vamos dar um passo atrás né como é que funciona ou como que pode ser implementada essa separação em uma arquitetura modulítica. Se você está trabalhando numa arquitetura já monolítica e está migrando para uma arquitetura modulítica, você provavelmente tem na empresa uma base bem robusta, gerenciada por um time de DBAs, geralmente uma base relacional, um SQL Server, um Oracle, talvez um banco com um MySQL, com um Postgres, mas gerenciado por um time centralizado, com um nível mínimo de resiliência, por exemplo, para encurtar ali o tempo que a aplicação ficaria fora do ar, ou seja, RTOs, Recover Time Objectives, ou Recover Point Objectives. Você pode ter esse modelo arquitetural na sua empresa, por exemplo. E como é que você pode separar essas entidades, essas tabelas no seu banco de dados?

**[01:10]** a forma mais simples é não separar. Certo? Você não faz nada, deixa como está. O problema disso é que você vai... Você pode ter um pouco de separação na sua camada de aplicação, mas você vai ter um forte acoplamento no seu domínio de dados, o que dificulta a portabilidade, a migração dessa aplicação para um contexto de microserviços, por exemplo. A separação lógica da camada de persistência contribui fortemente para essa segregação e todos os benefícios que acompanha. Uma segunda forma, um nível mais simples de você fazer essa separação, um outro nível, é separar apenas as tabelas, enfim, remover essa integridade referencial.

**[02:02]** Então, isso permite que você consiga evoluir tabelas de um contexto, por exemplo, do módulo C, sem afetar as tabelas do módulo A. Aqui já vai uma mudança de paradigma. Isso implica que, uma vez tirada essa referência, essa integridade referencial, por exemplo, entre tabelas cross-domínio, você precisa garantir essa consistência a nível de aplicação. Isso é essencial, fundamental. Então, um exemplo prático que a gente vai ver aqui, por exemplo, com uma aplicação, um código em Java. Você tem, por exemplo, a entidade de, sei lá, pedidos de um e-commerce, por exemplo, o carrinho de compras, que está num contexto diferente, num contexto de venda, por exemplo, de orders, e precisa vincular produtos de outra camada de persistência, de outro contexto funcional, que é catálogo ou produtos.

**[03:03]** Se você separar isso em domínios apartados, essa aplicação, esse módulo de vendas, de pedidos, precisa conhecer, de alguma forma, a entidade produtos, ou pelo menos o ID do produto, algum elemento do produto, desse outro contexto funcional. Se você não garantir essa integridade em nível de aplicação, você pode acabar, por exemplo, criando uma venda, um pedido que não tem um lastro com produto real. Esse é um problema que você teria. A base de dados garante essa integridade, mas uma vez tirando essa integridade, você teria que implementar na aplicação. Mas, por outro lado, você ganha de alguma forma em termos de performance, certo? Toda integridade referencial, toda validação que o banco implementa, isso acaba degradando o performance de alguma forma, e você tirando esse vínculo referencial, você, de certa forma, contribui com a velocidade ou a otimização da sua aplicação. Então, prós e contras aqui para você estar ciente.

**[04:16]** Um outro trade-off nesse contexto de separação de tabelas é a duplicidade ou potencial duplicidade de dados. Então, de novo, com integridade referencial, no exemplo que eu dei, se você precisa vincular o produto, por exemplo, para você obter o valor daquele produto. No catálogo de produtos, você tem o produto com aquele preço. Na hora de fechar uma venda, um carrinho de compras ou fechar um pedido, vincular o ID do produto num contexto monolítico com integridade referencial é simples até. Você aponta para o ID e quando você precisa fechar o total do que precisa ser pago, você apenas faz um SELECT com JOIN nessas duas tabelas e traz o valor daquele produto vezes a quantidade que ele apareceu no carrinho de compras, somando tudo, você tem o valor total.

**[05:14]** Já no modelo modulítico, você precisaria consultar o preço do produto e incorporar esse valor dentro de outro módulo e aí acabaria gerando algum tipo de duplicidade. Lembrando, essa duplicidade não é ruim dependendo dos pontos de vista. Pensando em DDD, por exemplo, onde você tem Bounded Context, é natural que você tenha uma reinterpretação daquele valor com base naquele outro contexto. Nesse contexto, o valor do produto vai ser incorporado ao valor do pedido de alguma forma. Ele precisa ser consultado para ser calculado e compor o valor do pedido. E como que você obteria esse valor? Lá na camada superior.

**[06:02]** ou seja, supondo que o módulo de pedido seja o A, ele precisaria acessar o módulo C para consultar se aquele produto é válido, etc., através das camadas expostas de acesso, aqui em interface, por exemplo, consultar os dados daquele produto, os detalhes daquele produto, bem como o preço daquele produto. E esse valor seria incorporado ou reinterpretado de acordo com o contexto de domínio, subdomínio do módulo de pedidos. Uma outra forma de separação dessas camadas de dados, de persistência, seria utilizar esquimas dentro da mesma instância. Depende do banco de dados também, por exemplo, se você vai para um Postgres Oracle, ele tem um conceito de esquima, ou seja, tem um agrupamento lógico desses componentes.

**[06:53]** Em banco de dados como SQL Server, você tem o conceito de DB, ou de banco de dados. O desafiador nesse cenário é você ter que gerenciar diversos tipos de conectividade com a base. Toda vez que você cria uma conexão com a base, você gera um connection pool, e esse pool de conexões, que é uma boa prática, inclusive, ele ocupa espaço de memória, ele ocupa o processamento, e se você tiver muitos bancos de dados, vamos dizer assim, para se conectar acaba se ficando um pouco insustentável esse modelo, mas se for uma implementação relativamente simples como separação lógica de tabelas através de esquimas, vai ajudar bastante, porque aí você só incorpora o nome do esquema naquela consulta, naquele acesso àquela tabela.

**[07:41]** E essa separação de esquema já é um grande passo para você fazer essa portabilidade de uma arquitetura modulística para uma arquitetura microserviçada com suas bases separadas.

---

← [Conceitos de camadas de domínio e serviço](../m02-estruturando-um-monolito-modular/f421-m02-a01-conceitos-de-camadas-de-dominio-e-servico.md) · [Implementando arquitetura modular](../m02-estruturando-um-monolito-modular/f421-m02-a03-implementando-arquitetura-modular.md) →
