---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Claude Code"
modulo: "Colocando em prática"
aula: 11
titulo: "Simply e verify"
duracao: "09:48"
status: transcrita
conteudo_id: 18403
video_id: "74209462-93be-4dc9-acee-15da9a55435d"
temas: []
---

# Simply e verify

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Claude Code](../fc19-nivelamento-claude-code.md) › [Colocando em prática](fc19-m02-colocando-em-pratica.md)

← [Dynamic workflow](../m02-colocando-em-pratica/fc19-m02-a10-dynamic-workflow.md) · [Código-fonte](../m03-codigo-fonte/fc19-m03-a01-codigo-fonte.md) →

## Transcrição

**[00:00]** Bom pessoal, agora a gente vai falar sobre um outro comando que se chama, na verdade, dois comandos, né? Que vão nos ajudar aí também no nosso dia a dia, independente da forma que você está utilizando o Cloud Code. Se você está utilizando para desenvolvimento, para código de forma geral, esses carinhas vão te ajudar. Então, nós vamos falar do Simplify e do Verify. E para a gente começar a entender um pouco aí do Simplify, vamos começar com ele, tá? O que eu fiz? Eu gerei uma demo, e essa demo basicamente vai ser o quê? Um arquivo alpha.js com alguns smells aí, como por exemplo, um import não utilizado, uma variável temporária que está redundante, um if totalmente alinhado ali, que daria para achatar, enfim, se a gente observar aqui dentro, nós temos o código que foi gerado, e aí você percebe que é cheio de smells, né?

**[00:55]** A gente tem um crypto aqui que não está sendo utilizado, esse monte de if aqui, que não faz sentido ter, enfim, um monte de coisa que está feio, está ruim e tudo mais. E o que acontece? Quando a gente utiliza o Simplify, o objetivo dele é fazer o seguinte, é pegar o arquivo em questão, ou os arquivos em questão, verificar aquilo que foi mexido, recentemente e a partir dele fazer um mini code review. Só que ele vai disparar três agentes em paralelo, cada um por um ângulo e depois ele vai aplicar as correções sozinho. Na prática, então, o que ele faria? Ele pegaria essa parte dos imports, pegaria aquele monte de if alinhado e corrigiria todo o nosso arquivo.

**[01:45]** Para a gente entender isso melhor, vamos dar uma olhada, então, neste cara aqui e como que a gente pode melhorar através do Simplify e também do uso do Verify. Perfeito? Vamos embora. Então, vamos voltar aqui. Vou utilizar um comando chamado diff, tá? Esse comando basicamente vai vir o quê? Vai vir o que mudou. Como a gente... Se está trabalhando somente neste arquivo, você pode perceber que a nossa única mudança ali foi o nosso auth.js. Então, aqui eu consigo ver o que foi alterado e o que foi retirado e tudo mais. Nesse nosso caso, como foi um arquivo que geramos agora, só temos aqui o diff de algo que foi acabado de gerar, beleza? Então, vou pressionar um ESC aqui.

**[02:35]** E agora que a gente já entendeu as diferenças, o diff, O que eu vou fazer? Eu vou rodar o meu comando Simplify. Então, para isso, vou dar um barra Simplify e vou dizer qual o arquivo que eu quero trabalhar. Qual o arquivo, qual o diretório ou quais arquivos eu desejo. No nosso caso aqui, vou apontar o nosso diretório completo, o src-alpha. Aqui no nosso caso, só temos um único arquivo, conforme já apresentei para vocês. Pressiono o Enter e agora vamos... verificar o que está acontecendo. Então, ele já começou a rodar. Vamos dar uma aguardada para a gente ver o resultado. Show de bola. E olha só, ele já começou a fazer as minhas alterações.

**[03:23]** Então, ele já verificou aqui o que dá para ser simplificado. Temos aqui os ifs alinhados, alinhados. Temos novamente os ifs alinhados. Temos uma parte aqui de dead code, né? E temos também um import, que é o crypto que não estava sendo utilizado. Dessa forma, o que aconteceu aqui? Ele meio que fez o review dessa minha função. E olha só, tornou uma função que estava cheia de smells, vamos dar uma olhada como ela ficou agora, em algo muito mais bonito, muito mais bem escrito. Então, esse carinha basicamente consegue fazer... algo muito interessante e que vocês podem adicionar no workflow de vocês. Começa o seguinte, antes de você fazer um PR e mandar qualquer tipo de comentário para qualquer lugar que seja, por que não rodar um simplify para verificar se está tudo direitinho, se não tem nenhum tipo de smell e coisas relacionadas a isso.

**[04:22]** Dessa forma você garante que a gente continua tendo ali uma qualidade mesmo do código sendo gerado. por LLM. Porque a gente sabe que mesmo que a gente trabalhe com skills, trabalhe com convenções, que a gente faça um prompt bem feito, acaba que em dado momento, pela LLM não ser determinística, ela acaba se confundindo ali diante do contexto que está enchendo e ela pode alucinar em dado momento. Simplify é sempre interessante o uso. Bom, pessoal, agora o que a gente vai fazer? A gente vai falar sobre o Verify. E para falar sobre ele, o que eu fiz? Dei um clear na minha sessão e já joguei um outro prompt aqui para gerar mais um exemplo.

**[05:08]** Então, ainda na mesma pasta, movi o nosso alpha.js, agora refatorado, para dentro de uma pastinha chamada archive. E aí pedi para o Cloud gerar um aplicativo aqui, bem simples, Node.js, que vai fazer um processo de login. E esse login é feito de forma muito simplificada. Deixa eu mostrar aqui para vocês. Basicamente, ele tem aqui uma página, tem uma rota login, e aí eu tenho aqui o meu post login, que faz uma verificação. Se você analisar, a parte de autenticação já está até fixada aqui no próprio código. É só para realmente nós demonstrarmos aqui o uso do Verify. Fechou? Então, vamos lá. Ele já me entregou toda essa estrutura proposta, e agora... Vamos falar um pouco sobre esse cara.

**[06:00]** Seguinte, pessoal. Então, temos ali o nosso Simplify, código bacana, legal, pronto para o nosso Code Review. Só que a gente cai em uma outra cilada que também faz parte das ciladas da LLM, que é o quê? A gente pode pedir para a própria LLM produzir os nossos testes e também pedir para ela rodar os nossos testes. Mas, em dado momento, devido... ao contexto encher e coisas relacionadas a isso, ela pode simplesmente fazer com que os testes sejam apontados ali como skip, para que ele não rode, ele fique verde e simplesmente não rode. Ele pode fazer com que o teste retorne somente um true, para ficar verde e passar também. Enfim, o ponto que eu quero chegar aqui é que a gente não tem de fato...

**[06:49]** Uma forma de comprovar que aquele teste está funcional, que todos os testes que foram gerados ali, através da inferência da LLM, realmente faz aquilo que deveria ser feito. Então, para isso, existe também um outro comando, que é o nosso Verify. E esse carinha, basicamente, vai fazer o quê? Ele vai provar que realmente aquele teste ou aquela ação está funcional. Ele vai realmente executar. Inclusive... executa até no browser real, quando faz sentido e tudo mais. Então, o que nós preparamos aqui? Nós preparamos um login, perfeito? O que eu vou pedir? Eu vou pedir para que rode o nosso Verify. Então, eu vou colocar aqui um Verify e vou colocar assim, o formulário de login, envia e redireciona para o dashboard.

**[07:48]** Dados a serem utilizados. Deixa eu pegar aqui o nosso dado e colar aqui. Vamos ver aí qual vai ser o resultado. Já leu e agora vai começar a rodar. Começou a iniciar o server. Já verificou que o form está sendo renderizado. Agora vai fazer o teste clicando no entrar de fato. Tivemos um 302, redirect e o location dashboard. Ou seja... Aconteceu exatamente aquilo que a gente gostaria que tivesse acontecido. Dessa forma, vamos ver aqui qual vai ser a outra situação.

**[08:38]** Prontinho, já certificou que o admin apareceu. E aqui eu tenho a conclusão da verificação. E olha só o que aconteceu. Eu tenho um veredito que tudo ocorreu da forma como esperado. E aqui ele vai trazendo para mim o que ele fez, como ele fez, os testes que ele executou. para garantir que realmente aquilo que foi proposto foi testado. Mas não só os testes básicos, né? Repare que ele foi no login, foi lá no post, enviou os dados, fez um curl para verificar se realmente a página retornava ou não, depois foi até o dashboard, depois ele testou com o password incorreto, e ainda ele encontrou um case, no caso, empty fields, para verificar se dava ainda erro.

**[09:25]** quando ele clicava ali no login. Então, perceba que o Verify realmente te garante, além do nosso Simplify, que vai te garantir um Code Review, também garante aqui mais um gate de qualidade para que você, antes do seu processo de PR, de commit, de forma geral, consiga garantir que está tudo funcional. Fechado?

---

← [Dynamic workflow](../m02-colocando-em-pratica/fc19-m02-a10-dynamic-workflow.md) · [Código-fonte](../m03-codigo-fonte/fc19-m03-a01-codigo-fonte.md) →
