---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Multitenant"
modulo: "Modelos de arquitetura multitenant"
aula: 6
titulo: "Shared Database, Shared Schema"
duracao: "06:42"
status: transcrita
conteudo_id: 16313
video_id: "03702275-bf02-4319-8001-36fd633843ef"
temas: []
---

# Shared Database, Shared Schema

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Multitenant](../f416-arquitetura-multitenant.md) › [Modelos de arquitetura multitenant](f416-m03-modelos-de-arquitetura-multitenant.md)

← [Isolated Schema - Prático](../m03-modelos-de-arquitetura-multitenant/f416-m03-a05-isolated-schema-pratico.md) · [Shared Schema - Prática](../m03-modelos-de-arquitetura-multitenant/f416-m03-a07-shared-schema-pratica.md) →

## Transcrição

**[00:00]** Olá pessoal, seja bem-vindo a nossa sexta aula do segundo módulo, que vamos falar sobre Share Database e Share Schema. Traduzindo, isso que é a máxima eficiência e escalabilidade sobre esse tema que nós temos hoje, ok? Mas o que é Share Database e Share Schema? Traduzindo, é o banco de dados compartilhado e o schema compartilhado. Ou seja, todos os tenas, eles usam o mesmo servidor de banco de dados, a mesma instância, e o mesmo conjunto de esquemas e tabelas. Ok? O isolamento, ele é puramente lógico, via coluna tenant ID, proprietário ID. Ok? Um exemplo aqui, por exemplo, eu tenho a tabela de usuários, eu vou ter, obrigatoriamente, uma coluna chamada tenant ID, e Eu vou ter obrigatoriamente uma coluna chamada Tenant ID. E eu vou ter ali o restante das minhas colunas relacionadas ao usuário.

**[00:50]** Então eu tenho aqui o Tenant ID 1, João, 2, Maria, 3, Pedro e 4, Tiago. Poderia ser 1, 1 aqui, 3 e 4 ou 2 e 3. E o Tenant ID, o nosso cliente 1, seria 2 usuários, por exemplo. Vamos falar ali da analogia do prédio. Então, é um prédio grande, onde todos compartilham ali a caixa d'água, o correio, a energia elétrica. E ali, em algum momento, tem uma tagzinha, uma fita, identificando que aquilo é do proprietário tal, não é do proprietário fulano. Então, é a etiqueta que identifica ali de quem é, a que ele pertence, mas está tudo dentro do mesmo balaio, do mesmo armário, por exemplo. Ok? A característica chave de trabalhar com esse modelo. Primeiro, é um banco de dados completamente compartilhado, ou seja, um único esquema lógico para todo mundo, normalmente é o public mesmo, tá? Então, está todo mundo ali trabalhando dentro do public, e as tabelas também estão todas ali, todo mundo trabalhando na mesma tabela, tá?

**[01:51]** O isolamento, ele é lógico ou seja a filtragem é feita via dados no momento você faz a sua consulta ali a mente você vai filtrar a esse tente a aplicação é consciente de que existe um tênis então toda consulta é necessário adicionar um filtro ué tem gente é de igual a um por exemplo é obrigatório toda consulta tem o cliente é de envol, tá? E a máxima eficiência de recursos, ou seja, mais tenants no único servidor, ok? Então, quantos tenants você for tendo dentro da empresa, o servidor ali vai escalando ali, mas é um único servidor, ok? Quais são as vantagens de trabalhar com esse modelo? Maior eficiência de custos, ou seja, você vai ter uma otimização da sua infraestrutura, ok? Tá sua infraestrutura, ok? Então todo mundo trabalhando no servidor, é mais barato do que ter vários servidores. A faixa manutenção e atualização, ou seja, rodei um patch, rodei uma atualização, rodei uma correção, fiz uma migration ali, então todos os clientes vão ser vantajados em cima dessa mudança que a gente fez ali, dessa evolução.

**[02:40]** A escalabilidade horizontal é simplificada, ou seja, eu consigo fazer o share de uma maneira muito mais simples que é a separação de forma mais lógica ainda, tipo, particionar esses dados ali por cliente ok? eu tenho uma melhor utilização do pool de conexões quando a minha aplicação conecta num banco de dados ele abre um pool de conexões ali, ele deixa algumas conexões max abertas e algumas aí do ali esperando serem usadas. Ou seja, quando eu tenho vários clientes e um único pool de conexões, eu consigo gerenciar melhor isso do que eu ter vários pools abertos ali para gerenciar. Implementação ágil de novas funcionalidades, ou seja, eu consigo fazer rollout mais rápido ali, consigo integrar mais funcionalidades, ou seja, eu consigo fazer rollout mais rápido ali, consigo integrar mais funcionalidades mais rápido, porque eu estou trabalhando com um único esquema.

**[03:28]** Ok? E quais são as desvantagens de trabalhar com esse modelo? Eu tenho um isolamento menor de dados, ou seja, está todo mundo no mesmo tabelão lá, está todo mundo lá dentro. Quando eu rodo uma consulta sem o R, eu trago os dados de todos os tenants, tá? E se ocorrer alguma falha no teu software no momento de inserir esse tenant ID, pseudo, vai acontecer de um dado ser acessado por outro, tá? Você vai ter suas garantias, seus testes, para garantir que isso não aconteça. Mas, o tenant ID tem que ser calculado no obrigatório, mas pode acontecer de você, por algum motivo, colocar um tenant ID errado, ok? Com certeza, o por algum motivo colocar um tenente de errado e com certeza o vizinho barulhento ele vai ser mais impactado porque você não vai estar mais só acessando a CPU memória IOPs do servidor do banco como também vai estar acessando a tabela não pode acontecer mais problemas como o lock e etc Ok então monitoramento aqui é crucial a complexidade de backup e restauração é terrível, porque você tem que por exemplo, eu quero o backup do cliente 1 normalmente, você não vai rodar um select para cada cliente, pode acontecer de empresas adotarem essa estratégia mas, normalmente você faz o backup geral de tudo e filtra ali só os dados e fornece o backup para aquele cliente a granularidade torna isso um pouco mais difícil.

**[04:48]** As restrições de customização, cara, menos flexibilidade. O schema está ali, você vai ter poucas opções de poder personalizar o sistema de acordo com o pedido do seu cliente. Então, uma feature nova provavelmente vai ser uma feature que vai ser entregue para todos os clientes, a não ser que você tenha um feature toggle ali que habilite ou não, desabilite aquela feature. E quando eu vou escolher o share database e share schema? Cara, grande volume de tenant, milhões. Enquanto o outro ficava ali entre centenas e milhares, milhões para cima, é esse cara que a galera usa. Essa é a queridinha, é o queridinho, o modo queridinho de quem trabalha com multitenância. O SaaS com baixa necessidade de customização por esquema, por tenant, ou seja, os meus clientes não pedem tanta customização no software. O que você forneceu é o que ele vai usar, e aí esse é o modelo ideal.

**[05:39]** Startups e produtos com rápida interação é o modelo mais fácil. Você vai ter uma migration de produtos, vai estar o tenant ID ali é muito mais fácil você é controlar isso ali nas consultas e interagir uma forma mais rápido do que você tá fazendo gerenciamento do eixo e etc por esquema por exemplo Ok empresas que priorizam muito custo-eficiência você já tô empresa ali ela conta os centavos ali porque a Cláudia é caro né somente um banco de dados 24 horas do app, então ela tem ali que controlar esse custo. Fazendo um resumo do que nós vimos, esse, como eu disse, é o modelo queridinho do que trabalha com o SAIS Multitenance. Ele é a máxima eficiência e escalarabilidade. O que exige é a disciplina de código, ou seja, você não pode esquecer de colocar o tenant ID lá, o error, sua condição.

**[06:27]** E o monitoramento, você tem que ter um parque de monitoramento, um apetexo de monitoramento muito robusto para que não ocorra falhas. Ok? Na próxima aula, vamos continuar falando sobre esse mesmo assunto e ver um exemplo prático do dia a dia. Ok? Obrigado, gente. E até a próxima aula.

---

← [Isolated Schema - Prático](../m03-modelos-de-arquitetura-multitenant/f416-m03-a05-isolated-schema-pratico.md) · [Shared Schema - Prática](../m03-modelos-de-arquitetura-multitenant/f416-m03-a07-shared-schema-pratica.md) →
