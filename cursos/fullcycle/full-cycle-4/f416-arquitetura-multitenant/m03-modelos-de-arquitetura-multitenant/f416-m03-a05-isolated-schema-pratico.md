---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Multitenant"
modulo: "Modelos de arquitetura multitenant"
aula: 5
titulo: "Isolated Schema - Prático"
duracao: "07:22"
status: transcrita
conteudo_id: 16312
video_id: "c8edd7cc-5e37-49db-b331-3d3c04742d07"
temas: []
---

# Isolated Schema - Prático

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Multitenant](../f416-arquitetura-multitenant.md) › [Modelos de arquitetura multitenant](f416-m03-modelos-de-arquitetura-multitenant.md)

← [Shared Database, Isolated Schema](../m03-modelos-de-arquitetura-multitenant/f416-m03-a04-shared-database-isolated-schema.md) · [Shared Database, Shared Schema](../m03-modelos-de-arquitetura-multitenant/f416-m03-a06-shared-database-shared-schema.md) →

## Transcrição

**[00:00]** Olá pessoal, seja bem-vindo à quinta aula do segundo módulo. Nesta aula nós vamos ver um exemplo real de como trabalhar com o Share Database Isolator Schema. Tudo bem? Vamos avançar então. Vamos só recapitular o que é esse módulo, esse modelo de trabalho. É um banco de dados compartilhado, um servidor de banco de dados compartilhado. Cada tenant tem seu esquema ou conjunto de tabelas e também promove um bom isolamento lógico. Ou seja, você tem ali os esquemas separados por tenant. Agora vamos ao nosso cenário de estudo de caso. Imagine que você é uma software house que fabrica a plataforma SAIS para gestão de marketing para PMS. que fabrica a plataforma SAIS para gestão de marketing para PMS.

**[00:51]** Primeiro requisito do produto, SAIS de gestão de marketing digital. Segundo, seus clientes são pequenas e médias empresas, são PMS. E os dados que você vai ter ali dentro são campanhas, leads, clientes finais, que têm uma sensibilidade moderada. Vamos ver quais são os requisitos chaves para esse tipo de cliente. Custo-benefício, ou seja, o teu software vai ter um preço acessível. No momento que você tem um único banco de dados ali, instanciado na tua cloud, com certeza o teu preço vai ser mais acessível no final do que se você tivesse várias instâncias de banco de dados ali inicializadas na cloud. O isolamento de dados também é adequado, ou seja, tem dados sensíveis ali de clientes. Então a privacidade e a competitividade tem que ser um requisito primordial nesse tipo de software.

**[01:41]** Então faz sentido você separar em esquemas separados. A performance também ela tem que ser confiável ou seja a resposta é rápida momento que eu tô fazendo um acesso a tabela faz uma inserção da tabela eu não posso concorrer com outro cliente também que tá fazendo acessos e inserções e manipulações nos dados daquela tabela como problema que nós temos de logo ok e a facilidade de gestão e evolução também ou seja o cliente ali é muito dinâmico trabalha com venta melhor com marketing precisa que você como software house viva esse dinamismo também então lança produtos rápidos porque vai estar fit com o mercado porque ele tem que lançar primeiro Ok e vamos imaginar aqui uma implementação na prática como seria isso então eu tenho um banco de dados posto aqui de pé tá então se você, eu tenho um banco de dados posto aqui de pé, tá? Então, se você olhar, eu tenho um banco de dados ali, chamado Aula 2, que é a instância do meu banco, e eu tenho ali vários esquemas. No caso aqui, eu tenho um esquema public, que é o esquema padrão do banco posto, e eu tenho ali um esquema só para nosso cliente chamado Agência Alpha.

**[02:45]** Então esquema só para o nosso cliente chamado agência alfa. Então eu tenho ali agência alfa esquema, como é que está aqui o comando ali SQL para criar esse esquema, create esquema agência alfa esquema, e nós temos ali também o comando SQL para criar esse script da tabela, a query de criação da tabela. Então se você for ver, é um único esquema com várias tabelas. Quanto mais agências forem adquirindo o teu software, mais esquemas desses vão estar alinhados aqui embaixo e mais tabelas semelhantes a elas vão estar em cada esquema desse. Então, é um único servidor de banco de dados centralizado, os esquemas são dedicados por empresas, por exemplo, como eu falei, a agência Alpha, e a aplicação é única e inteligente. O que acontece? Ah, Dantas, eu tenho uma aplicação, eu tenho um único banco de dados, como é que eu sei onde ele vai fazer o esquema correto? Pelo usuário identificado lá na ponta, ele consegue, no momento do seu sistema, executar a consulta, ele sabe direcionar ali, rotear para o esquema correto.

**[03:45]** Tá bom? Por que faz sentido para a PMR neste caso? Quais são as vantagens deste modelo? A eficiência de custo. É menor o custo por tenant, né? Uma massa de dados, é um servidor único, então eu consigo centralizar ali. Imagine o backup também, o upgrade dessas tabelas. Um outro PME tem, sei lá, um milhão de produtos, um milhão de clientes, e o de cá só tem 10 mil. Então, com certeza, o custo é diferente desses clientes, ok? Existe também um bom isolamento de dados. Não é igual, sigo o tenant, mas esfornece sim uma separação ali, eu não consigo fazer uma consulta em uma única tabela select asterisco from clients, clientes, e aí customers no caso, e aí eu vou trazer todos os clientes de todos os tenants, então é meio complicado isso, não tem esse risco porque você está em esquemas separados.

**[04:40]** A gestão simplificada do banco, ou seja, backups, como eu falei, e pets daquele banco, daquele cliente, é mais separado. Chego ali, preciso rodar um pet de segurança, um pet de atualização, ou de correção, eu vou naquele cliente ali que está dando aquele problema ou eu executo somente naquele. Se for uma coisa global, aí já fica um pouco diferente. A performance utilizada, ou seja, tabela de usuários daquele cliente, se tiver sem registro é daquele dali, ela vai performar de um jeito e se aquele usuário ali tiver um milhão de usuários é diferente também a performance daquela tabela da consulta que ele vai rodar ali ok? e a implementação de novas funcionalidades também é rápida agilidade de desenvolvimento eu tenho ali uma quantidade, está no esquema certo está no banco certo, se for personalizar para aquele cliente, é uma forma mais fácil também de fazer. E para nós que somos provedores desse software, quais são os desafios que nós encontramos nesse cenário?

**[05:31]** Gerenciamento de esquemas, automação de criação em migration é completa, quando eu for evoluir meu sistema, eu vou rodar essa migration, vou ter que rodar em N esquemas. Se for uma coisa isolada, é mais fácil rodar somente para aquele cliente. Mas mesmo assim é difícil gerenciar. Por exemplo, eu vou criar uma migration que vai executar só no esquema tal. E aí quando ela executar, ela vai ver que nos outros não vai executar e aí ela vai dar a continuidade ali no sistema, mas vai ter mais uma migration ali no seu sistema de gerenciador de migrations, que vai atender um único cliente. O monitoramento da performance de cada um é mais complexo para identificar quem é o vizinho barulhento ali, quem é aquele cara que está consumindo muito ali do teu hardware e os outros estão sendo impactados. Muitos clientes estão reclamando de lentidão no sistema.

**[06:18]** Quando vai ver, é o Luizinho ali e ele está ali escaneando o teu banco, está trazendo seus dados, está fazendo muita consulta que não deveria. Então, a gente tem que monitorar e tem outras técnicas para poder equilibrar um pouco esse uso também. Um exemplo, o HitLimit é uma delas. Alterações de esquema em larga escala também. É mais complexo. A aplicação muda em todos os esquemas e aí você vai ter que atualizar, como eu falei em cima e aí fecha o nosso conhecimento então a gente sabe com essas vontades de trabalhar o isolamento é o fator principal tá E se você tiver size para cliente de médio porte talvez faz sentido você tem esquemas tá dessa forma cliente separado por esqu tá bom? Mas aí também tem suas pegadinhas ali, que é gerenciar isso é mais complexo, ok?

**[07:07]** Na próxima aula nós vamos falar do share database e share esquema, que é o modo, o modelo de bootdance mais usado hoje no mercado, tá ok? Obrigado e te vejo na próxima aula.

---

← [Shared Database, Isolated Schema](../m03-modelos-de-arquitetura-multitenant/f416-m03-a04-shared-database-isolated-schema.md) · [Shared Database, Shared Schema](../m03-modelos-de-arquitetura-multitenant/f416-m03-a06-shared-database-shared-schema.md) →
