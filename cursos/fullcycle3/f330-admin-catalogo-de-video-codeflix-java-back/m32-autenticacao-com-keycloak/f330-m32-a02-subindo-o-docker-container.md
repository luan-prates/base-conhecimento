---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Autenticação com KeyCloak"
aula: 2
titulo: "Subindo o docker container"
duracao: "11:36"
status: transcrita
conteudo_id: 10405
video_id: "4e1d5498-ca54-441b-a276-ca46a13b873a"
temas: []
---

# Subindo o docker container

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Autenticação com KeyCloak](f330-m32-autenticacao-com-keycloak.md)

← [Introdução ao keycloak](../m32-autenticacao-com-keycloak/f330-m32-a01-introducao-ao-keycloak.md) · [Configurando os recursos do keycloak](../m32-autenticacao-com-keycloak/f330-m32-a03-configurando-os-recursos-do-keycloak.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai configurar o container do nosso KeyCloak. É um container, claro, com configurações para ambiente de desenvolvimento, não é uma recomendação produtiva. Se for para a produção, eu recomendo que dê uma lida na documentação do KeyCloak, como executar com o Docker ou Vanilla, mas para o ambiente desenvolvimento ele vai funcionar muito bem. Então vamos abrir aqui o Docker Compose, a gente vai colocar aqui no nosso Docker Compose, aqui embaixo, o nosso novo container. Então vamos colocar aqui KeyCloak. Ele vai levar container name, ADM, vídeos, KeyCloak. Seguir o mesmo padrão dos demais. Image, vamos colocar aqui, vamos procurar aqui, na verdade, deixa eu trazer uma telinha aqui pra gente, pra evitarmos typos. Então eu vou ensinar pra vocês, mostrar como pegar direto da fonte pra não ter problemas. Vamos lá, KeyCloak Docker. Vamos entrar aqui no primeiro, ele vai falar aqui, KeyCloak, vamos copiar isso aqui e vamos lá pra parte da imagem. Então, QAIO, KeyCloak, KeyCloak 20.0.3. Environment, a gente vai configurar aqui, KeyCloak

**[01:47]** admin, igual a admin, KeyCloak admin password, que eu vou deixar admin também, não vai fazer muita diferença aqui. A gente vai fazer o bind das portas, então ports. Como normalmente a nossa aplicação já sobe na 8080, eu vou subir na 8443, fazendo o bind pra 8080, que é a porta interna do container, onde o KeyCloak, de fato, vai escutar. E aí a gente precisa do command aqui, pra gente executar um comando, que é o startdev. Beleza? Então aqui vai destacar que eu não estou fazendo volume algum, então se você resetar o container, ele vai estar resetado, ele vai resetar, então tem que tomar cuidado. E a gente vai colocar aqui, o network, vai colocar que ele está dentro aí da network do ADM Videos. Beleza, agora vamos abrir aqui o nosso terminal. Deixa eu dar um zoom, deixa eu ver como é que dá um zoom aqui.

**[03:03]** Acho que tá bom, né? Aliás, vamos aqui, cd workspace github dev fullcycle fc3, git status docker compose up-d. Deixa eu só abrir aqui primeiro, se o meu docker tá de pé bonitão. Deixa eu fazer a configuraçãozinha aqui, resources, wsl, habilitar aqui, que às vezes ele não pega. Vamos ver se o docker tá de pé aqui. Beleza, tá de pé. Agora ele tá reclamando só do env, que eu excluí.

**[03:52]** env.local, docker compose up-d, ele também não encontrou o env.local, vou copiar esse cara aqui, beleza, .local, deixa eu aproveitar e colocar aqui .local também. Eu não esqueci de comitar esse cara, né? Então, docker compose up-d, beleza, tá insertando aqui os nossos containers, docker ps, ele tá subindo, né? Created a 10 segundos atrás, status up 7 segundos, 11 segundos, 12, então tá subindo bonitinho.

**[04:38]** Às vezes ele demora um pouco pra subir, um papo de um minuto, assim, não passa mais que isso. Mas já vamos testar, acessar ele, 8443. Olha, já tá de pé. Então, nosso containerzinho já está de pé, estamos com o QCloak aqui funcionando, vamos entrar aqui na parte de administração, console administration, admin, admin, que foi o que a gente colocou lá no docker, compose, deixa eu dar mais zoom aqui, né? Porque eu sempre esqueço de dar zoom. Então, tô com um zoomzinho bem bacana aqui pra vocês, e a gente vai dar uma explorada aqui na tela só, e aí na próxima aula a gente vem configurando tudo que a gente precisa, ok? Então, aqui o QCloak trabalha com o conceito de realms, né? Cada realm é como se fosse um tenant, né? Então, cada realm é uma configuração autocontida, né?

**[05:36]** Onde a ideia é ser pra uma empresa específica. Então, por exemplo, esse é o realm master, onde ele configura outros realms, mas eu posso criar aqui um realm full cycle, um realm deploy de sexta, um realm, sei lá, google, qualquer outra, cada empresa que for distinta, ter o seu próprio mundo é um realm diferente. Vamos falar que a gente vai configurar nas próximas aulas, né? Então, na próxima aula. Então, vamos só explorar aqui, ó. Aqui o menu é dividido em duas abas, a parte de manage, que é a parte de gestão do realm, e configure, que normalmente é a parte do realm global aqui, tá? Aqui é a gestão de cada realm. Então, vamos lá. Clientes, o que tem aqui é tudo valor padrão, a gente não mexeu, mas a gente vai criar.

**[06:26]** Um cliente é basicamente uma aplicação que vai se conectar aqui no nosso realm, no nosso keycloak. Então, aqui tem uns por padrão já. Client scopes, né? O client scopes é basicamente o que vai no JWT e quais os scopes que esse cliente de fato tem. Então, ó, scope leitura, scope escritura, scope para ver tais campos, scope OpenID, por exemplo, né? Então, são algumas configurações aqui de mapeamento de protocolo para ser incluído no nosso JWT. Então, por exemplo, a gente pode criar um scope à parte, dentro do nosso cliente, inclusive, para mapear um atributo customizado para que apareça no JWT.

**[07:18]** Então, esses são tipos que a gente pode fazer com scopes. Realm roles, né? Então, aqui a gente trabalha com o conceito de roles, né? Quer dizer, o keycloak tem vários conceitos, mas aqui, nesse menu específico, o conceito é de roles. Então, role, por exemplo, de admin, né? Então, role administrativa, role para criar um realm, role para acesso offline. Então, esse realm role é uma role mais global, tá? Por que eu digo isso? Porque dentro de cada cliente a gente também consegue criar roles específicos. Então, a gente pode ter role só de uma aplicação específica, que ela não se aplica no âmbito global. Então, isso é muito interessante.

**[08:04]** Aqui embaixo a gente tem a parte de usuários, né? Usuários que pertencem a esse realm. Então, aqui, por exemplo, vai ter o usuário Gabriel. O seu usuário, né? Que é o usuário do final mesmo, né? E também vai ter um usuário do tipo service account, que é o usuário que representa o nosso cliente. Então, bem bacana. Groups, aqui, é basicamente para agrupar roles, né? Então, a role é uma permissão que a boa prática é que a gente não dê a permissão, não atribua ela direto ao usuário. E sim, atribuir permissões a grupos e atribuir os grupos aos usuários. Assim fica mais fácil de você fazer a gestão disso.

**[08:49]** Aqui as sessions é basicamente quem tá online, né? Quando foi o último acesso, IP, etc. E eventos são partes de logs e eventos administrativos, mesmo que o próprio Kiklok tem suporte. Descendo um pouquinho aqui na parte de configuração, a gente tem aqui, por exemplo, a parte de realm settings, né? Que aqui é importante, porque aqui a gente tem basicamente o nome do realm, como ele vai ser exibido, né? O nome de exibição. Aqui, ó, a gente tem os endpoints. Então, aqui é super importante porque são todos os endpoints de comunicação com o seu realm. Então, aqui a gente vai ver quando for pro postman. Eu vou mostrar isso com mais clarinho. Aqui a gente tem a parte de configuração de login, a parte de configuração de e-mail, formulário, temas, keys.

**[09:40]** Essa parte aqui é a mais importante de todas, né? A gente vai acabar não trabalhando manualmente com a chave, porque o próprio Spring faz isso pra gente. Mas se fôssemos trabalhar com a chave, a gente ia trabalhar com essa aqui, ó. RS256, né? Que é o algoritmo. E aqui a gente tem a public key e temos também o acesso ao certificado. Então, normalmente, tirando aqui, não trabalhando com o Spring, né? Você vê, é comum o cara trabalhar direto com a chave pública para poder verificar o JWT. Aqui temos eventos, localização e algumas outras coisas. A parte da autenticação, né? Então, pô, o que eu quero habilitar de autenticação e quais são os steps de cada autenticação.

**[10:26]** A gente vai usar bastante, por exemplo, a do credentials. Aqui também tem outras coisinhas a mais, né? Então, pô, configurar o OTP, atualiza password, várias coisinhas. Identity providers. Então, aqui tem uma outra parte da especificação OAuth e user federation, né? Então, como você pode ver, o KeyCloak é uma ferramenta muito completa, né? Tem muita coisa para explorar aqui. Na próxima aula a gente vai vir configurando todos os resources que a gente vai precisar para o nosso microserviço. E já vou aproveitar para dar um pouquinho de dica para vocês, né? É só fazer um disclaimer, né? Eu não sou nenhum especialista em KeyCloak, tá?

**[11:12]** Eu nunca usei o KeyCloak produtivamente, mas eu já estudei, já li, né? Justamente para poder ensinar para vocês também. Peguei umas dicas aí com o pessoal da FullCycle e fiquei fascinado, né? Na verdade é que eu vou começar a usar KeyCloak produtivamente na minha startup e onde eu puder, porque é realmente uma ferramenta muito, muito top. Então é isso, espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Introdução ao keycloak](../m32-autenticacao-com-keycloak/f330-m32-a01-introducao-ao-keycloak.md) · [Configurando os recursos do keycloak](../m32-autenticacao-com-keycloak/f330-m32-a03-configurando-os-recursos-do-keycloak.md) →
