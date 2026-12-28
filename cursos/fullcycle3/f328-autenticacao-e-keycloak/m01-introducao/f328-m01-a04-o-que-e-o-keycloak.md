---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Introdução"
aula: 4
titulo: "O que é o Keycloak"
duracao: "09:56"
status: transcrita
conteudo_id: 10861
video_id: "7cd53843-b8a8-458c-bdb1-f290e0f90be6"
temas: []
---

# O que é o Keycloak

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Introdução](f328-m01-introducao.md)

← [O que é Open ID Connect](../m01-introducao/f328-m01-a03-o-que-e-open-id-connect.md) · [Principais características e funcionalidades](../m01-introducao/f328-m01-a05-principais-caracteristicas-e-funcionalidades.md) →

## Transcrição

**[00:00]** E talvez, beleza, continuar essa saga aqui no Key Cloaking. Agora, vamos estabelecer aqui o que é essa ferramenta. Nós vamos ver os principais pontos e conceitos dela. Claro que a gente vai mexer o tempo inteiro aqui na prática, mas a gente precisa conhecer um pouquinho da história. Como nós estávamos falando nas últimas duas aulas ali sobre o Route Show e Open End Connect, com a expansão do web, essa necessidade de aplicações se comunicarem, de a gente estabelecer um padrão, algo bem legal, bem útil e prático para poder realizar essa autenticação e autorização, foram surgindo várias ferramentas do mercado. Como eu já falei lá no início do curso, o Key Cloaking é apenas uma delas. A gente está puxando sardinha aqui para o Key Cloaking, justamente porque ele é usado por grandes empresas, uma baita de uma ferramenta, inclusive várias empresas aqui no Brasil utilizam, mas não é a única.

**[00:55]** Você tem outras ferramentas tão boas quanto o Key Cloaking. Mas faltam ainda ferramentas do mercado que trabalham com vários meios de comunicação para poder gerenciar essa autenticação, que têm os seus devidos painéis administrativos e que sejam open source. Ainda assim, em 2023, a gente tem essa necessidade de surgirem mais ferramentas, e quanto mais surgirem ferramentas, melhor, para a gente poder autenticar as nossas aplicações e micro-serviços. Mas o Key Cloaking foi criado pela JBoss. Não sei se vocês sabem, mas a JBoss é uma divisão da Red Hat. Ele foi criado lá em 2014.

**[01:42]** Inclusive, a JBoss que provê, dentre várias coisas, o próprio servidor web, que hoje foi dividido em JBoss Server e Webfly. Se eu não me engano, o JBoss Server, que é mais corporativo, e o Webfly é um servidor que você consegue usar gratuitamente, etc. Então, ele foi criado ali em 2014 pelo Bill Bourke, que tinha criado o REST Easy para o desenvolvimento de APIs RESTful com o Java, e viu a necessidade de criar uma ferramenta abrangente para poder fazer toda essa autenticação. Então, ele foi oficialmente lançado em 2015, e o projeto é de código aberto.

**[02:31]** A gente consegue entrar no GitHub. A gente já vai entrar aqui para ver. Vou digitar GitHub aqui, Key Cloaking. Tem vários pacotes, porque tem algumas bibliotecas e etc., mas a parte original, a ferramenta em si, é esse repositório aqui. Você pode baixar. É permitido que você, como ele é open source, pode fazer modificações nele, fazer a publicação aí no seu servidor, mas sempre de olho aqui com as questões de licença. Então, por ele ser essa solução open source, ser acessível e que foi escalando muito bem com a comunidade, ele se tornou essa ferramenta que é uma das principais utilizadas no mercado.

**[03:26]** E toda essa flexibilidade, essa popularidade dessa ferramenta fez com que ela fosse aplicada, sabe aonde? Na CNCF, na Cloud Native Computing Foundation, aquela fundação ali que abriga o Kubernetes, o Envoy e várias outras ferramentas. Mas o caso do Key Cloaking, como já é uma ferramenta muito mais que estabelecida no mercado, tem os estágios ali da CNCF, você poderia ser incubado como um projeto de teste, porque tem um risco, você não sabe se realmente esse negócio vai vingar, então não dá para investir nisso. O Key Cloaking já foi colocado ali na fase de ser maduro.

**[04:12]** Então, não é um projeto que eles vão testar, não. Ele já vai ali entrar para ser bombado. Então, o que tende a acontecer agora é que ele expanda muito mais, que tenha mais integrações com outras coisas, só tende a melhorar a ferramenta e contribui para que a gente escolha esse cara para poder ser o microserviço de identidade, que vai estabelecer a autenticação e autorização dentro das nossas empresas, pessoal. Então, isso aqui é um pouquinho da história do Key Cloaking. No final das contas, essa ferramenta vai prover toda a questão ali de autenticação e autorização, dando para a gente uma API e um painel administrativo bem fácil para poder mudar. Uma das ideias centrais do Key Cloaking é permitir que você altere o fluxo dele ali, até mesmo sem precisar fazer programação, que a gente pode gerar modificações nele de duas formas.

**[05:10]** Eu consigo pegar o código-fonte dele, entrar ali nas classes Java e etc. e fazer as mudanças que eu necessito, ou gerar plugins, colocar em uma pasta adequada para ele ler e aí você já incorporou. É como se você tivesse adicionado um recurso ali e apenas encaixando uma nova peça. É possível trabalhar dessa forma também, mas a ideia é que, do painel administrativo, você já consiga mudar a forma que ele trabalha com esse fluxo de autenticação e muitas coisas. Inclusive, essa parte de modificação é um pouco complexa. Você precisa brincar e entender como ela funciona ali, quais as consequências para o projeto como um todo. Mas quais tecnologias que o Key Cloaking é construído no final das contas?

**[05:59]** Não é apenas Java que a gente pode falar em torno desse cara. O Java, claro, que é a ferramenta, a linguagem de programação básica que todo projeto é construído, mas o Admin, que antes era feito em AngularJS, porque esse projeto era mais antigo, que nessa época que ele foi lançado, 2015, o React estava... E você já conseguiu usar o React aqui, mas o React não era uma realidade ainda para montar aplicações com componentes web. O AngularJS dominava aqui. Depois, inclusive, em 2016, que a Google começou a liderar a versão 2 do Angular.

**[06:46]** Então, o AngularJS... Não lembro exatamente a versão do Key Cloaking, a última versão que quebrou, mas desde a versão 11 do Key Cloaking, a gente já está na versão 21 no momento em que estou gravando o vídeo, desde a versão 11 já se tinha um projeto experimental para mudar todo o administrativo utilizando o React. E claro que isso não poderia ser mudado de uma hora para a outra, mas agora mudou para o React, foi tudo repaginado, a aplicação está bem melhor, inclusive, para poder rodar em modo responsivo. O servidor web que vai ser usado ali para poder servir a aplicação é o Webfly. Então, o que a gente tem aqui a princípio, em termos de tecnologias, é que o Key Cloaking é uma ferramenta muito confiável. Rápida e escalável. Essa aplicação aqui não é para você fazer a sua autenticação, não, é uma ferramenta robusta para poder trabalhar com milhares de microserviços.

**[07:42]** A ideia aqui foi pensada para isso, mas você pode usar para o seu escopo menor, enfim. Então, não precisa ficar com medo, esse projeto aqui pode ser usado em projeto grande, sim, ele é usado em projeto grande. Isso aí a gente não tem nenhuma dúvida. Em questão de banco de dados, ele utiliza os principais vendores do mercado. A gente tem o MySQL, o Postgres, a Oracle, o MySQL Server, MariaDB também é compatível. Tem até algumas outras, tem pessoas e empresas que utilizam com outros bancos, mas é por sua conta e risco, inclusive, isso fica lá na documentação do próprio Key Cloaking. Mas também, se você quiser usar o H2, que é tipo um SQLite construído em Java, ele é um banco de dados em um arquivo, você pode subir o Key Cloaking sem fazer configuração nenhuma com esses outros bancos aqui, isso torna bem fácil, porque você não tem que levantar um outro banco, criar nada do tipo, você já usa o próprio Key Cloaking e ele já usa esse banco aqui.

**[08:41]** Então, a princípio, esse cenário que a gente tem, essa ferramenta que trabalha com identidade, para poder ela ser o cara que vai autenticar todo mundo dentro da sua empresa e também permitir não só autenticar as aplicações dentro da sua empresa, organizar também aplicações externas que queiram consumir os recursos e APIs da sua empresa. Às vezes a gente pensa no Key Cloaking assim, vou autenticar aqui os meus usuários, para eles se autenticarem uma vez só e poder logar em todos os sistemas da minha empresa. Não, a sua empresa pode ter uma API pública e você está tendo vários problemas para poder gerenciar a autenticação e autorização e o Key Cloaking permite isso também. Por que ele permite isso? Porque ele trabalha com o quê? Ele é um auth server, no final das contas.

**[09:26]** A gente não falou lá atrás que esse padrão aqui cuida de autorização. Então, você consegue gerenciar permissões e tudo o que você precisa para que os terceiros consumam somente as informações autorizadas. Foi de bola, pessoal. Já vimos aqui o que é o Key Cloaking, um pouquinho da história dele e o que está por trás dele. Nas próximas aulas, a gente fala mais sobre os benefícios. Então, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [O que é Open ID Connect](../m01-introducao/f328-m01-a03-o-que-e-open-id-connect.md) · [Principais características e funcionalidades](../m01-introducao/f328-m01-a05-principais-caracteristicas-e-funcionalidades.md) →
