---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Ataques no authorization code"
aula: 6
titulo: "Implementando protecao CSRF com state param"
duracao: "08:07"
status: transcrita
conteudo_id: 10980
video_id: "3d8d79fe-21e9-4f4f-afd3-ad0fbd684ddf"
temas: []
---

# Implementando protecao CSRF com state param

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Ataques no authorization code](f328-m07-ataques-no-authorization-code.md)

← [CSRF Attack](../m07-ataques-no-authorization-code/f328-m07-a05-csrf-attack.md) · [Teoria do Implicit Flow](../m08-fluxo-de-auth-implicit-flow/f328-m08-a01-teoria-do-implicit-flow.md) →

## Transcrição

**[00:00]** Salve, Devs. Beleza? Continuar essa saga aqui no Key Cloaking. Na última aula, nós vimos ali o tipo de ataque que pode ser feito também no nosso processo de autenticação, que é aquele velho CSRF. Então, agora a gente já vai implementar. E eu não vou nem explicar a teoria do state, param, porque a gente já tem ali o nonce, vai ser bem mais simples, inclusive, para poder realizar essa implementação. Inclusive, lembrando que está aqui a explicação que a gente está vendo nessas aulas, aqui o state, param. Inclusive, tanto nonce quanto state, param, estão lá na RFC do ALF. Vindo para cá, inclusive, deixa eu fazer aqui um commit, só para implementação do nonce.

**[00:58]** O que a gente vai fazer aqui, então, para realizar essa proteção? Nós vamos usar o mesmo código criptográfico para poder gerar o meu parâmetro state, e esse parâmetro também vai ser passado, o Key Cloaking vai entender esse parâmetro. Então, ele vem aqui na URL, e a gente vai colocar aqui o nome do parâmetro, então, ele vem aqui na URL, ele já vai ser acrescentado. Foi muito bom a gente ter usado a URL search params, porque eu não preciso ficar me preocupando com ficar interpolando aqui variável e nem nada disso. Agora, lá no nosso logout, o que a gente vai fazer aqui?

**[01:44]** Deixa eu pensar. Eu posso só pegar ali o if, e já, logo aqui de cara, inclusive. Na verdade, se eu já tiver alto indicado, eu só redireciono para o admin, então, essa verificação ficaria depois. Então, eu tenho o rec carry.state, se ele for diferente do session state que eu esqueci de armazenar aqui em cima, lembrei agora, eu vou utilizar aquele código aqui. Se ele for diferente, a gente lasca aqui o 1401 também.

**[02:38]** Só para colocar de praxe. Esse caso aqui poderia acontecer de boa fé, porque a sessão morreu, aí eu poderia pedir para a gente colocar de praxe, aí eu poderia pedir para o usuário reautenticar novamente, redireciona lá para o login, poderia ter uma situação nesse sentido também. Vou até colocar aqui. Poderia redirecionar para o login, em vez de mostrar o erro. Então, aqui, utilizo lá o meu expect erro, a gente já tem vários, lembrando que isso aqui não é uma recomendação, apenas a gente está vendo aqui a base, eu não quero aprofundar em questões de TypeScript nesse momento aqui agora.

**[03:32]** Então, é isso aqui, a proteção é bem simples, ela é verificada aqui antes. Então, vamos voltar para cá. Agora, indo para login, na verdade, eu fiz o commit anterior com teste, mas não tem problema, mudo aqui para callback e aqui para callback também. Então, vamos lá. Aqui a gente vai ver o state do ano passado. Então, vou colocar um barra login, já deu tudo certo ali. Na hora que ele foi fazer o redirecionamento, o state foi passado, foi o nosso hashzinho.

**[04:22]** Aí, no callback, ele retorna o state, o mesmo state. Então, como eu armazenei na sessão, eu consigo fazer a verificação. Então, lá no nosso site do atacante, por que ele não vai conseguir fazer esse ataque? É porque quando ele for tentar passar aqui a chamada, ele vai tentar fazer um callback, ele não tem acesso ao state. Ele não tem acesso ao hashzinho. Ele não sabe, porque esse state foi gerado no login.

**[05:13]** E mesmo que ele souber desse state, por isso que o nonce é complemento do state, um complemento ao outro. Se ele souber do state, é passado aqui o state, mas o nonce não vai bater. Então, de uma forma ou de outra, a gente consegue se proteger. Show de bola. Então, a gente já conseguiu fazer essa implementação aqui. Essa implementação, pessoal, ela é a implementação mais básica que a gente tem para o authorization code. Existe ainda um tipo de ataque que pode acontecer, e aí a gente vai ver como se proteger. Eu não quero mostrar ele no momento, a gente vai ver ele depois.

**[06:06]** Eu quero trabalhar agora com outros fluxos de autenticação, mas esse ataque, a gente vai trabalhar com uma prova de conceito, uma prova de chave para poder gerar um código criptográfico, e aí tanto a nossa aplicação quanto o KeyCloak vão analisar esse código, vão fazer um teste ali para ver se ele combina. Não é só gerar o hash aqui, vai ter uma lógica envolvida. Com isso, a gente consegue ter um nível bem mais elevado de proteção. Mas esse authorization code com a prova de conceito, ele vai servir muito bem para authorization code em ambientes que não têm back-end, ou seja, um HTML, um single-page application, ou alguma aplicação que a gente está exposto ali ao processo de autenticação.

**[07:03]** Nesse caso, da nossa aplicação back-end, o final desse processo não está exposto. Na verdade, o processo, de certa forma, usou a web, mas ele não está exposto porque ele é todo gerado no servidor. Então, esse processo que a gente viu aqui do nonce e do state, eles precisam estar dentro do seu projeto. É aquela história, se você está fazendo um projeto, às vezes, que não tem risco, ou que é muito interno ali da empresa, você está com esse risco aí, mas a chance de ter alguém fazendo isso é quase nula. Você não precisa implementar, mas não custa nada fazer a implementação dos dois casos. Maravilha, pessoal? Essa prova do conceito eu vou mostrar depois, justamente porque a gente vai ver outros fluxos de autenticação, inclusive, até virando a chave lá para o front-end.

**[07:55]** Vai ficar claro também o funcionamento dessas coisas e por que a gente precisa de ter essa prova de conceito. Então, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [CSRF Attack](../m07-ataques-no-authorization-code/f328-m07-a05-csrf-attack.md) · [Teoria do Implicit Flow](../m08-fluxo-de-auth-implicit-flow/f328-m08-a01-teoria-do-implicit-flow.md) →
