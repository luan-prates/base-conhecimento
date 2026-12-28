---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Autenticação com KeyCloak"
aula: 3
titulo: "Configurando os recursos do keycloak"
duracao: "12:02"
status: parcial
conteudo_id: 10406
video_id: "d1d8e5ec-cbf3-4eec-9f90-5a15ff55f1df"
temas: []
---

# Configurando os recursos do keycloak

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Autenticação com KeyCloak](f330-m32-autenticacao-com-keycloak.md)

← [Subindo o docker container](../m32-autenticacao-com-keycloak/f330-m32-a02-subindo-o-docker-container.md) · [Adicionando as dependências do spring security](../m32-autenticacao-com-keycloak/f330-m32-a04-adicionando-as-dependencias-do-spring-security.md) →

## Transcrição

> A legenda da plataforma termina em 06:06 de 12:02. O restante está pendente.

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje, como eu falei, como eu comentei com vocês, a gente vai fazer a configuração do nosso Keycloak pra gente poder começar a utilizar, pra fazer a autorização e a autenticação do nosso microserviço. Então, bora lá. A gente aqui tá no Helm Master, tá? Vou fazer o passo a passo do zero de vocês, com vocês, ó. A gente vai entrar aqui no localhost 8443, que foi a porta que a gente configurou pra ser exposta no nosso container. A gente vai vir aqui no Administration Console e, no meu caso, eu já tô logado, né. Normalmente ele abriria a tela pra login e você vai digitar admin, admin, que foi o que a gente configurou aqui no nosso environment, mas como eu já tô logado, eu não preciso fazer isso. Então, o que a gente vai fazer? Primeira coisa, né, vamos lá, vou contando o passo a passo. Primeiro, então, o Create Realm. A gente vai criar um Realm novo pra ter os usuários do administrador do catálogo. Então, quer dizer, nem do administrador, né, a gente vai ter o conceito mais amplo. O Realm é o maior, né, o administrador do catálogo é o nosso client. Então, vamos pensar num nome um pouquinho mais amplo. FC3 CodeFlix. E Enable, né. Então, vamos criar aqui, ó. Beleza, Realm created successfully e ele já colocou aqui, Welcome FC3 CodeFlix. Então, esse aqui é o identificador do nosso Realm. Show de bola. Agora, o que a gente vai fazer? Vamos começar criando o nosso cliente, né. A gente vai criar o nosso cliente aqui. Então, vamos lá. Vim aqui em Clients, Create Client, Open ID Connect, o ID do nosso cliente. Então, vamos colocar

**[01:43]** aqui, ó. FC3 Admin do catálogo. E aí, poderia ter o de vídeo, né, mas vamos deixar só assim. Então, FC3 Admin do catálogo. Cliente do microserviço Admin do catálogo. Beleza, vamos dar um Next. Aqui é importante, tá, ó. A gente vai habilitar o client, a Authentication, a gente vai habilitar o Service Account Roles, tá, porque a gente vai atribuir Roles pra esse nosso Service Account. Quer dizer, no fim das contas a gente não vai acabar nem usando isso agora, mas isso aqui é interessante você já habilitar pra você poder configurar Roles desse Service Account. E esse aqui, como eu falei, esse Client Authentication também pra gente poder fazer a autenticação através da nossa aplicação. Beleza, então vamos aqui, dar um Save. E o nosso cliente já está criado, né, então aqui tem as informações básicas, Root URL, Home URL, né, a gente pode configurar aqui URLs, às vezes até, nessa versão acho que não é obrigatório mais, mas antes era. Chaves a gente não vai usar. Credentials a gente vai usar pra quando a gente for manipular, né, através do Postman. Roles a gente não vai mexer nisso agora. Client Scope também não vamos mexer nisso agora, mas a gente poderia, se a gente quisesse, por exemplo, adicionar um atributo customizado no JWT, né, eu posso até mostrar pra vocês como fazer isso. Service

**[03:30]** Account Roles, a gente vai mexer nisso, mas não agora. E é isso, o nosso cliente já está pronto, se você for ver aqui em Users, você vai ver que tem um novo usuário aqui, o nosso Service Account para o FC3 do Admin do Catálogo, como eu comentei pra vocês, né, quando a gente cria um cliente, ele habilita aqui o nosso, ele cria um usuário do tipo Service Account. Show de bola. O que a gente vai fazer agora? A gente vai criar um, a gente vai criar Roles, tá. As Roles, como eu comentei, a gente pode criar um conceito de role global, ou a gente pode criar um conceito de role específica para uma aplicação, né, então se a gente for criar específico para uma aplicação, a gente tem que vir aqui em Clientes, FC3, Roles, e criar aqui Roles específicas para esta nossa aplicação. Do contrário, a gente pode trabalhar aqui no conceito de Roles globais. O que que eu dou de dica pra vocês aqui, né? A role global é interessante quando você tem uma role que pode ser usada para mais uma aplicação, obviamente. Então, por exemplo, a gente pode criar aqui a role Catálogo Admin, e essa role, ela pode ser verificada tanto no nosso Back-end quanto de repente lá no Front-end, né, então a gente faz uma dupla verificação. Caso alguém use a nossa API, a gente tá verificando, no Front-end também, pra ir pra tela, a gente também passa a verificar. Então, como normalmente é isso que acontece, por isso que eu tô recomendando a gente usar aqui o conceito da Helm Roles Globais. Do contrário, você

**[05:11]** poderia ir aqui direto e cadastrar nele. Então, como eu expliquei, vamos para o global. Vamos criar aqui, ó, Catálogo, vamos deixar sempre o prefixo Catálogo, pra identificar que são roles do nosso catálogo. Inclusive, a gente até pode fazer diferente. O padrão é fazer assim. Como vocês podem ver, estão usando o underline. Então, a gente vai fazer desta maneira também. Catálogo, underline, admin. Na verdade, vamos até colocar uma descrição, catálogo, catálogo, catálogo, catálogo, catálogo, catálogo, catálogo, catálogo,

---

← [Subindo o docker container](../m32-autenticacao-com-keycloak/f330-m32-a02-subindo-o-docker-container.md) · [Adicionando as dependências do spring security](../m32-autenticacao-com-keycloak/f330-m32-a04-adicionando-as-dependencias-do-spring-security.md) →
