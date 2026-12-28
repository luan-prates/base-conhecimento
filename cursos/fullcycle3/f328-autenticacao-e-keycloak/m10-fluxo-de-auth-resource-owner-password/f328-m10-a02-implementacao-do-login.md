---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Fluxo de auth - Resource Owner Password Credentials"
aula: 2
titulo: "Implementação do login"
duracao: "11:14"
status: transcrita
conteudo_id: 11028
video_id: "8a420ec4-e41f-4c69-9d20-290bb3d5b0d4"
temas: []
---

# Implementação do login

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Fluxo de auth - Resource Owner Password Credentials](f328-m10-fluxo-de-auth-resource-owner-password.md)

← [Teoria do Resource Owner Password Credentials](../m10-fluxo-de-auth-resource-owner-password/f328-m10-a01-teoria-do-resource-owner-password-credentials.md) · [Implementando logout](../m10-fluxo-de-auth-resource-owner-password/f328-m10-a03-implementando-logout.md) →

## Transcrição

**[00:00]** Salve, Dez, beleza? Continua a nossa saga aqui no Kikloke. Agora, vamos implementar o login do Resource Order, Password Credentials ou Direct Grant. Eu vou utilizar o Express. Lembrando que a gente poderia trabalhar também com o React. Vou pegar lá o meu arquivo index.ts. Vamos criar aqui uma pastinha source com esse arquivo e nós vamos reaproveitar algumas coisas. Beleza. A gente vai trabalhar com a sessão da mesma forma, porque nós vamos armazenar os tokens na nossa sessão, uma vez que a gente tem a aplicação back-end para poder fazer a reutilização.

**[00:53]** Vamos começar aqui pelo login. Na verdade, o login vai devolver uma página de login. Então, posso fazer um resendfile, passando um HTML qualquer. Eu já tenho esse HTML pronto aqui. Na verdade, acho que nem precisa digitar do zero. Vou colocar um login HTML. Então, aqui uma página de login muito simples. Ao clicar no botão de login, o formulário vai enviar o username e o password.

**[01:42]** Aqui eu vou definir já, pelo menos, como tem que ser, porque eu estava fazendo um teste com o admin, que seria o que nós estamos utilizando ali com o nosso. Então, maravilha. Vamos entrar aqui no container. exec app-bash. Eu já posso fazer aqui o mesmo comandinho aqui no package.json. A gente vai pegar o Node.mon lá do authorization code. E aqui eu vou colocar... Aqui está um nome, não é? Vou colocar resource warner, senão vai ficar muito grande.

**[02:29]** E o nome da pasta que ficou grandinho, eu não vou me arriscar a digitar, com uma grande probabilidade de errar. Então, eu tiro isso daqui. Beleza. Quando eu fui testar esse comando, inclusive até o authorization code, aconteceu um erro aqui de lidar com o TypeScript. Eu achei estranho, por a gente não ter mudado as versões das bibliotecas, mas acaba que quando a gente agregou o byte, algumas coisas foram mudadas. Na verdade, nem era um erro por conta que o byte trouxe outras libs, mas é por conta da versão do Node. A gente estava usando a versão 19, que era uma versão que não era nem LTS.

**[03:15]** Então, eu acabei mudando a versão aqui para 18, que é LTS, e deu tudo certo. Então, você faça essa mudança aí na sua máquina também. É importante ponderar isso aqui, que eu vou executar daqui para frente para a versão 18. Se a gente tiver outro problema, muda lá para uma 20 da vida, mas acho que a 18 vai ser tudo bem, porque é LTS e a gente mantém mais estabilidade. Então, vamos fazer o seguinte aqui. Eu vou rodar o npm run resource warner. Ele está ali ouvindo a porta 3.000. E agora, voltando para cá, na nossa página aqui de login, nós vamos pegar o diretório corrente e pegar a página de login.html.

**[04:05]** Então, ao acessar aqui, vou pegar o navegador, ou melhor, nem precisa de navegador. Vamos usar o próprio... Já passa 3.000, o próprio browser interno. Ao fazer aqui o login, está aqui o meu usuário e a minha senha. Então, a gente já conseguiu mostrar o nosso formulário. Isso aqui é mel na chupeta, não pode ter erro em fazer isso aqui. Agora, nós podemos implementar a ação do nosso formulário, porque nós vamos enviar um post para a mesma rota. Então, nós vamos criar a mesma rota, porém com um verbo HTTP diferente. Então, vai ser aqui o barra login com post. Será que ele já vai fazer aqui para mim? Vou deixar essa brincadeira rolar para ver se...

**[04:56]** E aí, o compile.json parou? Bom, acho que o compile.json está meio em dúvida aqui do que fazer. Nós vamos receber aqui os nossos dados. Como nós vamos receber aqui o nosso formulário, em cima eu tenho que fazer um app.use express url encoded, passando um extended igual a true. Isso aqui é para a gente já receber os dados do nosso formulário aqui. E o safadinho já está aqui. Então, a gente já vai receber os dados do nosso formulário aqui. Do nosso formulário aqui, e o safadinho não colocou para mim.

**[05:46]** Então, do Bory, eu recebo as duas informações. Agora, aqui no caso, ele está colocando... Se bem que daria para poder fazer diretamente na requisição, não preciso do form.url ali, vamos colocar um await do FATAPI. Aí nós vamos ter, a primeira coisa, o url, que vai ser exatamente... Ele colocou hostdocker interno 8080, o nosso realm está certinho, essa aqui é o url. Agora, vem aqui o nosso objeto, a gente vai enviar um post, colocando o content-type form.url encoded, e vem o Bory.

**[06:37]** Aí a gente já coloca aqui o form.url encoded. E pronto. O que vai mudar para essa questão do direct grant, ou resource warning, vai ser justamente o grant-type password. Acho que a gente chegou a utilizar, a gente chegou a utilizar lá atrás. É verdade. Nós utilizamos esse recurso para poder gerar o token diretamente, porque é o fluxo mais rápido, não tinha nem lembrado disso. Aqui o primeiro exemplo. Agora a gente pode colocar aqui direct grant, ou resource warning. Vou acrescentar esse nome grandão aí.

**[07:27]** Tá. Maravilha. Então, aqui nós recebemos a nossa resposta, a resposta HTTP. Depois disso, a gente tem que pegar o result, vou deixar ele pegar o result dessa forma. Fazemos um react session, user igual ao result, depois faz lá um save na sessão. E aqui a gente coloca aquele velho expect error. E depois se redireciona ali para o admin. Então, aqui redirect para o admin, que seria o que a gente tem que fazer aqui.

**[08:15]** Ele está achando porque... Coloquei tipo... A verdade é que é res, não é? É o res, redireciona para o admin. Beleza. O logout eu não quero fazer aqui nessa aula, depois a gente conversa sobre isso. Tem o admin aqui que vai mostrar as mesmas informações. Então, a lógica é justamente essa. Faz lá a requisição, a gente armazena as informações localmente aqui. Vou fazer um console.log.result para sempre ficar ali no console o que foi feito. Tira esse cripto aqui que não precisa ser utilizado. Show de bola. Tudo ok. Então, se pôr o browser...

**[09:05]** Coloca na porta 3000, barra login. Ao clicar, eu acho que alguma coisa não deu certo porque ele não fez o redirecionamento, ou fez. Então, nós temos aqui os dois tokens. Se a gente quiser trabalhar com a id token, aí acrescenta-se aqui o scope. OpenID, como, inclusive, nós fizemos... OpenID, como, inclusive, nós fizemos lá atrás. A gente falou do scope OpenID. Mas por que ele não fez o redirect aqui? Tem o barra admin, normalmente.

**[10:01]** Inclusive, até o midor está presente. O midor também funciona da mesma forma. Aqui o isalf, a gente só verifica se tem acessão ou não. Não muda essa parte. Vamos rodar isso aqui num browser. Vou pegar aqui o próprio Firefox. Temos aqui rede. Acredito que seja aquele simple browser ali, que é muito simples e não foi. Então, agora veio. Então, nós temos acesso também ao id token. Vamos ver se o scope ID...

**[10:49]** Ou melhor, o scope está com o OpenID também. Então, pronto. A mesma coisa no React. A diferença é que lá no React você vai fazer uma requisição ajax utilizando feta API ou qualquer outra coisa. Depois você armazena no cookie. E isso a gente já mostrou aqui no curso. Foi de bola. O processo é bem simples. Na próxima aula, a gente conversa sobre o logout. Então, é isso aí, pessoal. Até a próxima.

---

← [Teoria do Resource Owner Password Credentials](../m10-fluxo-de-auth-resource-owner-password/f328-m10-a01-teoria-do-resource-owner-password-credentials.md) · [Implementando logout](../m10-fluxo-de-auth-resource-owner-password/f328-m10-a03-implementando-logout.md) →
