---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Keycloak"
aula: 2
titulo: "Principais recursos do keycloak"
duracao: "02:49"
status: transcrita
conteudo_id: 9581
video_id: "7587833f-f2c4-46f9-a625-2e2c431f3222"
temas: []
---

# Principais recursos do keycloak

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Keycloak](f338-m38-keycloak.md)

← [Subir containers do keycloak](../m38-keycloak/f338-m38-a01-subir-containers-do-keycloak.md) · [Usuários e chaves do keycloak](../m38-keycloak/f338-m38-a03-usuarios-e-chaves-do-keycloak.md) →

## Transcrição

**[00:00]** Então agora a gente entendeu um pouquinho mais sobre o painel do KeyCloak. Aqui basicamente a gente tem o nosso Helm. O que é esse cara aqui? Ele é basicamente porque o KeyCloak te permite trabalhar com multitenas. E esse Helm de Drive4DFocus Master, ele é utilizado normalmente para gerenciar o próprio KeyCloak. Então o que a gente vai fazer? Sempre é recomendado isso. A gente tem um novo projeto aqui agora. Então você vai vir aqui adicionar um novo Helm. Vou chamar esse Helm de FullCycle, por exemplo. Pode ser o nome que você quiser. Deixe ele como habilitado. Poderá importar essas configurações de algum outro usuário que já fez, de alguma outra máquina que já fez, enfim, de algum outro projeto. Simplesmente clica no nosso novo Helm. Helm criado. E veja que é a mesma tela. A diferença é que agora a gente está no outro Helm. Nós temos o Master e o FullCycle. E nós vamos ter tudo dentro desse FullCycle. Relacionado a esse projeto, dessa empresa que a gente está lidando.

**[00:47]** Então, é isso. A gente coloca aqui o Username. Aqui você pode colocar todas as informações, como por exemplo, o nome do display, ou seja, o nome que vai ser exibido. E tem várias configurações importantes. Só para dar uma resumida aqui nesse painel, o que nós temos? Aqui nós temos os Clients. Esse cara aqui vai ser bem importante. Por ora, não se preocupe. Não se preocupe, porque nós vamos explorar bastante as questões de Clients ainda. Vou mostrar o que a gente realmente vai precisar. Temos as questões de Roles. Que são as permissões. Não as permissões, mas os papéis. É justamente esse cara aqui que a gente vai utilizar para verificar se o usuário tem permissão ou não para acessar o nosso microserviço. O nosso catálogo de admin. Por quê? Porque um ponto importante aqui é que, uma vez que o usuário autenticou, vai funcionar exatamente como o serviço do Google funciona.

**[01:33]** Então, você autenticou no Gmail. Então, você tem acesso ao Gmail, ao Google Drive, e veja que você está acessando vários microserviços com a mesma autenticação. Você vai autenticar várias vezes. E aqui, então, o mesmo conceito. Então, a gente tem aqui a nossa chave privada, que vai ficar aqui no Key Cloaks, que é quem vai autenticar todos os microserviços. E para evitar até mesmo dupla latência, de ter cada microserviço batendo aqui no Key Cloaks e verificando se aquela chave que ele receber é válida, ele simplesmente vai fazer o seguinte. Ele vai dar a chave pública e com isso, então, ele recebeu o request do usuário e simplesmente valida essa chave. Então, acho que isso aqui vai ficar muito mais fácil conforme a gente for decorrendo aqui. Temos aqui questões de usuário, que são importantes também. Aí tem outras questões de grupos. Aqui é tudo bem fácil de entender. Você vai trabalhando, mexendo aqui, brincando, vai entendendo bem fácil mesmo.

**[02:20]** Quando a gente trabalhar com questões de clients, nós já temos aqui o nosso Helm, temos o User e Rows. Então, vamos criar nossas regras aqui também, isso que é bem importante. E, basicamente, o que você precisa entender são isso. Tem outras coisas aqui que eu sugiro que você olhe na operação, dá uma explorada aqui, brinca um pouquinho, que não faz mal também. De local você pode fazer o que quiser. Então, por hora é isso. Então, a gente gera aqui nossas primeiras configurações.

---

← [Subir containers do keycloak](../m38-keycloak/f338-m38-a01-subir-containers-do-keycloak.md) · [Usuários e chaves do keycloak](../m38-keycloak/f338-m38-a03-usuarios-e-chaves-do-keycloak.md) →
