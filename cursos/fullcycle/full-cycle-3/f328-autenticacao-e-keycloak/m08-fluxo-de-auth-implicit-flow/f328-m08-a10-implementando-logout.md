---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Fluxo de auth - Implicit Flow"
aula: 10
titulo: "Implementando logout"
duracao: "14:09"
status: transcrita
conteudo_id: 11017
video_id: "b7e8fb15-2d10-4578-b3f4-80aa36e1abdc"
temas: []
---

# Implementando logout

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Fluxo de auth - Implicit Flow](f328-m08-fluxo-de-auth-implicit-flow.md)

← [Protegendo rotas do React](../m08-fluxo-de-auth-implicit-flow/f328-m08-a09-protegendo-rotas-do-react.md) · [Teoria do Hybrid Flow](../m09-fluxo-de-auth-hybrid-flow/f328-m09-a01-teoria-do-hybrid-flow.md) →

## Transcrição

**[00:00]** Salve, Dez, beleza? Continuamos essa saga aqui no curso de Key Cloaking para a gente poder encerrar o nosso fluxo em implicit flow. Vamos fazer aqui o logout. Ele é bem parecido com o do authorization code, então, a gente vai até pegar aqui o endereço. É o mesmo sistema, tá? Então, como nós queremos fazer a lógica de forma abstrata, tem aqui o export, logout, vou colar aquele código ali fazendo as modificações necessárias. Então, aqui é a mesma história também. Se você passar o client ID, o Key Cloaking, na hora que redirecionar, ele vai mostrar aquela pergunta, aquele modal lá, você quer fazer o logout depois que o usuário clicar, que ele vai redirecionar.

**[00:57]** Se for passado o ID Token, nesse caso aqui é interessante ter o ID Token justamente para poder fazer o logout direto. Então, nós temos que passar esse carinha aqui. Vamos pegar do cookie. Eu já tenho acesso ali, cookies, não tem? Então, eu faço um cookies.get, ID Token, aí eu vou converter isso aqui, a tipagem para string, para ele não chiar. Aqui eu vou deixar também a possibilidade para sempre ser lembrado ali do client ID, não preciso desse cts.expectError. Aí aqui está o endereço, que não muda. E agora vem aqui o caso de destruir as coisas.

**[01:46]** Então, eu vou destruir accessToken, ID Token, o nonce, e o state também que se tem, eu deixo todo o lixo, não deixo nenhum lixo, na verdade, aqui na aplicação. E agora vem o endereço, que é o mesmo, mas aqui a diferença é que a gente vai fazer em location href. Agora que eu estou pensando na questão aqui do endereço de login, poderia também fazer um location href aqui direto, porque acho que quando a gente quer gerar o endereço, não tem nenhum motivo.

**[02:41]** Ou eu poderia querer armazenar o endereço antes e redirecionar depois. Talvez retornar aqui o endereço como ali em cima. Vamos criar aqui um makeLogoutUrl. Acho que para testar fica mais interessante. Poderia talvez ter até uma outra função redirect que usasse essa aqui. Então, aqui eu só quero retornar. Ficou de bola. Inclusive, lá no contexto, então, eu quero fazer uma mudança aqui. Aqui vai ser o makeLogout. Url. Que vai retornar uma string. Aqui ele não vai chear comigo, mas eu tenho que colocar correto aqui.

**[03:35]** Na verdade, até seria interessante colocar mais juntinho aqui. Então, vamos subir para cá. Isso aqui também sobe. Ele está cheando por conta de quê? Não. Está aqui. Se eu colocar um sm... Não, aqui é sm, não vai rolar. Se eu passar um expectError, aí ele vai... É bom que ele fique em cima, que não vai dar o erro. Tem uma função vazia aqui também com esse link não chear com a gente também.

**[04:26]** Isso aqui é um disable, né? Na linha ali. Agora, vem aqui essa informação que é igual a informação do makeLogout.url, a mesma coisa. E aqui vem... Tiro essa de baixo, que a gente tinha colocado apenas para servir de scora. E vem essa aqui. Agora, eu passei a informação aqui. Ele está cheando por conta de quê? Ele está pedindo a informação... Ah não, aqui é makeLogout.url. Passo para cima.

**[05:12]** Passo para cima aqui também. Achou de bola. Então, não tem mais nenhum erro de tipo. Agora, dentro do Logout, nosso componente aqui de Logout, a gente faz aquela mesma estratégia. Faz lá o loading. Acessa o contexto de autenticação. A gente vai vendo como que fica fácil não ficar fazendo nada ali do útil. Está tudo no React Live. A gente simplesmente aqui deixa o loading ali. Usa o UseEffect para poder... Eu preciso somente do Logout. Então, não preciso nem do contexto todo.

**[06:01]** Pego aqui a função. Tenho que passar ela aqui. Pego aqui a função. Tenho que passar ela como dependência como eu vou usar ela ali. Mas também ela é imutável. Compilate já estava fazendo certinho aqui enquanto eu estava colocando errado. Então, ele faz o loading e aí eu vou fazendo o redirecionamento. O loading fica aparecendo enquanto não redirecionar. Maravilha. É só isso. O Logout não tem mais nada. Destrói os cookies e faz o redirecionamento. Então, agora a gente vai ver que ao fazer aqui o Logout ele vai redirecionar para o QCloak, vai voltar para o Login.

**[06:50]** Porque para onde que a gente vai redirecionar de volta? Pegando aqui o Utils. Ele vai redirecionar para o Login que vai voltar para o QCloak mostrando o formulário de autenticação. Então, vamos lá. Vou acessar aqui o Logout. Aqui o nosso formulário. Ah não, o ID Token ficou inválido. Por que ele veio como Undefined? A gente não tinha aqui. Agora não vai ter mesmo, né? Se eu fizer aqui o Login. Fiz aqui o Login e o ID Token está aqui.

**[07:38]** O ID Token está aqui. Ele chamou o endereço. E fez o redirecionamento. Aqui ele fez o Remove. De todo mundo. O endereço está certinho. O Cycle Helm. Beleza. Então, o que está faltando aqui? Tem algum furo que ainda não percebi na hora que eu faço um Logout.

**[08:27]** Ele não está passando o ID Token em Hint. É justamente por que ele não está conseguindo pegar. Vamos lá. Vamos só chamar isso aqui em vez de redirecionar para ver por que ele não está conseguindo pegar o ID Token. Estou acessando a linha 3000 Logout.

**[09:19]** E a linha 68 que é justamente a que a gente está fazendo é que ele não está acessível. Estou pegando o KUX e etc. A gente colocou a informação com o ID Token porque senão nem iria. E está aqui. O ID Token. A gente tem essa informação dentro de KUX. Não. Não temos. Vamos fazer o Login novamente. Agora a gente tem. Agora sim ele mostrou.

**[10:05]** Beleza. Vamos fazer toda a limpeza aqui. Na verdade já está tudo limpo. Eu tenho que voltar novamente aqui como estava. Vou deixar essa aqui comentada desencargo. Vamos lá. Então aqui. Vamos primeiro só acessar o Admin. Ver se está ok. A gente tem ali a ID Token. Tudo certo. Está em Logout. O problema está via aqui as renderizações do Logout que acontece duas renderizações quando é feito o Location.href.

**[10:54]** Tem outra que acontece logo em seguida porque a página está carregando e tudo é muito rápido. Então na segunda vez o ID Token já morreu porque ele foi removido e ele tenta redirecionar. Aquele redirect primeiro que foi feito na verdade não é o que está sendo feito porque foi aplicado um novo logo em seguida e não é enviado o ID Token. Então coloquei aqui um if para poder retornar falso nesse método aí eu faço a verificação lá dentro do componente porque se for falso eu não vou fazer o redirecionamento. Então vamos fazer aqui o teste novamente. Deixa eu verificar se eu estou ainda autenticado.

**[11:41]** Não estava, agora estou. Então tem lá os dois tokens. Ao fazer o logout ele redirecionou para falso. Ele tem muita coisa. Vamos ver o que aconteceu aqui. Agora estou aqui no admin. Então ele fez o redirect para falso. Estou retornando falso. Na verdade aqui é login ou melhor logout URL.

**[12:31]** Então vamos fazer aqui o admin e agora vem o logout. Pronto, então verificando aqui o fluxo, acessei o logout, foi redirecionado lá para o KeyCloak com o ID Token corretamente aí ele volta para o login da nossa aplicação. Cadê o login? Está aqui o login e depois ele volta para o KeyCloak de novo. Maravilha, então é só a gente fazer o login novamente se a gente quer se autenticar. Pronto. Então pessoal, isso aqui encerra o nosso fluxo de Implicit Flow. Eu quero lembrar aqui mais uma vez das vantagens e desvantagens desse fluxo e que a gente poderia implementar o Authorization Code tranquilamente.

**[13:28]** Deixei claro bem no começo. Inclusive é o recomendado, mas se você quer realmente a performance está aí mais esse fluxo inclusive que muita gente não conhece. E esses conceitos que a gente está vendo aqui nas aulas vai ajudar você principalmente na hora de trabalhar lá com KeyCloak JS que é a lib que a gente poderia usar aqui que já mastiga, feita aí pela própria equipe do KeyCloak que mastiga tudo isso. Então vai ter um momento lá que você vai iniciar lá, você vai passar assim Flow Implicit. Agora você sabe como funciona o processo isso faz total diferença para saber o que vai acontecer nessa autenticação. Então pessoal, vamos seguir na nossa saga, é isso aí e até a próxima.

---

← [Protegendo rotas do React](../m08-fluxo-de-auth-implicit-flow/f328-m08-a09-protegendo-rotas-do-react.md) · [Teoria do Hybrid Flow](../m09-fluxo-de-auth-hybrid-flow/f328-m09-a01-teoria-do-hybrid-flow.md) →
