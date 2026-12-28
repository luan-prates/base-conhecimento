---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Portal do usuário - Codeflix - React.js (Front-end)"
modulo: "Componentes Fundamentais"
aula: 13
titulo: "Forget Password Form"
duracao: "07:16"
status: transcrita
conteudo_id: 11811
video_id: "90ec907e-ade1-40d7-9e90-bccfb6d1d003"
temas: []
---

# Forget Password Form

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Portal do usuário - Codeflix - React.js (Front-end)](../f331-portal-do-usuario-codeflix-react-js-front-end.md) › [Componentes Fundamentais](f331-m02-componentes-fundamentais.md)

← [Login Form](../m02-componentes-fundamentais/f331-m02-a12-login-form.md) · [Zod Validation 1](../m02-componentes-fundamentais/f331-m02-a14-zod-validation-1.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Espero que vocês estejam muito bem, eu estou muito bem. Sejam muito bem-vindos, sejam muito bem-vindas a mais uma de nossas aulas. Então, galera, vamos dar continuidade agora. A gente vai ter uma aula mais rapidinha que vai ser falando da página de esquecer a senha. Então, o fluxo de esquecer a senha, a gente não vai implementar a lógica em si agora, até porque a parte de autoedicação a gente vai ver um pouquinho mais pra frente no curso, como a gente automatiza isso e como lidar com providers para autoedicação. Mas, o que a gente vai estar fazendo aqui é criando a interface para a página de esquecer a senha, igual como a gente fez agora para a página de registro e de login. Então, vão vir aqui comigo e vamos pôr a mão na massa. Beleza? Então, olha só. Temos aqui agora a nossa página de registro e a nossa página de login funcionando da forma que nós havíamos implementado.

**[00:52]** O que está faltando agora é simplesmente fazer o mesmo, só que para a nossa página de esquecer a senha. Então, vão vir aqui em Fogado Password, olha só. E aqui, como a gente não vai precisar de um componente reutilizado, por quê? Porque esse formulário vai ser diferente. Esse formulário a gente quer que ele tenha apenas um campo, que seja o campo em si de eu esquecer a senha. Então, vou mandar aqui um campo com o meu e-mail para que eu receba o e-mail, e aí sim, ao clicar nesse e-mail, eu receberia um link que me traria para a parte de definição de senha novamente. Então, a gente poderia pegar o formulário de registro e até reaproveitar ele um pouco mais na frente para fazer a parte do, tá, eu vou precisar agora simplesmente recuperar minha senha ou redefinir minha senha.

**[01:38]** Então, vamos vir aqui comigo e a gente vai criar ele do zero. Então, a primeira coisa que eu vou fazer, igual com as outras páginas, a gente vai criar um componente aqui para o nosso formulário, eu vou botar Forgot. E aí, vou criar um arquivo. Aqui, a primeira coisa, ele também vai ser um UseClient, então a gente vai ter aqui UseClient. Beleza, por que UseClient? Porque a gente vai fazer validações e vai ter interações no lado do cliente, lembrando que quando a gente coloca a tag UseClient, isso indica para o Next.js que esse componente vai ser renderizado apenas no lado do cliente, não vai ser renderizado no lado do servidor. Então, a primeira coisa que eu vou fazer aqui é já colocar a nossa função de onSubmit, igual como a gente já fez nos outros, então, a gente vai ter aqui o onSubmit.

**[02:32]** E esse onSubmit vai receber um evento de formulário, e a primeira coisa que eu vou fazer é prevenir que esse formulário seja enviado. A gente está colocando um alerta aqui simplesmente para denotar qual página nós estamos nos referindo. E aí, agora, a gente vai fazer a mesma coisa. Então, aqui, eu vou ter o meu form. E eu já vou colocar aqui para a gente ver o passo a passo. Então, aqui vai ser forgot password. Essa tá sendo a nossa página por enquanto. Eu vou colocar aqui simplesmente o h1 com o lá. E aqui dentro do nosso page, a gente vai importar esse formulário agora. Então, importamos esse formulário. Vou salvar.

**[03:19]** Então, importamos esse formulário. Vou salvar. E agora eu tenho o lá aqui na nossa página. Nosso próximo passo agora é ver e estilizar da mesma forma que nós fizemos com os outros elementos. Então, eu vou copiar e colar a classe do form. Então, tem essa classe aqui. Perfeito, maravilhoso. Vou fechar aqui por enquanto. A gente vai já atribuir aqui o onSubmit, a função de Submit. Vou salvar aqui. E aí, agora o que a gente vai fazer, a gente vai simplesmente colocar um título para a nossa página. Então, eu vou vir aqui. A gente vai ter um containerzinho aqui. Essa classe dá a mesma forma. Eu vou copiar e colar. Como a gente já via antes.

**[04:06]** E aqui eu vou colocar esqueceu sua senha. Entre o seu e-mail para resetar o seu password. Olha só que legal. Beleza. Isso já dá uma melhorada aqui na nossa interface. Logo em seguida, a gente tem aqui o nosso inputField. E eu vou vir aqui e colocar o nosso e-mail. Olha só que da hora. Então, uma das coisas que a gente pode até melhorar é no nosso componente inputField. Tem um errinho aqui. Por enquanto, a label dele estava só para e-mail. A gente pode utilizar o id, porque o id é o que a gente está utilizando para o name. Então, outra modificação que a gente está podendo fazer para deixar a parte de acessibilidade correta.

**[04:52]** Ou seja, essa label agora corretamente aponta para esse input. Vou fechar aqui. E por último, a gente vai ter aqui a nossa parte de ação também. Onde eu vou ter um botão. E esse botão vai ser do tipo submit com o nome resetPassword. Não só isso. Eu vou fazer igual como a gente tinha feito nos outros formulários. Eu vou colocar aqui um div para dar um espaçamento correto aqui para ele. E aqui, lembrando que quando a gente estiver aqui no desktop. Nosso botão, ele toma uma proporção. E somente aqui no mobile, ele está tomando a tema inteira. Então, perfeitamente, agora nós temos os nossos três principais formulários por órgão. Sendo divididos de forma um pouco mais escalável. E a gente está reaproveitando o componente sempre que possível.

**[05:40]** Evitando ali fazer otimizações prematuras. Onde a gente vai poder agora tratar de como realmente conectar esses formulários com os seus respectivos... As suas ações. A gente vai ter validações diferentes. Então, essas três partes aqui da nossa aplicação já estão funcionando. Então, se eu vir aqui em login. Aliás, a gente pode simplesmente tentar submeter. Então, a gente vai ter agora validações do esquema do que a gente pode passar para esses formulários. E a conexão ali, fazendo meio que homínica de como é que o back-end responderia a esse tipo de submissão. Então, esses serão os nossos próximos passos. E para isso, você tem que ficar ligado nas próximas aulas. Onde a gente vai, de fato, conectar esses pontos.

**[06:26]** Beleza? Então, é isso pessoal. Espero que você tenha curtido essa aula. Lembrando que é muito importante a opinião de vocês. A gente tem muita coisa para ver nesse curso. Então, vai ser muito legal ver vocês poderem compartilhar isso. Adicionando isso aqui também. Esse projeto no currículo de vocês. No portfólio de vocês. É um projeto bem legal que vocês devem customizar. Eu quero ver muito. Vocês colocando a cara de vocês em cada projeto. Eu vou ficar muito feliz. E por favor, me adicione nas redes sociais. E manda lá uma mensagem para mim. Mostra lá o projeto de vocês. Vai ser bem legal. Tá certo? Lembrando que minhas redes sociais, como sempre, toda aula eu falo. É VitorMLK, todas elas. Vai lá. Manda uma requisição no LinkedIn, no Instagram. Manda lá seu projeto que eu vou ficar mega feliz de ver ele.

**[07:11]** Beleza? Então, eu vou ficando por aqui. E eu vejo você na próxima aula. Até mais.

---

← [Login Form](../m02-componentes-fundamentais/f331-m02-a12-login-form.md) · [Zod Validation 1](../m02-componentes-fundamentais/f331-m02-a14-zod-validation-1.md) →
