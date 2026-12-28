---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway com Kong e Kubernetes"
modulo: "Kong & Kubernetes"
aula: 3
titulo: "Open id provider"
duracao: "10:21"
status: transcrita
conteudo_id: 8687
video_id: "36064a3b-23a9-410d-ba44-b6ae7bf2ccf1"
temas: []
---

# Open id provider

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway com Kong e Kubernetes](../f308-api-gateway-com-kong-e-kubernetes.md) › [Kong & Kubernetes](f308-m03-kong-kubernetes.md)

← [Kong ingress](../m03-kong-kubernetes/f308-m03-a02-kong-ingress.md) · [Kong openid plugin](../m03-kong-kubernetes/f308-m03-a04-kong-openid-plugin.md) →

## Transcrição

**[00:00]** Bom pessoal, a gente fez a configuração das rotas, as nossas rotas estão funcionando, a de API e Batch, porém a gente não colocou nenhuma configuração de plugin lá. Lembra que estava comentado a configuração do plugin, então está sem autenticação e autorização. A primeira coisa que a gente vai fazer nessa rota, a gente vai colocar o plugin de autenticação, usando o padrão OpenID Connect, mas o Kong não é uma implementação de OpenID Connect, o Kong é um API Gator, e dentro das responsabilidades de um API Gator, não está a gerenciar usuários, então essa não é a maior responsabilidade do Kong.

**[00:48]** Em geral você tem uma ferramenta de OpenID Connect para que você controle tokens, usuários, aplicações e tudo mais. Em algumas empresas você pode encontrar isso com o nome de Identity Provider. Legal, então a gente precisa de um OpenID Connect, e a gente já tem ele instalado. Se a gente for olhar lá no namespace IAM, a gente vai ver que tem um Quick Load, a gente subiu isso nas ferramentas adicionais, na aula de ferramentas adicionais, e ele está funcionando. Beleza, o external API está pending, porque na verdade a gente não tem nenhuma implementação de Load Balance instalada local, tudo bem, a gente pode fazer via kubectl port forward, e é o que a gente vai fazer.

**[01:35]** A gente vai fazer aqui um kubectl port forward svc quick load, então o nome do serviço, eu estou falando que é o serviço, o serviço se chama quick load, eu quero que ele fique na porta 8080 minha, mas a do serviço está na 80, no namespace IAM. Vamos lá, aparentemente funcionou, está tudo ok aqui, ele subiu aqui na porta 8080, vamos lá só certificar que está tudo certo, então se eu vir aqui, 8080, legal, quick load, aparentemente está ok, senha quick load, usuário quick load, senha quick load, eu coloquei a mesma senha, lembrando que esse vídeo é para fins de treinamento, não faça isso em produção, não use a mesma senha, não use essa política de senha, tem que ser mais forte.

**[02:37]** Beleza, aqui a gente está na página inicial, quando a gente subiu o quick load agora é a página inicial. A ideia do quick load é você ter vários realms, o que são realms? É uma divisão lógica de algum contexto de autenticação. Aqui no full cycle a gente tem vídeo aula sobre o quick load, explicando mais profundamente sobre a ferramenta, nesse caso a gente vai só fazer a configuração dela simplificada, mas para isso eu vou ter que adicionar um realm, então o meu realm vai se chamar Beth, porque é do contexto de apostas da nossa aplicação, então eu criei um contexto de autenticação aqui que vai se chamar Beth.

**[03:29]** Está lá o meu realm bonito, configurado aqui. Então vamos lá, a primeira coisa que eu vou fazer é criar os usuários, tipo agora eu quero criar um usuário, vamos lá, vou criar a Maria, tab listada, save, beleza, vou criar a credencial da Maria, fui aqui no usuário Maria, fui em credentials e vou criar a credencial da Maria aqui, Maria, Maria, vai ser o mesmo, o password não é temporada, então o usuário Maria vai ter o password Maria. E também vou criar o João aqui, João, beleza, vou criar o João e vou colocar a credential João, daqui a pouco a gente vai ver porque que isso é importante para a gente ter o nosso contexto de autenticação certinho.

**[04:27]** Criei os dois usuários aqui, está ok. Agora eu preciso, lembra que o Kong vai perguntar para o Keycloak se aquele token que está vindo, usando a especificação apnlconnect, aquele token JWT, se aquele token é um token válido em algumas situações. Então eu preciso de um cliente para o Kong, porque o meu Kong pode querer fazer uma introspecção, por exemplo, do token. Então ele vai precisar se autenticar com o meu apnlconnect provider, não faz sentido isso estar aberto. Então a gente vai criar uma app para o Kong para que ele possa validar o token.

**[05:19]** Então eu vou criar aqui um cliente Kong, eu vou falar que ele usa o apnlconnect, confidential aqui, então aqui tem os flows, se a gente quiser aqui depois a gente pode colocar qual flow que você acha necessário. Lembrando que o apnlconnect é feito em cima do OAuth, é uma especificação que usa o OAuth como base. Então você pode lá ter os Grand Types, os tipos de token, usando por exemplo o OAuth Code, você pode ter o Grand Type Password, você pode ter N configurações relacionadas ao fluxo de OAuth. Aqui a gente vai usar o Password por simplicidade, para a gente não precisar ficar fazendo muitos redirects na requisição. Então está aqui, beleza, coloquei qual que eu vou ler aqui, coloquei qual que é o valor de redirect, eu vou salvar e eu criei o meu cliente Kong aqui.

**[06:14]** A parte importante é que se a gente olhar aqui no Kong que eu acabei de criar, ele vai ter uma credencial. Essa credencial é muito importante porque lembra, quando vai precisar perguntar, precisar fazer algumas ações, chamando a API do apnlconnect provider, então ele precisa ser autenticado. Beleza, então a gente tem aqui, o que a gente fez? A gente configurou o Helm Path, que é o nosso contexto de autenticação, a gente criou o João e a gente criou a Maria como usuários, e a gente criou o Kong. Então vamos lá, vamos começar aqui pegando o secret do usuário Kong, isso é importante. Então agora eu estou aqui em Kong, eu vou aqui no MISC e eu vou aqui em APIs, vocês vão encontrar um arquivo chamado kopenid, então é esse arquivo que a gente vai configurar.

**[07:22]** Então lembra que eu falei sobre como buscar, como fazer a configuração do Helm, como pegar o client secret do Kong, porque a gente vai precisar. Então nessa videoaula a gente fez a configuração básica do Kikloke, a gente subiu os dois usuários, a gente subiu o nosso Helm e a gente criou o client Kong. É importante lembrar que o Kong, ele precisa estar configurado como um client dentro da sua implementação apnlconnect. Por que? Porque como a gente falou, ele vai perguntar para o Kikloke algumas coisas relacionadas ao token.

**[08:09]** O que significa isso? Significa que o Kong vai ser um client listado aqui. Na prática você vai poder ter N outros clients, por exemplo a sua aplicação, uma aplicação que quer fazer, que tem o seguinte contexto, a sua aplicação, a gente fez a API de bets e agora quer fazer um app. Sem problema, a gente pode criar aqui um novo cliente, chamando, sei lá, betsmobileapp. E está ok. A gente tem lá o Kong como cliente e a gente tem o betsmobileapp como cliente também.

**[08:55]** Você pode ter N clientes, seguindo a especificação OpenID, você pode ter N clientes para N contextos de autenticação. Isso é importante e o Kong é mais um dele. Lembrando que essa configuração que a gente vai fazer, o plugin de OpenID do Kong vai perguntar para o Kikloke sobre token. O client Kong vai passar por um client normal no FluxoALP. Então ele pode perguntar sobre tokens da app bets, ele poderia perguntar sobre tokens da app players, da app users, da app matches.

**[09:47]** Isso não é uma restrição. Lembra que o Kong é simplesmente um client application no ContextoALP. Na próxima aula a gente vai fazer a configuração desse mecanismo de autenticação usando o plugin e vamos colocar isso em prática e vamos buscar alguns tokens e vamos interagir com essa autenticação. Então por essa aula é isso pessoal, até a próxima onde a gente vai fazer a configuração do Kong mais o OpenID Connect plugin. Até lá pessoal.

---

← [Kong ingress](../m03-kong-kubernetes/f308-m03-a02-kong-ingress.md) · [Kong openid plugin](../m03-kong-kubernetes/f308-m03-a04-kong-openid-plugin.md) →
