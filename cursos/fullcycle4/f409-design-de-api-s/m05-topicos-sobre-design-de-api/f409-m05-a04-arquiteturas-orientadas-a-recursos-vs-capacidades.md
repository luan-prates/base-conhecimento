---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Design de API's"
modulo: "Tópicos sobre design de API"
aula: 4
titulo: "Arquiteturas orientadas a recursos vs. capacidades"
duracao: "04:39"
status: transcrita
conteudo_id: 17031
video_id: "a1d2d12c-11f5-4b93-b528-f5d0d6d072f3"
temas: []
---

# Arquiteturas orientadas a recursos vs. capacidades

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Design de API's](../f409-design-de-api-s.md) › [Tópicos sobre design de API](f409-m05-topicos-sobre-design-de-api.md)

← [Domain-Driven Design (DDD) em APIs](../m05-topicos-sobre-design-de-api/f409-m05-a03-domain-driven-design-ddd-em-apis.md) · [Granularidade e Coesão em APIs](../m05-topicos-sobre-design-de-api/f409-m05-a05-granularidade-e-coesao-em-apis.md) →

## Transcrição

**[00:00]** Olá, pessoal. Então, só relembrando aqui agora como que a gente faz com a questão de Capability Oriented e Resource Oriented. Então, a gente viu, o Resource Oriented é sempre quando a gente tem um recurso de informação que é um CRUD padrão. Então, a gente tem um CRUD que funciona em REST, a gente vai ter o Resource Oriented e a gente tem a diferença para o Capability Oriented, que é quando é um fluxo de capacidades do meu negócio. Então, de um lado eu só faço um CRUD e do outro eu faço operações. Eu realizo realmente regras de negócio dentro do meu código. Então quando a gente tem um Resource Oriented, tudo bem a gente colocar um GetProducts, PostProducts, GetProductsById, PutProducts e DeleteProductsById, por exemplo. Porque eu sei que eu estou alterando só o recurso, só a conta. Então eu simplesmente estou criando uma conta, alterando uma conta, removendo uma conta ou pegando informações de uma conta.

**[00:49]** Então, o Recessor Entity funciona muito bem nesse cenário, tá? Diferente de quando você faz algo além da criação de uma conta, além de simplesmente pegar a conta, validar os dados e criar no Bank de Dados. Você faz funcionalidades. Quando você faz funcionalidades, aí você não pode utilizar um endpoint tão genérico como o Barra Accounts. Você tem que colocar o que realmente é feito. Por exemplo, um Process Payment, Approved Loan, Schedule appointment, generate invoice, send notifications, porque eu sei o que vai ser feito se eu chamar esse endpoint. Não pode utilizar um God Endpoint que a gente viu, que processa o pagamento, aprova o empréstimo, faz o schedule do agendamento, gera a nota fiscal e ainda envia a notificação. Não, a gente tem que separar por endpoints pra que a gente veja realmente acontecendo cada um deles, fica até mais fácil de testar, mais fácil de documentar, mais fácil de utilizar, mais fácil de versionar, mais fácil de tudo, tá? Fica muito melhor dessa forma. Então, novamente, só trazendo a comparação entre eles, a gente tem o Recess Oriented foco em recursos, Capability em ações. A URL fica genérica, barra products, mas aqui fica específica com Process Payment, por exemplo. A operação é um CRUD padrão, porém no Capability Oriented a gente tem específica do domínio, então a gente tem especificidade do que vai ser feito lá dentro.

**[02:04]** No Cache é facílimo no Ursus Oriented, porque eu simplesmente tenho que cachear o objeto. Já no Capability Oriented eu tenho tantas integrações que é quase impossível fazer Cache aqui dentro, tá? A não ser que seja, por exemplo, andar em ski. Complexidade baixa no Ursus Oriented, muito baixa porque é um CRUD. E o Capability Oriented alta porque depende da regra de negócio da empresa, vai depender 100% dela. A flexibilidade de uma assistência oriented é limitada e a capabilidade oriented é alta porque eu posso adicionar funcionalidades, depende muito mais da minha empresa e das regras que eu quero prover ao meu cliente, do que propriamente integração de um objeto. Então, modelagem. Para o MPI Gateway fica um mobile app, para o API Gateway que chama o microserviço, o WebApp que chama o API Gateway para o microserviço. BFF, a gente sempre tem a ideia de criar um para cada fluxo, tá? Então a gente tem um para o celular, para o usuário que usa o celular, um para o usuário que usa o web, um para o usuário que usa CLI, aí geralmente pode subir o custo e a complexidade de eu criar vários, só que a ideia é de você ter um back-end for front-end, tá?

**[03:08]** Principalmente o BFF é muito utilizado quando você tem muitos clientes que cada um tem suas regras, seu front-end, por exemplo. Aí fica legal, tá? O versionamento a gente já viu do V1, V2 e V3, então a gente já tem conhecimento do como funciona. combinar o Resource Oriented com Capabilities, né? A gente não precisa escolher um ou outro. A gente pode ter um CRUD de produto, order e customer, mas a gente tem um Capability de cada um deles que faz a utilização do Resource, né? Então, a gente pode ter um Checkout que utiliza as ordens dos produtos e os customers, a gente pode ter o Process Payment que usa o Product, Order, Customer e o Checkout que for feito e a gente tem o Send Order Confirmation que utiliza todos os três recursos de RUAN e a gente tem que utiliza todos os três recursos aqui de Resource Oriented, utiliza o Checkout, utiliza o Process Payment e o Send Order Confirmation acontece. Então, a gente tem a ordem do que vai acontecendo nesse fluxo, tá? Então, basicamente, o Resource Oriented você tem que utilizar quando é um CRUD simples, ele é um recurso bem definido, o Cache é importante, porque é muito fácil e o padrão REST é adequado.

**[04:13]** Research com Capability Oriented você tem que colocar quando a complexidade de negócio é alta, o processo específico de domínio, a flexibilidade é crucial e a performance não é crítica porque você quer simplesmente atender a demanda ali da regra de negócio, beleza? Então essas são as decisões de arquitetura de como utilizar o Research Oriented e Capability Oriented e definir os seus endpoints melhores ali dentro da empresa, beleza? Então é isso, vejo vocês na próxima aula.

---

← [Domain-Driven Design (DDD) em APIs](../m05-topicos-sobre-design-de-api/f409-m05-a03-domain-driven-design-ddd-em-apis.md) · [Granularidade e Coesão em APIs](../m05-topicos-sobre-design-de-api/f409-m05-a05-granularidade-e-coesao-em-apis.md) →
