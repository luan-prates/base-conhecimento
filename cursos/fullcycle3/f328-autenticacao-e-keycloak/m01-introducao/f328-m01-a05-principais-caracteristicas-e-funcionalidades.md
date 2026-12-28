---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Introdução"
aula: 5
titulo: "Principais características e funcionalidades"
duracao: "09:21"
status: transcrita
conteudo_id: 10862
video_id: "cee3d90f-e197-4083-8c3e-46f718ebb8a1"
temas: []
---

# Principais características e funcionalidades

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Introdução](f328-m01-introducao.md)

← [O que é o Keycloak](../m01-introducao/f328-m01-a04-o-que-e-o-keycloak.md) · [Principais caso de uso](../m01-introducao/f328-m01-a06-principais-caso-de-uso.md) →

## Transcrição

**[00:00]** Salve, nerds. Beleza? Continuando essa saga aqui no Code Free, gosto de vir no catálogo. Uma vez que a gente já conheceu ali sobre o Key Cloak, que ele é mantido aí pela Red Hat, que inclusive agora em abril de 2013 ele ganhou a inscrição, ele foi incubado na CNCF, esse servidor de identidade. Vamos ver agora com um pouco mais de detalhes sobre as características e as possibilidades que a gente tem com essa ferramenta. Lembrando, esse material vai ficar incluso aí para vocês junto com o código-fonte que a gente vai desenvolvendo. Como eu falei que a ideia do Key Cloak e também um pouco por causa do Open Edge Connect é ser flexível, então ele pode ser utilizado com qualquer linguagem de programação. Inclusive, com algumas linguagens, ele já tem até uma integração mais facilitada, como Java, como Node.js, mas você consegue integração com qualquer uma linguagem, principalmente se você já tem ali algum pacote que a comunidade usa para Open Edge Connect, porque Open Edge Connect é Open Edge Connect em qualquer lugar.

**[01:06]** Então, se você tiver um pacote para PHP ou para Python, então você consegue usar o Key Cloak tranquilamente. Ele também vai permitir a integração com vários tipos de provedores de identidade, porque veja só, o Key Cloak se comporta como um provedor de identidade, mas às vezes eu quero que os usuários consigam se autenticar no Key Cloak, mas utilizando também um outro provedor de identidade. Então, um provedor de identidade se conecta no outro. Ele pode se conectar em um Windows Server e utilizar o LDAP com o Microsoft Active Directory. Ele pode se conectar no Google, no Facebook, no Twitter, no GitHub e usar lá o AutoTool deles para que os usuários se autentiquem.

**[01:54]** Então, quando você abre ali a tela de login do Key Cloak, tem o usuário e senha, mas aí você pode listar todas as plataformas externas também que estão disponíveis para poder fazer a autenticação. Nós vamos trabalhar com o conceito de autenticação federada. Então, significa que o Key Cloak vai ser o centro das atenções em toda a questão de autenticação. Então, todo mundo que precisar se autenticar, você não vai em algum lugar, em outro lugar. Não, você vai no Key Cloak. Então, ele gerencia segurança, usuários e toda essa questão. Então, isso é interessante, porque já é uma solução que eu não preciso adquirir outras coisas para poder trabalhar com todo esse processo. Ele vai trabalhar ali com as proteções de tokens de acesso baseados no padrão AutoTool e Open End Connect.

**[02:46]** A gente falou disso nas aulas que foram definidas lá, o AutoTool e também o Open End Connect. Eu consigo também fazer personalização não só de temas, mas na página de login, tem a parte de recuperação de senha e outras partes também. Ele já te traz um tema padrão, mas você pode agregar os seus CSS, colocar suas imagens. Ele tem já uma parte, inclusive, que você não precisa nem ficar mexendo na infraestrutura dele. Você chega com o arquivo de CSS lá, muda algumas coisinhas, e aí ele interpola isso via um template engine. Que a gente vai ver depois aqui no curso. Tem um template engine da Apache, que eu não lembro o nome agora, mas é ele que vai permitir essas facilidades aí.

**[03:33]** Ele também suporta a arquitetura multitenas através do conceito de realms, que são os reinos. Inclusive, quando a gente iniciar o Qcloak, já vai ter um reino chamado de master, mas eu posso criar um reino para cada organização minha ou para cada empresa que também eu quero administrar o acesso dela às minhas APIs. Então, eu vou criando ali os reinos, fazendo a separação de usuários, tudo logicamente isolado. Essa ideia de realms foi criada justamente para isso, então já temos esse suporte também. Tem integração fácil com DevOps, você pode subir o Qcloak se você quiser no seu servidor, que tenha lá um Tomcat da vida. Você consegue subir.

**[04:19]** Mas ele já tem integrações ali com... Claro que você consegue subir também com o Wildfly, o JBoss, mas se você quiser subir com o Kubernetes, com o Docker, é bem legal porque vai facilitar demais o deploy. Você não precisa configurar nada, já tem a imagenzinha pronta. Você só vai se preocupar com configurar domínio e banco de dados. Inclusive, uma informação relevante a essa questão aqui de deploy é que ele já existe gerenciado também em algumas clouds. Inclusive, a própria Red Hat já te dá gerenciado. Então, você só compra o serviço para poder usar o Qcloak. Apesar de ser open source, você compraria para já tê-lo gerenciado. Para muitas empresas, vale a pena, em vez de você colocá-lo dentro da sua própria infraestrutura.

**[05:08]** Ele também já foi pensado para ser altamente escalável, para poder lidar com grandes volumes de dados. Então, a aplicação, como a gente falou na última aula várias vezes, que é usada por grandes empresas justamente por isso, porque senão essa ferramenta nem seria adotada pelo mercado. E ela é open source, porque ela tem um código aberto e você pode desenvolver e contribuir lá e fazer as modificações que você precisa. Sobre as principais funcionalidades. A gente consegue fazer autenticação de usuários. Então, independente se o usuário tem que se autenticar no Google ou alguma coisa nesse sentido, ele vai prover um meio para que, através de login e senha ou de alguma outra forma, os usuários estejam autenticados utilizando o conceito de single sign-on.

**[05:55]** Então, se o usuário se autenticou ali uma vez, para todas as outras aplicações que vão apontar para o Qcloak, não vai precisar digitar usuário e senha novamente. Ele também permite o gerenciamento desses usuários. Então, tem um painel administrativo que você consegue listar esses usuários, criar novos, mudar senha, administrar ali políticas de senha, adicionar atributos personalizados nesse cadastro de usuário. É possível também trabalhar com permissões de papéis, tem grupos, tem roles. Eu consigo associar com esses usuários. Consigo também visualizar os logs de tudo o que está acontecendo em termos de usuários. Eu tenho acessão... Vamos supor que ele logou lá em uma determinada aplicação de terceiro, eu tenho a sessão dele lá, eu posso até destruir a sessão e já desautentique o usuário, enfim.

**[06:45]** Então, ele faz toda essa gerência para a gente. Questão de autorização também, ele tem várias formas de trabalhar com essa autorização, desde uma autorização bem simples, através de papéis e permissões, mas a gente consegue trabalhar também com vários níveis e fazer reuso, tudo isso. Dentro do painel administrativo, não tem que programar uma linha de código em Java. Essas coisas que a gente já tem ali no Admin, você vai apenas salvando, clicando, criando. Java é se você quiser uma personalização de alguma coisa muito específica que o Kiklok não tem. Mas, além disso, ele suporta vários protocolos de autenticação. Então, o OpenEdge Connect é apenas um deles. Ele trabalha com o OutYouth, ele trabalha com o OpenEdge Connect, mas o SAM OutYouth também, que é muito utilizado no mercado, tem essa compatibilidade ali com ele, tem Kerberos, tem LDAP.

**[07:42]** Então, ele trabalha com vários tipos de protocolo, mas o que a gente vai focar aqui é o OutYouth e o OpenEdge Connect. Ele vai fornecer também uma variedade para você poder fazer essas personalizações, como a gente vem falando aqui. A ideia é que, tendo você não mexer com Java, porque você teria que conhecer a infraestrutura, inclusive é uma recomendação minha. Só vai mexer em alguma coisa ali internamente nele se você realmente sabe o que você está fazendo. Isso aí tem que ser a última da última alternativa. Normalmente, ele já é feito para atender a vários casos de uso das mais variadas empresas. Além disso, você consegue gerenciar a sessão que a gente já falou, controle de inspiração.

**[08:29]** Então, se o usuário vai se autenticar, quanto tempo que ele vai se autenticar, em quanto tempo que ele vai ter que renovar a senha e coisas do tipo também. E a parte aqui de autorização em níveis, que é essa que a gente vai ver mais para o final do curso. Ele tem lá policies, scopes, resources e etc. Então, vimos aqui um pouco das características e funcionalidades. Muita coisa que o Kikloke tem. A gente poderia fazer um curso, sei lá, de um ano com o Kikloke, e ainda assim a gente não iria cobrir tudo que esse cara tem. Mas a gente vai te dar aqui a base que você precisa para poder utilizar esse cara.

**[09:16]** Então, pessoal, vamos seguir a nossa saga. É isso aí e até a próxima.

---

← [O que é o Keycloak](../m01-introducao/f328-m01-a04-o-que-e-o-keycloak.md) · [Principais caso de uso](../m01-introducao/f328-m01-a06-principais-caso-de-uso.md) →
