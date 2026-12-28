---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Fluxo de auth - Implicit Flow"
aula: 1
titulo: "Teoria do Implicit Flow"
duracao: "09:57"
status: transcrita
conteudo_id: 11008
video_id: "532273f3-0673-4363-8a09-b054ccb2281c"
temas: []
---

# Teoria do Implicit Flow

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Fluxo de auth - Implicit Flow](f328-m08-fluxo-de-auth-implicit-flow.md)

← [Implementando protecao CSRF com state param](../m07-ataques-no-authorization-code/f328-m07-a06-implementando-protecao-csrf-com-state-param.md) · [Criando projeto React SPA com Vite](../m08-fluxo-de-auth-implicit-flow/f328-m08-a02-criando-projeto-react-spa-com-vite.md) →

## Transcrição

**[00:00]** Salve, DAS, beleza? Continuar essa saga aqui no Kikloke. Nós vamos ver o próximo fluxo do Alt-Tool que nós podemos trabalhar com a autenticação no Kikloke, que é o Implicit Flow. Ele é muito parecido com o Authorization Code. Na verdade, ele vai simplificar o processo de obtenção dos tokens. Então, nessa aula, eu quero falar sobre a teoria desse método. Eu estou criando mais uma pastinha, tem a Authorization Code Flow e o Implicit Flow com a imagem. Se vocês quiserem brincar e fazer alguma coisa com a UML, aqui o diagrama de sequência. E o Readme falando sobre esse método.

**[00:47]** Vamos ver primeiro a imagem, para que a gente entenda como que é o fluxo dessa autenticação. Então, imagina que eu estou acessando uma página, eu como usuário tenho lá a minha aplicação-alvo. Isso aqui tem um ponto muito importante, que esse fluxo de autenticação vai funcionar para aplicações front-end. Então, a gente não implementa esse fluxo para a nossa aplicação express ser recomendado o Authorization Code. Então, imagina que eu estou acessando um React da vida. No caso, quando eu estou falando front-end, é a aplicação SPA mesmo, que vai rodar com toda a responsabilidade em cima do browser.

**[01:35]** Eu acessei essa aplicação, não estou autenticado, vai redirecionar para o Authorization Server. Então, obviamente, vai exibir a tela de login do Kikloke, insiro as minhas credenciais, envio esse formulário lá para o Kikloke, autentiquei. Então, o que vai acontecer aqui? No momento que ele autorizar o acesso e for redirecionar, enquanto no Authorization Code ele retorna com o código de autorização, que posteriormente vai ser trocado pelo access token e fresh token e edit token, aqui nós já recebemos os tokens direto na URL. Eu recebo todos eles.

**[02:23]** E aí, o meu client armazena eles da forma que ele quiser, mas é recomendado, obviamente, cookies diretamente no browser. Esse aqui é o processo, ele é simples assim. Então, essa etapa de eu pegar o código e trocar pelos tokens, eu teria que fazer uma nova requisição, ela foi abstraída. E aqui, precisa ficar muito clara as intenções desse fluxo, as vantagens e as desvantagens. Logo de cara, a gente vê que retornar esses tokens diretamente na URL representa um risco muito grande de segurança. E você pode estar se perguntando assim, mas por que eu faria a implementação desse fluxo já fazendo esse retorno direto?

**[03:09]** Porque você pode ter algum contexto em que ficar fazendo essas requisições HTTP, você está num ambiente mais limitado. Quanto mais requisições acontecerem é pior, porque vai ser lento, tem uma alta latência, tem problemas de rede. E se você ainda pensa que esse cenário não é possível, sim, ela é possível. Inclusive, a gente conversa até com alunos que têm ali problemas para poder realizar comunicação entre aplicações, é um monolito, enfim. Então, esse fluxo aqui, como ele tem esse risco de segurança, a gente não vai implementar, deixar que terceiros, que a gente crie um novo realme ali no Kikloke, faça a implementação dessa forma, não seria nada recomendado.

**[03:55]** Nem aplicações expostas na web que são coisas sensíveis, porque aqui, em qualquer momento que alguém conseguir capturar a URL ali, ela é acessível para qualquer um, consegue-se usar a autenticação que é feita. Então, normalmente, o Implicit Flow é usado para ambientes internos, ambientes que a gente tem mais confiança de executar todo esse projeto aqui. Apesar de ele não ser muito usual, ele pode ser útil. Então, é interessante que a gente conheça esse fluxo. Então, o detalhe de ele trabalhar apenas com o front-end vai ser exatamente porque a gente tem esse tipo de retorno aqui.

**[04:46]** Eu peguei uma URL do lado de redirecionamento do Kikloke para mostrar como exemplo. Então, imagina que eu estou rodando a minha aplicação na porta 3000, ele vai retornar um callback. Ao invés de passar a interrogação para se declarar, os query parameters, ele vai colocar a hashtag, que é a marcação. Eu estou ali em uma página HTML e aí eu quero clicar em um link e mover diretamente para um título na minha página, ali na própria página mesmo. Então, aqui seria o ID, a marcação do ID. Então, essa estratégia de endereçar utilizando hashtag faz com que esses parâmetros não vão para o servidor.

**[05:42]** Então, é por isso que a gente não consegue implementar ele em um back-end, porque mesmo que eu coloque um node aqui, quando o node receber, ele vai receber apenas um callback. Ele não vai ver esses outros parâmetros para cá. Então, é feito justamente para aplicações do HTML, essas React e Angular da vida. Lembrando que, quando eu estou falando, é a aplicação SPA mesmo, a aplicação que a responsabilidade toda é rodar ali no próprio browser. Então, a gente tem aqui o state param, que é para poder fazer aquela nossa proteção, depois a gente fala mais sobre isso também. O session state, que é relativo a qual é a sessão que foi criada lá no Kiklow, que é o access token. E poderia receber o ID token, mas nesse caso aqui eu não coloquei. Ah, não, eu coloquei aqui também.

**[06:29]** Se você não passar o escopo, não vem. Então, tem aqui o call type do token e a data de expiração. Sobre a questão do single sign-on, esse fluxo também suporta single sign-on, exatamente porque a gente está fazendo o processo ali, utilizando, redirecionando diretamente para o ambiente do Kiklow. Então, a gente não perde, mas justamente a questão é a segurança. E aqui é um ponto também que a gente pode não se tocar, que não é só o risco de você ter a URL sendo trafegada na rede e ser capturada. A gente, hoje em dia, tem vários sistemas de monitoramento que acabam armazenando as URLs que foram acessadas.

**[07:21]** Então, olha só, o risco de a gente ter uma URL que foi armazenada ali e de alguém capturar isso em um log, nem que não seja uma pessoa de fora, seja uma pessoa dentro do próprio ambiente empresarial, que não devia ter acesso ali e pode representar vários problemas. Então, isso aqui é recomendado para aplicações que não têm grande risco, ambientes internos, e é justamente a questão de performance, porque esse fluxo aqui é muito mais rápido que a authorization code, que a gente já tem os tokens sendo redirecionados no retorno. Então, aqueles ambientes limitados que você não consegue ficar fazendo muitas requisições, a latência é muito alta, quanto menos requisições você fizer, melhor. Então, a gente pode trabalhar aqui com esse fluxo.

**[08:07]** E ele é muito parecido com a authorization code, a gente consegue implementar aquela política lá do nonce, do state parent, apesar de elas não serem tão efetivas, porque uma vez que a responsabilidade está toda ali no browser, você pode fazer injeções de código. Eu coloquei essa explicação toda aqui para vocês poderem entender um pouquinho melhor, porque se eu estou no endereço com uma SPA, eu posso fazer uma injeção de código ali, eu posso mudar totalmente como funciona essas questões aí do próprio state parent, do nonce, etc. Elas não vão adiantar muita coisa, porque se a minha aplicação está do lado back-end, eu tenho controle sobre o código.

**[08:55]** Se está no front-end, eu não tenho controle. Uma extensão instalada no browser, qualquer outra coisa, pode fazer uma mudança ali no código e conseguir capturar tudo isso aqui, etc. Show de bola. Então, como nós vamos ter que construir uma aplicação front-end, eu quero criar aquela aplicação React, eu não quero focar React nesse momento para poder formalizar uma autenticação com o Kikoku, eu só quero que você pegue a ideia. Então, vai ser legal que a gente vai acabar criando a autenticação com esse fluxo sem utilizar nada. A gente vai utilizar o mais básico, React Router com React. Eu não quero adicionar nenhuma lib, nada. Tem o Kikoku.js que pode ser usado, mas a gente precisa entender os fluxos para, de fato, solidificar essa base que a gente está aqui no curso para poder aprender, de fato, como que funcionam esses fluxos de autenticação, como que a gente se protege e etc.

**[09:53]** Então, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Implementando protecao CSRF com state param](../m07-ataques-no-authorization-code/f328-m07-a06-implementando-protecao-csrf-com-state-param.md) · [Criando projeto React SPA com Vite](../m08-fluxo-de-auth-implicit-flow/f328-m08-a02-criando-projeto-react-spa-com-vite.md) →
