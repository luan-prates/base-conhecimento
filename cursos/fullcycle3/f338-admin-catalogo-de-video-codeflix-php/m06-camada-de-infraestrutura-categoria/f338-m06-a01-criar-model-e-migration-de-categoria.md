---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de infraestrutura categoria"
aula: 1
titulo: "Criar model e migration de categoria"
duracao: "08:06"
status: transcrita
conteudo_id: 7728
video_id: "f2ed5a41-f779-458a-8047-dc3146a729de"
temas: []
---

# Criar model e migration de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de infraestrutura categoria](f338-m06-camada-de-infraestrutura-categoria.md)

← [Corrigir erro mockery php intelephense](../m05-laravel-e-configuracoes/f338-m05-a07-corrigir-erro-mockery-php-intelephense.md) · [Criar teste de unidade model categoria](../m06-camada-de-infraestrutura-categoria/f338-m06-a02-criar-teste-de-unidade-model-categoria.md) →

## Transcrição

**[00:00]** Finalmente, agora depois que a gente fez todas aquelas configurações que a gente tinha que fazer, fez toda a configuração do VST Code, instalou todos os atalhos, fez tudo o que tinha que fazer, ou seja, todo aquele trabalho verboso, agora nós vamos efetivamente implementar a nossa camada de infra. Quero novamente ressaltar que a camada de infra é o próprio Largo, ou seja, o próprio esqueleto do Largo, ele é a camada de infra. É muito comum, por exemplo, você ter uma camada de infra quando você trabalha com o DDB. Então você tem ali o domínio, os IKs, que é o Application, e a infra. É muito comum ter essa subdivisão. No caso de um projeto robusto, como o Largo já traz uma arquitetura, ou seja, um esqueleto pronto, a nossa camada de infra, lógico, é o próprio Largo. Eu até posso trabalhar aqui dentro de source, criar um subdiretório infra, jogar as coisas pra lá, nossos repositores e tudo mais, mas o nosso trabalho vai ficar muito mais verboso, o que no final das contas não justifica, considerando que o próprio Largo, de certa forma, ele já é, sim, a nossa camada de infra.

**[00:58]** E a gente vai implementar isso a partir de agora. Então bora lá. A primeira coisa que a gente vai fazer é criar o nosso Model. Esse Model aqui, ele não é a entidade, é o Model. É muito conhecido também o Model como entidade, a gente trata muito isso. Mas, pensando aqui no DDB, nossa entidade, ela representa o coração da aplicação. E agora a gente tem um Model, uma classe, que está ligada diretamente com a tabela do banco. Agora sim, ela tem a parte de persistência. Então agora sim, a entidade, nesse caso aqui que é um Model, ele está ligado ao banco. É um requisito técnico do nosso projeto. Vamos abrir aqui o terminal, CTRL J. Vou lá dentro do meu container, certinho. Já trabalhei com o remote container.

**[01:43]** E agora o que a gente vai fazer? Vou então criar o nosso Model e criar também o nosso arquivo de Migration. A gente já sabe que a explicação está conectada ao banco, está tudo certinho. Vamos pegar o PHP. Model, vou criar aqui o Model de categoria. E passar o parâmetro "-m", para criar também um arquivo de Migration correspondente. Vamos aqui, criou dentro de Models, nosso Model de categoria. Perfeito. E dentro de Database, Migrations, nosso arquivo de Migration. Deixa eu dar um CTRL B, para prestar atenção. Depois eu vou prestar atenção no nosso terminal, CTRL J. E o que a gente vai ter aqui? Primeira coisa, eu não vou trabalhar com o ID, a gente vai trabalhar com o UID. Então esse cara aqui vai ser do tipo ID.

**[02:30]** Aí tem essas questões também, que a gente tem que fazer o caching depois. Ele vai ser do tipo Index, é importante isso. Na realidade nem é Index, eu tenho que falar que é Primary, ou seja, a chave primária. E o nome da coluna vai ser ID, só que ela é do tipo UID. Legal. Próxima coisa que a gente tem aqui também. O Name, vai ser um tipo String mesmo. O que mais? Teremos a nossa Description. Teremos também o nosso Executive. Esse aqui, lembrando que é Description, ele é enchimento opcional, no label. E o Executive é do tipo Boolean.

**[03:23]** Boolean, chamada Executive, não vai ser default NULL. E o valor default vai ser TRUE. Legal. O nome não precisa ser único, nem nada tipo. E aqui, opcionalmente, a gente vai trabalhar também com o Delete Cascade. Fica opcional. Delete Cascade não, desculpa. O nosso Soft Delete. Ou seja, a gente vai ter aquela coluna, chamada LeapTet, que ele vai simplesmente preencher o valor dela para indicar que esse valor foi deletado. E automaticamente, o Laravel já tem Middles globais, e já filtra as categorias, os registros, eliminando todos aqueles que não foram deletados. Ou seja, o valor dessa coluna é o valor default, que é NULL. Vamos trabalhar com o nosso Soft Delete.

**[04:16]** Apenas isso. Acredito que a estrutura aqui está certinha. Daqui a pouco a gente termina o trabalho do nosso módulo. E agora, o que a gente faz? Com o CTRL J, abre aqui o nosso terminal de novo. E vou criar essa tabela. Pegue a plate item, Migrate. Criou a tabela certinho. Vou abrir mais uma vez aquele arquivinho. Equalize aqui. Esse criou a tabela certinho. Só estou conferindo mesmo, para ter certeza. E está aqui.

**[05:02]** Nossa tabela vai se estruturar exatamente como a gente precisa. Inclusive o nosso deletado. Que é um opcional. Não entra aqui na regra do nosso projeto. E para finalizar, o que a gente tem que fazer? Eu posso declarar aqui o nome da coluna, ou seja, o nome da tabela que esse módulo aqui apresenta. Mas não precisa. Por default, nossa módulo categória vai dar ligado com a tabela categórias. Nem precisa. E o que a gente pode fazer aqui? Eu tenho que passar a nossa fila boa. Para indicar quais colunas podem ser preenchidas. Vamos lá, pode preencher a coluna ID. Isso que vai ser importante, porque se a ID já vem... Como ela é uma ID, não vai ter perigo de questões de segurança. Não tem problema. Mas porque se a ID já vai vindo da nossa entidade. Lá da nossa camada de domínio.

**[05:47]** Então ele já traz essa ID aqui para me inserir. Vai falar que pode inserir o name. A description. E o executive. Perfeito. A gente pode fazer o caching também, porque essa coluna aqui é do tipo string. Ou seja, o ID, no caso do PHP, não tem um tipo específico para trabalhar com o ID. Então, logo, ele lida com o ID com o tipo string. Então, vou fazer o caching deste velho aqui para indicar que é um tipo string. Então aqui eu faço um protect. E passo aqui o cache. Ou seja, eu fiz o cache de todos esses velhos aqui. Eu sei cache. Todas as colunas. Vamos falar que a coluna ID.

**[06:33]** Ela é do tipo string. E a coluna executive. Ela é do tipo boolean. Ele vai fazer esse caching para a gente automar. As outras eu podia fazer o cache de date. Mas, por default, a árvore vai dizer que não tem necessidade. Eu também vou declarar aqui para falar que esse ID não é auto-incremente. Porque depois ela vai tentar auto-incrementar. Ou seja, 0, 1, 2, 3, assim por diante. Como é o valor do ID, então não tem isso. Eu faço o replace da nossa propriedade. Do tributo. Chamado incrementing. Incrementing. E passo o valor. O branquinho desses velhos aqui está lá no nosso módulo.

**[07:22]** Legal? E isso está feito. O nosso módulo está pronto. Inicialmente é isso que eu preciso. E a partir disso a gente já consegue trabalhar. Vamos fazer um teste de unidade aqui para os nossos módulos. Para garantir que vai ter todos os atributos certinhos. Para garantir que vai ter essa propriedade. Vou mostrar depois nesse esquema bem interessante. Onde a gente consegue criar, por exemplo, uma classe por tipo abstrata. E eu garanto que todos os nossos módulos serão esses velhos. Ou seja, o nosso fillable, o incrementing, o caching, e assim por diante. E implementa também até as threads. Isso vai ser importante para a gente. Então, é isso aí. Bora!

---

← [Corrigir erro mockery php intelephense](../m05-laravel-e-configuracoes/f338-m05-a07-corrigir-erro-mockery-php-intelephense.md) · [Criar teste de unidade model categoria](../m06-camada-de-infraestrutura-categoria/f338-m06-a02-criar-teste-de-unidade-model-categoria.md) →
