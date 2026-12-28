---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Fluxo de auth - Implicit Flow"
aula: 9
titulo: "Protegendo rotas do React"
duracao: "05:22"
status: transcrita
conteudo_id: 11016
video_id: "f9f16e64-0240-44b1-90a2-86d5645bf8c9"
temas: []
---

# Protegendo rotas do React

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Fluxo de auth - Implicit Flow](f328-m08-fluxo-de-auth-implicit-flow.md)

← [Implementação do Context API de Auth - parte 2](../m08-fluxo-de-auth-implicit-flow/f328-m08-a08-implementacao-do-context-api-de-auth-parte-2.md) · [Implementando logout](../m08-fluxo-de-auth-implicit-flow/f328-m08-a10-implementando-logout.md) →

## Transcrição

**[00:00]** Salve dezas, beleza? Vamos continuar nossa saga aqui no Kikloke. Nesta aula, nós vamos implementar uma proteção para a parte que o usuário tem que estar autenticado. Nós só temos uma página protegida, que já é mais que suficiente para ver como que isso funciona, que é a admin. Então, no caso aqui do React Router, como que seria a proteção? Nós vamos criar... Tem várias formas de determinar essas rotas aqui do React Router. Essa forma aqui é a forma Typescript barra JavaScript de fazer, mas tem uma forma que eu poderia declarar um browser router aqui diretamente e chamando ali o componente de rota.

**[00:48]** Na verdade, route, né? Vou colocando aqui os routes e apontando. Essa forma aqui eu acho mais interessante porque normalmente na aplicação você tem várias rotas e visualmente eu entendo que essa forma aqui é mais interessante, inclusive até para você poder separar no arquivo e fazer algumas manipulações. Então, o que a gente vai fazer aqui é criar um componente para poder envolver. Eu não preciso adicionar essa lógica dentro do próprio admin. Isso não é legal. Eu apenas pego aqui o contexto de autenticação e uso. Mas colocar essa lógica para ver se eu estou autenticado ou não dentro da própria página, daqui a pouco tem tantas responsabilidades aqui que não fica legal isso.

**[01:42]** A gente vai criar aqui então um private route isso aqui vai ser um componente react comum. Na verdade a lógica é muito simples e a gente vai envolver, claro, todas as páginas que querem se proteger. Então, nós vamos ter aqui um props qualquer com children porque aí sempre vai ser props.children a gente vai colocar ali o conteúdo da própria página. E aqui no começo que nós vamos acessar o contexto, pegando do contexto que foi criado e aí eu verifico aqui tá? Logo de cara eu não estou autenticado a gente simplesmente faz o retorno não tem o que pestanejar aqui. Usa lá o navigate que é o componente, a gente já retorna um componente para poder fazer a navegação retorna lá para o login então aqui fechou o if e pronto olha só já estamos com a nossa lógica. Agora aqui no app só chamar o private route e envolver o admin pronto então antes de renderizar o nosso admin passa pela nossa rota

**[03:24]** privada, que é o nosso protetor poderia mudar o nome disso aqui também para protected page ou algum outro nome também não teria problema então agora para fazer esse teste ao atualizar aqui deu tudo certo, significa que a gente está conseguindo acessar mas se eu tirar o access token, que é o scope para verificar se a gente está autenticado ou não e atualizar a minha página vocês viram o que aconteceu? que ele foi lá para o keycloak e voltou será que eu consigo pegar isso aqui? acho que ele limpou tudo aqui, vamos retirar o access token e atualizar novamente ele foi lá para o keycloak ele bateu lá como lá está autenticado ele volta e a gente está autenticado aqui novamente, mas ele não deixou acessar o admin e assim a gente protegeu e aí entraria outras lógicas também que eu poderia pegar esse private route aqui, poderia ter uma lógica para poder verificar se o usuário está autorizado porque uma coisa é estar autenticado outra coisa é eu estar autorizado se eu tenho realmente a role de admin ou a permissão necessária aí poderia passar se outras coisas aqui poderiam receber alguma propriedade, para acessar aqui o admin, tem que ser admin então, dentro desse private route se verificaria se o usuário

**[05:06]** também está autorizado e aí teria algum tipo de tratamento de erro, algum redirecionamento e etc, a lógica seria exatamente essa, maravilha pessoal fechamos essa parte agora só falta o logout então é isso aí e até a próxima

---

← [Implementação do Context API de Auth - parte 2](../m08-fluxo-de-auth-implicit-flow/f328-m08-a08-implementacao-do-context-api-de-auth-parte-2.md) · [Implementando logout](../m08-fluxo-de-auth-implicit-flow/f328-m08-a10-implementando-logout.md) →
