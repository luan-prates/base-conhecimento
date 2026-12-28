---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - Casos de Uso"
aula: 7
titulo: "Criando conta de serviço no Google Cloud Storage"
duracao: "11:31"
status: transcrita
conteudo_id: 12146
video_id: "ff58fb94-d189-4183-9156-8bfe5bb40c49"
temas: []
---

# Criando conta de serviço no Google Cloud Storage

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - Casos de Uso](f344-m22-video-casos-de-uso.md)

← [Teste do caso de uso do upload das imagens](../m22-video-casos-de-uso/f344-m22-a06-teste-do-caso-de-uso-do-upload-das-imagens.md) · [Criando serviço para administrar upload no Google Cloud Storage](../m22-video-casos-de-uso/f344-m22-a08-criando-servico-para-administrar-upload-no-google.md) →

## Transcrição

**[00:00]** Salve, Deus. Beleza? Continuamos aqui no nosso CodeFlix, nosso segmento do catálogo. Chegou a hora de a gente trabalhar com o armazenamento dos arquivos. Nós já temos ali o caso de uso de upload das imagens. A gente já pode fazer a integração com o Google Cloud, fazer os testes ali, até brincar com aquele caso de uso lá e depois criar o caso de uso do upload dos vídeos. Então, nós vamos utilizar o Google Cloud Storage e é apenas uma opção das melhores que a gente tem no mercado. Poderia estar usando o Azure, a AWS, tem o AS3, tem Azure também, não lembro o nome exatamente, mas, enfim, é uma escolha de um storage muito utilizado. Não tem um quesito exatamente, a gente está escolhendo por causa disso ou daquilo.

**[00:51]** Então, vamos fazer aqui as configurações necessárias para que a gente possa permitir que a nossa aplicação converse aqui com o Google Cloud Storage. Aí você vai acessar o console.cloud.google.com para poder acessar a sua conta e ter acesso aos serviços do Google Cloud, dos principais clouds que a gente tem no mercado hoje. Eu acho que todo mundo que está vendo essa aula aqui, pelo menos, já deve ter ouvido falar de alguma maneira. Um detalhe que eu quero dizer antes de a gente continuar essa configuração é sobre o uso gratuito do Google Cloud, porque eu sei que você já está pensando aí, eu vou poder usar isso de forma gratuita? Vai.

**[01:38]** Primeira questão, quando você cria uma nova conta de Gmail ali, você pode usar essa conta de Gmail para poder conectar aqui no Google Cloud e essa conta vai ter US$300 de crédito, se eu não me engano, dá para usar por três meses ou se estende mais um pouquinho, mais ou menos esse período aí. E, provavelmente, a conta que você tem aí, se você nunca acessou, você não vai ter esses créditos. O que eu acabo fazendo? Eu tenho uma conta, vou criando aqui contas auxiliares, com o meu e-mail para poder lembrar, para poder fazer os meus testes. Então, essa conta minha eu tenho aqui, para dar mais um zoom, eu tenho ainda US$1.507 aqui, porque são os US$300 que ele fez a conversão.

**[02:30]** Então, é bastante grana para poder fazer o teste. Para que você ative esses US$300, você precisa colocar um cartão de crédito, por questão ali contratual da Google. O que eu recomendo, se você ficar com medo de colocar o seu cartão de crédito, eu sei que você pode ficar com receio depois de vir alguma cobrança, gera um cartão virtual, aqueles que dá para cancelar, que você passa... Ele dura, às vezes, sei lá, uma compra só, 48 horas, enfim, e aí você ativa e já pode usar. Mas tem que fazer isso, senão você não vai conseguir utilizar esses créditos, e ele vai te barrar para poder você usar o Google Cloud, beleza.

**[03:16]** Então, a primeira coisa que a gente tem que fazer, vamos fazer do zero aqui. Eu tenho que criar um projeto, a partir do projeto, eu tenho acesso a todos os serviços do Google. Então, aqui deve ter um link. Vamos colocar microadmin typescript. Depois eu lembro exatamente o propósito que eu criei. Então, eu vou criar isso aqui. Ele vai criar o projeto, e aí demora um tempo até ele habilitar todas as funções necessárias. Pronto, agora eu vou selecionar esse projeto que eu estava lá selecionado com o outro. Ótimo. Aí nós temos aqui no menu todos os serviços da Google. É questão de banco de dados, Cloud Run, para poder rodar as aplicações em containers, BigQuery, e está aqui o Google Cloud Storage.

**[04:07]** Então, nós conseguimos criar buckets, que vão ser como se fossem áreas que a gente armazena os nossos arquivos. Não quero aqui nenhum tutorial. Vamos criar aqui um novo bucket. E assim, a gente está com o propósito aqui de criar um bucket, não é um bucket para poder usar em produção, são para propósitos de teste. Bucket para produção, nós podemos fazer várias configurações aqui em como que ele vai ficar disponível. Ele pode ser multi-região, para que a gente tenha uma latência menor, enfim, tem várias configurações. Aqui a gente está preocupado em fazer uma configuração para que a nossa aplicação tenha acesso. Então, eu vou chamar esse bucket de... Aí que está, você tem que colocar aqui um nome único, admin, como é que eu coloquei o nome do projeto?

**[04:58]** admin-scriptfc. Tem que ser um nome único, porque o seu bucket vai ter o endereço público. Então, vou continuar. Eu não quero que ele seja multi-região. Então... Vou colocar aqui uma região só, pode ser a Carolina do Sul, como ele recomendou ali. Em questão de armazenamento de dados, nós temos vários tipos de armazenamento. Eu posso ter um armazenamento que a recuperação desses dados são mais rápidos, ou um armazenamento mais frio, isso tem que ser mais barato. Então, aqui, tanto faz. Para o nosso propósito.

**[05:47]** E aí, eu tenho aqui a forma como que eu vou controlar o acesso aos objetos. Os objetos são os arquivos que vão sendo armazenados. Nós temos hoje duas formas. O Google acrescentou agora essa forma detalhada aqui, que eu consigo trabalhar ali com ACLs e tudo mais. A forma, o uniforme aqui já está de bom tamanho. E eu quero proteger aqui os meus dados. Ferramentas de proteção. Não quero criar nenhuma ferramenta de proteção. O acesso público está bloqueado, que é o padrão dele. Então, vamos confirmar aqui o acesso. Ele criou o bucket e vai redirecionar aqui. Então, eu já tenho o acesso público bloqueado. Então, eu tenho o acesso público bloqueado.

**[06:34]** E vai redirecionar aqui. Então, eu já tenho o bucket com as suas várias configurações. Então, eu posso carregar uma pasta, fazer o upload de arquivos para cá. Vou vendo esses arquivos e vou acessando. Para que a nossa aplicação faça a integração com esse bucket, nós temos que criar uma conta de serviço. A gente está a conta de usuário, que eu estou acessando aqui a minha conta do Google Cloud, mas a aplicação não é um ser humano. Então, eu tenho que vir aqui na parte de gerenciamento de contas. Vamos aguardar aqui o resultado.

**[07:21]** Então, eu tenho aqui a conta proprietária que é a minha, mas a gente vai criar uma para a nossa aplicação que é mais necessária. Então, eu não vou ficar usando aqui a minha conta. Então, eu vou criar uma conta de serviço, selecionei ali do lado. Então, eu vou dar um nome aqui de Micro Admin TypeScript Account. Se eu quiser criar uma descrição ali, eu posso. Então, vamos criar aqui. Quais são as permissões que essa conta tem para poder acessar os serviços da Google Cloud? Pode acessar qualquer coisa.

**[08:08]** Se eu digitar aqui Storage, eu consigo ter várias permissões. Eu tenho permissão, por exemplo, somente para ler, mas eu quero fazer a administração do Storage como um todo, porque aí eu consigo brincar, a gente está com propósito de testes, mas em produção não precisaria ter necessariamente essa permissão aqui, mas eu posso adicionar várias. Essa aqui já vai ser suficiente, se caso não for, a gente faz alguma outra mudança. Então, eu vou concluir essa conta de serviço, beleza. Então, eu tenho aqui essa conta lá, ele vai colocar com um e-mail ali do gccount.com e a gente vai criar um JSON que nós vamos usar na nossa aplicação. Aqui ficou bem zoado, né? Deixa eu voltar para cá.

**[08:56]** Será que aqui agora ficou melhor? Não, ainda ficou quebrado aqui por conta do meu zoom. Agora está quebrado mesmo. A gente vai gerar aqui chaves, ó, gerar chaves. Nós podemos gerar uma chave P12 ou JSON, nós vamos gerar essa chave JSON. Eu já movi ela aqui para a minha aplicação. Como eu copiei aqui para o WCL, ele vai criar esse lixo aqui da cópia e está aqui o meu arquivo JSON. Então, ele vai ter as informações do meu projeto e também um certificado. Isso aqui me permite me autenticar lá, usar os serviços do Google Cloud.

**[09:46]** Isso aqui já é um aviso de como que a gente lida com esse service account JSON, essa chave aqui. Nós vamos utilizar uma lib Node JavaScript para poder fazer a comunicação com o Google Cloud Storage, fazer a integração. Eu tenho que passar esse JSON aqui. Existem duas formas de passar esse JSON. Nós podemos ler o arquivo e passar para o objeto que vai ser criado, que vai administrar a integração com o Storage ou eu posso trabalhar com variável de ambiente. Eu vou preferir trabalhar com variável de ambiente porque uma vez que ela está configurada certinha fica mais fácil para poder trabalhar.

**[10:34]** Mas isso aqui dá um pequeno trabalhinho. Eu posso até... Tem várias formas de a gente colocar isso online. A questão é que não vai funcionar se a gente tiver multilinha. Você vai ter que colocar isso aqui online. Mas, de certo modo, como ele não é muito grande, eu posso simplesmente ir fazendo isso aqui. Mas tem que ser online. Mas eu vou falar isso na aula seguinte. Eu só quero deixar aqui esses dois métodos claros. Eu prefiro variável de ambiente porque a gente pode fazer a nossa configuração local aqui, que não vai ser compartilhada, não vai ficar ali no Git. E eu não tenho que ficar ignorando arquivos JSON aqui no gitignore, mas também seria uma outra possibilidade. Não estaria nenhum pouco errado.

**[11:20]** Então, é isso, pessoal. Então, na próxima aula, a gente já vai brincar ali e testar a nossa integração com o Google Cloud. Vamos seguir na nossa saga. É isso aí. E até a próxima.

---

← [Teste do caso de uso do upload das imagens](../m22-video-casos-de-uso/f344-m22-a06-teste-do-caso-de-uso-do-upload-das-imagens.md) · [Criando serviço para administrar upload no Google Cloud Storage](../m22-video-casos-de-uso/f344-m22-a08-criando-servico-para-administrar-upload-no-google.md) →
