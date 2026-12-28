---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Multitenant"
modulo: "Modelos de arquitetura multitenant"
aula: 4
titulo: "Shared Database, Isolated Schema"
duracao: "06:53"
status: transcrita
conteudo_id: 16311
video_id: "6f8b17d0-2e4b-4efa-80a4-c8c0ca80fd31"
temas: []
---

# Shared Database, Isolated Schema

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Multitenant](../f416-arquitetura-multitenant.md) › [Modelos de arquitetura multitenant](f416-m03-modelos-de-arquitetura-multitenant.md)

← [Single-Tenant - Prático](../m03-modelos-de-arquitetura-multitenant/f416-m03-a03-single-tenant-pratico.md) · [Isolated Schema - Prático](../m03-modelos-de-arquitetura-multitenant/f416-m03-a05-isolated-schema-pratico.md) →

## Transcrição

**[00:00]** Olá pessoal, seja bem-vindo à quarta aula do segundo módulo. Nessa aula vamos falar sobre Share Database Isolated Schema, que é o primeiro passo para o Multitenant ser eficiente. Ok? Vamos lá então. O que é o Share Database Isolated Schema? Traduzindo, é o banco de dados compartilhado e o esquema isolado. Então, todos os tenants compartilham o mesmo servidor de banco de dados e a mesma instância do banco de dados. Cada tenant possui o seu próprio conjunto de esquemas ou tabelas distintas. Vamos voltar a nossa analogia do prédio de apartamentos. Imagina o seguinte, o prédio representa o servidor de banco de dados. A entrada da água e energia da concessionária representa a instância do banco de dados.

**[00:53]** E cada caixa d'água ali representa um esquema, por exemplo, de um apartamento. Então, a caixa d'água do apartamento 1 é diferente da caixa d'água do apartamento 2. Então, cada um ali bebe da sua água separadamente. Se um usa mais, vai usar ali, no outro usa menos. Está tudo separadinho, está tudo isoladinho, tudo mais organizadinho, ok? Quais são as características-chave de trabalhar com esse tipo de moto, modelo? O servidor de banco de dados é compartilhado, ou seja, um único servidor, todo mundo está ali dentro dele. O isolamento é feito logicamente, através de esquema ou tabela. Como assim? Eu vou ter um esquema tenant A esquema, tenant B esquema, ou eu vou ter o tenant A users, que é a tabela, ou tenant B users, que é a tabela de usuários do tenant B.

**[01:46]** A aplicação é compartilhada, ou seja, você não precisa instalar a sua aplicação em vários clientes. Você tem uma única aplicação que faz acesso a esse banco de dados e ele consegue separar certinho através de quem fez a requisição para qual esquema ele vai fazer a consulta ou o statement ali. O balançamento de custo é isolamento. Isso é um compromisso estratégico. Eu tenho que saber balancear esse custo, tá bom? Eu tenho que saber isolar bem esses dados. Então, é uma característica chave de você trabalhar já com esse tipo de metodologia. E quais são as vantagens de trabalhar no Shared Database e isolamento de esquema? A melhor utilização de recursos. Com certeza, comparado com o SegoTenant, você vai ver ali que em vez de você instalar mil bancos de dados para mil clientes, você vai ter um banco de dados e mil clientes. Entendeu?

**[02:37]** Então, com certeza, esse custo seu vai descer drasticamente. O nível de isolamento é muito bacana. Ele é mais robusto do que o shared schema, que é o tradicional que nós vamos ver nas próximas aulas. Então, eu tenho ali um schema que vai ter os dados daquele cliente, com certeza ele não vai estar misturado nas tabelas do outro schema do outro cliente. Então, é um bom isolamento ali, bem bacana. A gestão de banco de dados ela é simplificada. Os backups e upgrades são centralizados, ou seja, eu vou fazer o backup do tenant tal, vou fazer o upgrade do tenant tal. Então você consegue achar facilmente ali o cliente que está relacionado à tua operação. Você também tem a flexibilidade de customizar por tenant. Um exemplo, o tenant tal está querendo instalar uma extensão que ele está fazendo uma melhoria no software.

**[03:28]** Uma extensão do UED, por exemplo. E aí o tenant B não precisa. Então você vai lá, coloca no tenant que requisitou, não impacta os outros e está tudo certo. Todo mundo vive feliz. Ok? Vamos falar agora das desvantagens. O outro lado da moeda. A complexidade de gerenciamento desses esquemas aumenta drasticamente também. Você tem mil clientes, mil esquemas. Você tem 10 mil clientes, 10 mil esquemas para dar manutenção. Conforme a tua empresa vai crescendo, o número de esquemas vai crescendo também e isso aumenta o teu trabalho ali, da tua equipe de dar manutenção nisso. Com certeza vai ter o vizinho barulhento, é um único banco de dados. CPU, memória e IOPS do banco é destinada para todos os seus clientes, independente da forma que você está organizando os dados dentro. Aquele cliente que usa mais o teu banco de dados vai consumir mais recursos perante aquele que usa menos, e aquele que usa menos e esse que usa menos vai ser impactado, logicamente.

**[04:28]** As atualizações desses esquemas são mais complexas. Imagine você ter que rodar migrations em mil bases, em 10 mil bases dessas, 10 mil esquemas. Então, é mais complexo, é mais trabalhoso do que você ter um único esquema e atualizar ali, todos os clientes estão impactados. E a escalabilidade horizontal é limitada. é mais trabalhoso do que você ter um único esquema e atualizou ali, todos os clientes estão impactados. E a escalabilidade horizontal é limitada. Ok. Tipo, você fazer uma operação de shared, por exemplo, onde você vai separar logicamente ali os dados de clientes, tá? Os tenants. É complexa quando você trabalha com esquema. Quando é uma única tabela ali, um único esquema é muito mais fácil, tá? Beleza, dados. Formas de vantagem, formas de desvantagem. E quando é que eu vou escolher o Shared Database realmente? E esse Isolated Schema? Quando você tiver um volume moderado de tenants. Centenas, um pouco de milhares. Dez mil, cem mil clientes. É insanidade já você ter esse tipo de modo. Imagina você atualizar 10 mil bases de dados. É coisa de muita coisa, tá?

**[05:27]** Requisitos de isolamento de dados são moderados a altos, tá? É exigência do cliente, o teu cenário, o teu SAS ali. Ele precisa que realmente o seu cliente, tipo, eu tenho um SAS em nuvem que é para posto de saúde. Então, cara, faz sentido você ter cada posto de saúde ali do teu cliente sem um esquema separado, ok? A migração de single tenant para multi-tenant é mais fácil você sair do mundo single para o mundo multi se você já partir para o isolante de esquema. Por quê? Você copia, faz o dump da base lá no servidor lá do cliente, lá local, e vai aqui e instala no esquema separado. Bom, já foi. Não precisa fazer a mesclagem das tabelas que tem outros talents. Ok? Importou lá, exportou lá, importou aqui.

**[06:13]** Todo mundo feliz. Resumindo, Dantos. Tá? Equilíbrio eficaz entre isolamento e eficiência. Tá bom? Um desafio de trabalhar com este modo é gerenciar e escalar, ok? Como nem tudo na vida tem seus pós e contas, existem ali essas vantagens e desvantagens de trabalhar com esse modelo, tá bom? É um ótimo modelo para começar, mas a longo prazo ele começa a te dar dor de cabeça, ok? Na próxima aula vamos ver um exemplo prático para fortalecer esse conhecimento e você entender melhor quando e quando não usar esse tipo de modelo. Ok? Obrigado e te vejo na próxima aula.

---

← [Single-Tenant - Prático](../m03-modelos-de-arquitetura-multitenant/f416-m03-a03-single-tenant-pratico.md) · [Isolated Schema - Prático](../m03-modelos-de-arquitetura-multitenant/f416-m03-a05-isolated-schema-pratico.md) →
