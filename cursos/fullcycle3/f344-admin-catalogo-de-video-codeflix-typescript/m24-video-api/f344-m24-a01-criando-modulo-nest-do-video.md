---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - API"
aula: 1
titulo: "Criando módulo Nest do Video"
duracao: "09:51"
status: transcrita
conteudo_id: 12159
video_id: "62e84f7b-ea28-40c8-8095-349228822094"
temas: []
---

# Criando módulo Nest do Video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - API](f344-m24-video-api.md)

← [Teste de unidade do serviço de aplicação](../m23-orquestracao-de-eventos-na-camada-de/f344-m23-a05-teste-de-unidade-do-servico-de-aplicacao.md) · [Registrando serviço do storage](../m24-video-api/f344-m24-a02-registrando-servico-do-storage.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Continue a nossa saga aqui no nosso codiceio, que você está assistindo do catálogo. Vamos criar agora a API do vídeo, né? A gente está chegando na reta final aqui do curso. Tem algumas coisas ainda para nós vermos ali como o Reptium Queue, o Queue Cloque, vai chegar nessa parte. Mas isso aí vai ser com toda a regra de negócio já construída. Então, nesse capítulo, nós vamos construir ali os endpoints que estão criados nos seus respectivos casos de uso. E nós vamos ter que fazer algumas integrações ali com o NET. Por exemplo, tem aquela questão lá do Domain Event Manager, tem o App Service.

**[00:45]** Então, tem algumas coisinhas novas, mas, de forma geral, criar os casos de uso, aquelas dependências todas ali, basicamente vai ser criar providers, criar o módulo do vídeo, colocando ali as questões do SQLite. Então, vamos começar a ver aqui o que precisa de básico ali para montar o módulo do vídeo. Eu já criei aqui algumas coisas, que são coisas repetidas que a gente já fez aqui no curso, e muitas a gente vai acabar criando juntas. Questão lá de configuração da variável de ambiente do Google Cloud, eu nem mexi. Então, o que eu já fiz aqui?

**[01:31]** Isso que eu quero mostrar para vocês nessa aula. Criei um vídeos módulo normal, como a gente já fez para os outros. São esses arquivos, na verdade, que eu modifiquei, que eu vou passando um a um, que eu também tenho aqui a histórico do commit. Então, vamos pegar aqui o módulo, que eu acho que vai ficar bem claro o que seria necessário. Em questão de banco de dados, o vídeo depende de todo mundo da nossa aplicação. Então, eu preciso colocar o for feature e chamar toda a galera. Chamar todo mundo aqui. Igual a gente fez, por exemplo, o genres módulo, que, inclusive, a gente pode até fazer uma coisa aqui que eu percebi.

**[02:26]** A gente não precisa da categoria, o category módulo que está sendo importado. Então, vamos tirar aqui. Eu não preciso dele, porque está sendo importado aqui nesse módulo. Do gênero, eu não preciso, porque está sendo importado o que eu nem importei. Então, para poder ficar menor, não ter esse código desnecessário aqui, eu tenho o vídeo módulo, relacionamento do vídeo com a categoria, relacionamento do vídeo com o gênero, relacionamento do vídeo com o castmember e as duas tabelas que são correspondentes aos nossos uploads, que vão acabar incidindo lá nos nossos objetos de valores. E aí, como nós vamos precisar de validar todo o caso de uso, na verdade, os dois casos de uso de criação de vídeos, de criação de vídeo e de update, que é necessário validar lá os IDs dos relacionados, a gente vai precisar acessar o serviço de validação.

**[03:26]** Então, a gente está importando aqui o módulo mais para isso e dentro de providers, nós posicionamos lá os validadores. Eu vou mostrar isso daqui a pouco. Então, tem o controlador de vídeo, a parte de repositório, os use cases. E está aqui, se eu quiser utilizar... Inclusive, isso aqui, na verdade, eu posso deixar comentado, eu não sei exatamente se a gente vai usar o repositório do vídeo em algum outro lugar, mas show de bola. Então, essa aqui é o nosso arquivo. Vamos direto para os provedores. Aquele é grande, mas é o mesmo sistema que a gente já fez. Então, tem a parte de repositório, a gente cria o repositório em memória, o repositório padrão, que vai ser o do SQLite, e recebe o vídeo módulo, ele recebe o vídeo módulo Unit of Work.

**[04:24]** Então, a gente está recebendo essas duas instâncias declaradas aqui no Injection. Aí tem o caso de uso de criação, ele tem várias dependências, tem o Unit of Work, repositório de vídeo, aqueles três serviços de validação. Então, a gente está declarando eles aqui. Então, a gente já tinha o de categoria, tem que criar o do gênero e o do Cast Member. Então, eu já quero ir lá para poder deixar isso transparente para vocês. Acabei criando a mesma coisa de categoria, criei um Validations, passei ele aqui para os provedores, tem o nome lá, ele vai depender do repositório do gênero e a dependência está declarada aqui.

**[05:12]** E, obviamente, nós temos que registrar isso no módulo. Então, ele está registrado aqui. Então, eu fiz essa mesma questão para o Cast Member, que ele tem a validação também. A gente está importando ele aqui, a mesma história. Aí tem o Update, que são as mesmas dependências, então, a mesma coisa aqui. Aí tem o caso de uso de Upload dos arquivos audiovisuais. A gente precisa do App Service, Video Repo e o Storage. O Storage, eu não tenho nada ainda. A gente vai fazer o registro juntos aqui.

**[06:00]** Deixa eu ver na hora que eu montei isso aqui, se de fato eu não copiei nada do Storage. Só está em Provided ali, a gente vai fazer juntos. O App Service também eu não registrei. Inclusive, rodando aqui o npx-tsc-noemit, ele vai dar um erro, porque ele vai falar que... Na verdade, o erro não é por isso. Até eu fiz alguma coisa errada em questão de inversão aqui. Ao contrário, eu estou utilizando o Unit of Work. Nesse caso, é que eu estou utilizando o Unit of Work, não o App Service, foi até bom que eu verifiquei. Achei que era porque eu não tinha registrado o serviço aqui.

**[06:46]** Ele não vai dar erro de tipagem por causa disso. Então, aqui eu passo o Unit of Work. Beleza. Porque é bom trabalhar sempre fortemente tipado aqui para evitar problemas. Então, estou passando ali certinho. Então, aqui dos áudios visuais. Estou passando o App Service, o vídeo rei para o Storage. E eu já estou colocando aqui que eu vou usar esse... A gente vai registrar esse iStorage em algum lugar. O App Service nós vamos registrar em algum lugar também. E como ele é com uma classe ali abstrata, não tem nenhuma interface associada, a gente vai usar o próprio nome da classe como registro do serviço.

**[07:32]** Aí tem o GetUseCase também que pega todos os repositórios, estão declarados aqui. E aquele caso de uso que vai ser usado ali pelo consumidor do Reptium, que é o que a gente vai criar depois. Pega ali o Unit of Work, repositório de vídeo e passa. Beleza. Então, criado aqui. Outra coisa que eu fiz também foi o Controller. O Controller eu não terminei, eu só posicionei as informações básicas. Então, nós vamos ter um barra vídeos. E ali o caso de uso de criação, o de update. Na verdade, o de criação eu até fiz, mas a gente vai ver isso aqui com calma. O de criação, o de update. Aí tem o payload do áudio, vídeo, mídia. E o GetUseCase.

**[08:21]** E eu tenho os métodos para poder criar o vídeo, pegar um, atualizar. E depois a gente vai discutir aqui sobre formato do REST, para poder satisfazer essa necessidade de enviar os arquivos. Mas isso é questão para outra aula. Então, já temos aqui coisas básicas, que é tudo que a gente já viu aqui no curso. E eu criei os dois DTOs. O DTO para quando a gente está criando o vídeo, estendendo lá do Create Video Input, e o Update, que faz aquele omit lá do ID, gera aqui o novo DTO e passa para cá. Então, até um caso curioso do Update, a gente está vendo aqui que ele tem um N.

**[09:09]** Depois a gente vai conversar sobre isso. Mas, então a gente tem aqui o módulo vídeo fragmentado, ele não vai funcionar, não posso nem rodar aqui. Inclusive, eu tenho até que fazer uma coisa. Eu tenho que colocar o Videos Module aqui, já não posso esquecer. Não posso nem rodar, porque tem coisas faltando. Então, nós vamos configurando pouco a pouco. E o objetivo nosso nesse capítulo é justamente rodar o NPM. A gente vai usar bastante ele para poder levantar toda a aplicação ali e ver se está tudo funcionando. Então, vamos seguir na nossa saga, pessoal. É isso aí e até a próxima.

---

← [Teste de unidade do serviço de aplicação](../m23-orquestracao-de-eventos-na-camada-de/f344-m23-a05-teste-de-unidade-do-servico-de-aplicacao.md) · [Registrando serviço do storage](../m24-video-api/f344-m24-a02-registrando-servico-do-storage.md) →
