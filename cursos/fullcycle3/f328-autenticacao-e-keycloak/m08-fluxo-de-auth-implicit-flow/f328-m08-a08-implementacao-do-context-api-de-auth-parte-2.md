---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Fluxo de auth - Implicit Flow"
aula: 8
titulo: "Implementação do Context API de Auth - parte 2"
duracao: "09:55"
status: transcrita
conteudo_id: 11015
video_id: "c8dd364c-ae5c-40f6-9e39-ad3a1e900790"
temas: []
---

# Implementação do Context API de Auth - parte 2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Fluxo de auth - Implicit Flow](f328-m08-fluxo-de-auth-implicit-flow.md)

← [Implementação do Context API de Auth - parte 1](../m08-fluxo-de-auth-implicit-flow/f328-m08-a07-implementacao-do-context-api-de-auth-parte-1.md) · [Protegendo rotas do React](../m08-fluxo-de-auth-implicit-flow/f328-m08-a09-protegendo-rotas-do-react.md) →

## Transcrição

**[00:00]** Salve, Deus. Beleza? Continuando a nossa saga aqui no QCloak, nosso curso de QCloak, vamos pegar agora o nosso contexto, que eu expliquei aqui na última aula como que é a lógica dele, e implementar, fazer a integração com a nossa aplicação, porque a única integração, na verdade, que é a primeira que deve ser feita, é colocar ele na árvore de componentes para que esse contexto fique acessível entre os componentes. Como eu expliquei na última aula, nós estamos colocando, além da informação da autenticação no contexto, também todos os métodos de autenticação, que é criar o endereço do login, fazer o login e o logout, que ainda não está implementado. Então, não preciso chegar nos componentes e importar nada de útil mais, porque está centralizado no próprio contexto.

**[00:46]** Lembrando que a nossa função de fazer o login, ela é criada dentro do nosso componente aqui do contexto, para poder envolver a do login propriamente dito, porque toda vez que fizer um login, eu tenho que atualizar as informações do contexto, que é esse estado que está sendo controlado por esse componente do contexto. Então, vamos começar aqui pelo próprio login. A gente fez na última aula como que seria para poder acessar o nosso login, acessar o contexto, eu uso o useContext, passando a referência do contexto. Então, aqui o if não tem que mudar nada, se eu não tiver autenticado, ele vai fazer o redirecionamento.

**[01:33]** Inclusive, aqui, muitas vezes não é bom a gente passar um componente inteiro para ele ser verificado, porque o useEffect vai ver quando esse componente, quando esse dado se modificar para poder executar aqui. Então, eu poderia quebrar, se eu estou querendo usar o alphi. Beleza, só uso aqui o alphi, fica até mais simples. É bom ser bem específico no useEffect, e colocar apenas o que a gente precisa. Então, aqui também é a mesma coisa. Se eu tiver autenticado, redireciona para o admin, caso contrário, fica ali fazendo o load enquanto o redirecionamento está sendo feito. Show de bola. Agora, no callback, nós temos aqui que pegar o contexto também.

**[02:27]** Então, vamos pegar somente o que a gente precisa, useContext, passando o contexto, alphiContext. Nós vamos precisar aqui do login e também se a gente está autenticado. Então, eu vou passar essas duas informações aqui também do login e se a gente está autenticado. Lembrando que o login... Olha que interessante fazer isso no useEffect, porque toda vez que essas informações aqui mudarem, ele vai propagar a execução dessa função aqui. O login é uma função criada com useCallback, que envolve o login do útils.

**[03:19]** E ela se modifica por algum motivo? Não, ela não se modifica, porque ela não tem nenhuma dependência. Então, passando dessa forma aqui, esse useEffect nunca seria re-executado se esse cara mudar, porque ele não vai mudar. Então, no React, sempre a gente tem que guardar as informações e impedir que elas mudem uma vez que elas mudem. O máximo possível. Quanto menos ela mudar, menos propagações de renderização vão ter. Mas o alpha se modifica e, obviamente, o hash também se modifica. Então, eles propagam uma atualização aqui no useEffect. Então, olha só, não preciso de um import mais, fica mais interessante.

**[04:04]** Então, aqui no login, o login fica o mesmo que a gente fez na desconstrução aqui do objeto. E, no caso, eu poderia verificar aqui em cima. Se eu tiver autenticado, se eu tiver autenticado, não tem por que eu continuar, então, eu vou retornar. Mas eu vou fazer o redirecionamento para a página de login, para o login decidir para onde que vai, que a gente vai colocar... Na verdade, vai colocar não. A gente já tem essa lógica aqui, que redireciona para o admin. Então, vamos pegar aqui o navigate do React Router, useNavigate. Então, passo o navigate direcionando para a barra login.

**[04:51]** É assim que a gente faz o redirecionamento para a outra rota da nossa aplicação. Show de bola. E aqui ele vai falar também que a gente precisa passar o navigate, que é uma função também que vai ser imutável, mas precisa ser passado aqui, porque senão ele fala que tem uma dependência dentro aqui que não foi passada. Show de bola. Maravilha. Agora, o que a gente poderia fazer também aqui no app que a gente tem aqui a parte do admin? Então, só que aqui não é um componente, né? Aí, para poder usar... Vamos criar aqui um admin. Admin.txt.

**[05:44]** Vamos ver se o Copilot brilha. É isso aí, ó. Isso aí. A gente pode pegar o alpha aqui e fazer um string. Alpha. Hi-fi aqui. Do nosso contexto. Ele vai mostrar os dados da nossa autenticação só para ser formalizado. A gente vai ter aqui o payload. Agora, aqui tem que ser o admin de lá. Pode fechar diretamente aqui o componente. Maravilha.

**[06:31]** Então, a princípio, fizemos tudo o que devia fazer. Não deu nenhum erro ali de compilação de TypeScript. Inclusive, ele já até mostrou aqui. Então, temos o resultado da nossa autenticação do user.user.com. Então, como ainda não tem um logout, vamos tirar tudo daqui. Por que ele não deixou fazer direto aqui um monte de exclusão? Então, eu vou acessar a barra login. E eu já estou autenticado. Eu estava esperando que ele abriria o formulário do Kikoku, mas eu estou autenticado. Então, ele já fez o redirect de volta com o endereço. Mas olha só, a gente tem aqui o access token e o id token.

**[07:21]** Ele já fez o redirect para o admin. Então, essa que é a questão. Agora, eu consigo chegar em qualquer componente que eu quiser e analisar se eu estou autenticado ou não, apenas utilizando o contexto. E o meu utils.ts é agnóstico. Ele está escondido, a gente nem tem ideia. É muito mais fácil você lembrar do contexto de autenticação do que ficar, não, pera aí, qual é a função que eu tenho que importar? Não, você importa ali o contexto. Vamos ver o que tem disponível aqui nesse cara. Então, eu tenho ali os três métodos. Um para poder fazer login, logout, email e login URL. Inclusive, eu acho que eu deixei um console.log aqui que eu não preciso desse cara mais. E aqui falta o navigate para login.

**[08:11]** Se eu não tiver as informações... Aconteceu alguma zica que está sendo passada aqui para o callback sem os tokens ou state, vai direcionar para o login. Agora, como eu estou autenticado, toda vez que eu quiser acessar o callback, ele não vai fazer o processo, vai redirecionar para o admin. Se eu acessar o login, ele vai redirecionar para o admin também, porque a gente colocou aquela operação ternária aqui no final. Show de bola. Então, agora, pessoal, para poder finalizar essa parte aqui do implicit flow, falta a gente fazer apenas uma proteção de rotas. Eu vou mostrar também como isso é feito.

**[08:58]** E também o logout. São essas duas coisas que faltam. Mas, olha só, a gente não está utilizando nenhuma lib. Não dá para falar, a gente está utilizando aqui um monte de coisas, mas a gente não está utilizando nenhuma lib específica para poder mastigar o nosso processo. Nós estamos vendo na prática como se dá esse processo de autenticação. O que eu não quero fazer aqui no curso é... Ah, você não tem que usar nenhuma lib, não é isso. Sempre lembrar que a gente está vendo aqui os fundamentos, que às vezes também você quer fazer a implementação da autenticação manualmente aqui com os conceitos do curso, você vai conseguir fazer. O ponto é justamente que o implicit flow tem mais a insegurança e aquele caso de você implementar em um ambiente que você confia.

**[09:46]** Normalmente é um ambiente interno dentro de uma empresa para aplicações front-end. Show de bola, pessoal. Então, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Implementação do Context API de Auth - parte 1](../m08-fluxo-de-auth-implicit-flow/f328-m08-a07-implementacao-do-context-api-de-auth-parte-1.md) · [Protegendo rotas do React](../m08-fluxo-de-auth-implicit-flow/f328-m08-a09-protegendo-rotas-do-react.md) →
