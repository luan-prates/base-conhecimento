---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Claude Code"
modulo: "Introdução"
aula: 7
titulo: "Modos e settings"
duracao: "10:50"
status: transcrita
conteudo_id: 18392
video_id: "02e96048-72f9-422f-b2a9-532f6b5022c7"
temas: []
---

# Modos e settings

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Claude Code](../fc19-nivelamento-claude-code.md) › [Introdução](fc19-m01-introducao.md)

← [Modelos e settings](../m01-introducao/fc19-m01-a06-modelos-e-settings.md) · [CLAUDE.md e sua importancia](../m02-colocando-em-pratica/fc19-m02-a01-claude-md-e-sua-importancia.md) →

## Transcrição

**[00:00]** Bom pessoal, então o nosso foco aqui é falar um pouco mais do uso no dia a dia ali no Cloud Code, tá? Depois a gente vai passar um pouco a respeito dos modos e também falar um pouco dos comandos e de um arquivo que se chama cloud.md. No dia a dia, o Cloud Code pode ser utilizado para N tipos de situações, tá? Não necessariamente focado só na parte de código, tá? Mas você pode pedir explicações. Você pode fazer pesquisas, processo de research sobre algo específico que você quer saber, que envolva código ou não, tá? Você consegue fazer implementações de fato, criar arquiteturas, enfim. Hoje a gente já tem uma abrangência de uso do Cloud Code, assim como outras ferramentas, em diversos contextos, tá? Então, por exemplo, se eu quiser vir aqui e pedir para que ele faça uma busca...

**[00:57]** Busque rapidamente as formas de autenticação que estão sendo utilizadas em 2026. Ele vai compreender o que eu estou pedindo e a partir desta compreensão vai gerar um contexto para que eu obtenha a minha resposta. E para isso ele vai me fazer algumas perguntas, vai pedir também algumas permissões de execução de comando para que ele consiga me devolver as nossas respostas. E a primeira coisa que a gente deve entender acerca disso é que é uma ferramenta. E para garantir segurança, toda e qualquer ferramenta que ele vai utilizar, quando nós utilizamos o Cloud sem aquele bypass de permissão, ele vai me pedir um acesso.

**[01:46]** Ou seja, você realmente me autoriza a usar aquilo que eu estou querendo utilizar, que no caso aqui é a ferramenta de web search. Se eu faço o processo de autorização, o que acontece é gerado uma pastinha chamada .cloud e aqui dentro é gerado um arquivo chamado settings.local. Aqui dentro eu vou ter então um apanhado de informações e essas informações vão ser de permissões e de não permissões que neste projeto eu estou apto a utilizar. E com isso, ele vai guardar isso em memória e não vai ficar fazendo esse processo de autorização todas as vezes que for necessário. Então, se você vê aí pastinhas .cloud dentro dos repositórios e tudo mais, ou dentro dos projetos que você está utilizando, não se preocupe, porque isso é algo comum a partir.

**[02:45]** De hoje, beleza? Então, vamos abrir aqui e vamos ver qual foi o resultado, né? Então, falou aqui do passkey, falou das chaves de segurança, biometria, MFA moderno, algumas tendências emergentes, né? Autenticação contínua, adaptive authentication, device true e identidade descentralizada. Então, veja só. Eu fiz um pedido, ele me pediu a permissão para utilizar uma determinada ferramenta, fez o planejamento, a execução e me trouxe o resultado. Uma coisa que é importante a gente entender é que, a depender da seleção, da escolha que eu faço, eu posso permitir que o WebSearch seja utilizado somente uma única vez, e aí ele não vai criar este settings.local e guardar essa informação.

**[03:33]** Eu posso permitir que ele seja sempre utilizado. Por isso que existe este nosso arquivo de settings.local, tá bom? Porém, existe uma pequena diferença nesse processo de planejamento e execução dos comandos, que são tools que o próprio Cloud Code vai utilizar para gerar os nossos resultados. E essas tools podem ser comandos Linux de bash, como grep, ls, cp, coisas nesse sentido, como ferramentas externas também, como o WebSearch que eu havia mostrado para vocês e outras existentes. Existe a diferença que eu havia comentado com vocês em... executar algo dentro do Cloud Code e permitir que ele faça o write, o read de arquivos dentro do nosso projeto. Para isso, a gente precisa utilizar o que a gente chama de modes.

**[04:27]** E para que você consiga entender quais são os modos que nós temos atualmente, é necessário que você aperte Shift mais Tab. E aí você vai perceber que aqui embaixo já surgiu um Accept. Edit on. Depois eu aperto de novo, eu tenho o plan mode on e depois eu tenho o auto mode on. Pressionando mais uma vez, eu volto para o meu padrão. Então, quando a gente entra neste item aqui, que é o accept edit on, o que eu quero dizer? Eu quero dizer que existe uma pequena diferença entre planejar, executar comandos e fazer a nossa implementação, a nossa escrita de fato dentro de um arquivo. E o modo AcceptEditsOn vai fazer com que eu autorize o Cloud, na verdade, o Cloud peça permissão para que ele livremente consiga realizar a edição dos meus comandos em determinada pasta, em determinado diretório. Beleza? Já!

**[05:36]** O plan mode, como o próprio nome diz, é focado na parte de planejamento. Então, é muito provável que você vá utilizá-lo durante vários momentos, porque preciso criar algo, não tenho uma ideia bem definida, o que vai acontecer? Eu vou para o meu modo de planejamento e a partir deste modo de planejamento eu estruturo a minha ideia, certo? Como eu estou? Dentro de um modo de planejamento, obviamente, eu tenho um ambiente mais fechado, mais focado mesmo na parte de planejamento. E aí, conforme necessidade, eu posso ir alternando o modo que eu quiser, em determinados momentos, eu posso terminar de planejar tudo, alterar para um Accept Edit, por exemplo, e fazer com que aquele meu planejamento seja salvo dentro do meu projeto para a posterior execução.

**[06:31]** Por fim, eu tenho um carinha que se chama Como o próprio nome já diz também, ele é algo totalmente automático. Então, o Cloud Code vai fazer as verificações necessárias e vai decidir o que pode ser feito ou não. Beleza? Ponto importante é que toda vez que algo é colocado aqui no Accept Edits On, e esse algo seria a execução de um write, por exemplo, em um arquivo, a gente também tem... essas informações sendo salvas ali dentro do nosso arquivo de settings. E existe também três tipos de settings. Primeiro, o settings local, que é esse que eu mostrei para vocês. Depois, nós temos um settings que pode ser compartilhado entre diversos projetos.

**[07:19]** E, por fim, a gente tem um settings que é global. E esse está dentro da pasta de instalação do Cloud Code, perfeito? Então, a depender do tipo de permissão... do tipo de segurança, né, nível de segurança que você quer trabalhar, você pode setar essas informações em diferentes níveis, beleza? E aí agora você deve estar se perguntando, tudo bem, entendi que existem vários modos aí, como é que eu faço pra utilizar isso na prática? Bom, pra isso, o que é que a gente vai fazer? A gente vai criar um pequeno projeto Next .js, tá, pra que a gente consiga entender isso que eu expliquei pra vocês agora na prática e também já iniciar um outro assunto que é super importante que vocês entendam. junto comigo. Beleza? Então, vamos lá. Eu vou pedir dentro do cloud, na mesma sessão, tá? Não tem nenhum tipo de problema.

**[08:07]** No meu, accepteditson para criar um projeto Next .js chamado demo .cloud .md usando npm configure o script de dev para rodar em uma porta específica que vai ser por exemplo, uma variável de ambiente obrigatória, next public name, lida na página inicial, com um env exemplo de referência e uma página inicial colorida, escrita hello from cloud code. Não gere agents. .md e o cloud .md, ok?

**[09:14]** Então, vamos aguardar aqui e agora o que vai acontecer? Ele vai executar aquilo que eu pedi, porém, olha só o que ele vai fazer aqui. Como é um comando bash, lembra que eu falei que ele ia planejar e executar os nossos comandos? Eu tenho que dar permissão. Então, eu vou dizer que sim, se eu só quero que isso aconteça uma única vez e toda vez eu tenho que ficar permitindo, Ou, se eu não quero que ele me peça permissão novamente, eu dou um yes. E aí, quando eu dou esse yes, eu volto aqui no nosso settings .json. Olha só o que aconteceu aqui. Eu já tenho salvo que é um comando permitido. Além disso, ele vai me pedir alguns outros comandos, né? E eu vou estar sempre aceitando ali. E aí, novamente, ele está me pedindo aqui para utilizar um comando.

**[10:02]** Vou fazer com que eu sempre possa utilizar. Se a gente for analisando... Os logs aqui. Olha só o que está acontecendo. Toda e qualquer informação nova que ele precise de alguma permissão, ele vai me pedir essa permissão. E aí eu posso escolher se algo vai ser 100 % liberado ou não. Aí a gente já tem o nosso resultado aqui. Beleza? Já temos também o como rodar e tudo mais. Show de bola. Então, agora o que a gente vai fazer? Na nossa próxima aula, a gente vai entender sobre o comando init e também vamos falar um pouco sobre o Cloud SDK, que é um arquivo essencial para que você consiga trabalhar da maneira mais correta possível quando estamos utilizando o Cloud Code, beleza?

---

← [Modelos e settings](../m01-introducao/fc19-m01-a06-modelos-e-settings.md) · [CLAUDE.md e sua importancia](../m02-colocando-em-pratica/fc19-m02-a01-claude-md-e-sua-importancia.md) →
