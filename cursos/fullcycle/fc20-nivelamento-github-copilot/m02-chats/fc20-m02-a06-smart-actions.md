---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Github Copilot"
modulo: "Chats"
aula: 6
titulo: "Smart actions"
duracao: "07:37"
status: transcrita
conteudo_id: 17494
video_id: "80c75138-30ab-4f40-beaf-3feabf27a2d3"
temas: []
---

# Smart actions

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Github Copilot](../fc20-nivelamento-github-copilot.md) › [Chats](fc20-m02-chats.md)

← [Checkpoints](../m02-chats/fc20-m02-a05-checkpoints.md)

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre as Smart Actions. Elas são ações inteligentes que estão espalhadas em várias áreas do VS Code para fazer algo sem um determinado prompt, sem que você tenha que abrir o Chat View e ficar fazendo determinadas interações. Vamos ver uma primeira Smart Action que talvez você já tenha utilizado. Mas ela é muito simples e poderosa, que é a renomeação de uma variável ou de uma função. Toda vez que você faz um rename, como eu pressionei F2 no meu teclado, todas essas opções que foram geradas, são geradas através do próprio Copilot. Só que não é como as extensões antigas que te davam um contexto muito pequeno, elas poderiam até ser um pouco inteligentes. Aqui nós temos inteligência artificial, usando o contexto do seu arquivo, documentações, também arquivos que estão abertos, nós já falamos sobre isso. Então é muito mais poderoso. Nós poderíamos mudar aqui para Payment Records. Fiz uma primeira Smart Action. Se eu selecionar essa linha, Veja que a lâmpada agora tem essas estrelinhas. Essas estrelinhas que na maioria das vezes você vai ver a Smart Action disponível para que você faça alguma coisa. Então, ele está me permitindo fazer Getter e Setter para essa variável, fazer modificação nela ou até uma revisão. Ele abre essa parte de comentários fazendo aqui uma revisão do trecho selecionado, Ele deu aqui até algumas sugestões de ThreadSafety, enfim. Agora ele vai mostrar esses comentários aqui do CodePilot e isso também acontece quando você sobe lá para o Request e coloca o CodeAgent como seu revisor. Então, veja, tem um comentário que pode me guiar depois, eu posso até pedir para ir a fazer

**[02:03]** alguma coisa em relação ao que ela identificou. Então aquela estrelinha aciona. Mas também nós podemos acionar Smart Actions através do clique direito do mouse. E tem a parte de Generate Code. Eu posso pedir para ele selecionar, ou melhor, para ele gerar uma documentação dessa função. Viu que ele usou o //doc? Você pode até pausar o vídeo. Ele usou o slash command, então lembrando que ele está associado com workspace, mas ele é uma ação inteligente que você não precisa abrir nem o inline chat e fazer algo do tipo. E aqui ele saiu documentando até mais coisas do que eu pedi, mas não tem problema. Então temos os comentários, eu vou aceitando cada um deles.

**[02:55]** E uma outra forma também, se você não quisesse fazer assim, você poderia selecionar, ctrl i e fazer um barra doc aqui. que eu vou parar pra ele não fazer mais nada. Então eu posso selecionar um trecho de código e fazer outras coisas, como consertar, fazer a revisão, que é aquilo mesmo que a gente tinha feito, e até gerar testes. E eu consigo consertar bugs também através disso. Aqui do lado ele vai mostrar as estrelinhas de forma mais enfática, ele pode me explicar o que está acontecendo, aí ele vai abrir o ChatView, Ele está vendo que o import está faltando o T e eu posso pedir para consertar. Imagina você tem um... não uma letra que eu... aí é a preguiça de... eu poderia colocar a letra e resolver, mas vamos supor que seja um bug um pouquinho mais complexo, vai acabar sendo um barra fixo E aí, pronto, está resolvido o problema. As smart actions estão presentes até na definição de uma mensagem de um commit. Muitas vezes é complexo você criar uma mensagem, tem muitos arquivos a serem comitados, então veja que tem o símbolo aqui do lado.

**[04:16]** que são as estrelinhas. Quando eu clicar, ele vai gerar a mensagem baseada nos arquivos que estão aqui. Então, ele está falando, estou removendo códigos redundantes e limpando formatação. Na verdade, eu tinha desfeito toda a implementação da questão do pagamento e só adicionei essa parte aqui de documentações. Enfim, nós poderíamos clicar várias vezes para ele... Agora ficou bem melhor. Atualizando a estrutura do código para manutenabilidade e clarificação. Mas nós podemos guiá-lo, como que ele vai fazer isso, através da pasta .vscode e settings.json. Eu vou explicar porque eu fiz dessa forma. Então tem a opção GitHub, Copilot, Chat, Commit Message Generation, Instructions. Eu posso passar um array de instruções como que ele deve, como é o formato desse commit. Então eu pedi pra ele usar a formatação do conventional commit, que sempre vai usar ali fix, short, é fit ou qualquer coisa assim eu poderia até até dar mais exemplos e pedir para sempre usar verbos imperativo então nós estamos fazendo a correção corrigindo Não colocando, às vezes, no passado, corrigido ou algo assim. Eu não estou aqui para discutir formatos, mas apenas coloquei algo que normalmente é feito nos projetos para dar mais clareza. Então, essa configuração vai guiar. E por que eu coloquei ela nesse arquivo? Porque, às vezes, você tem instruções específicas para aquele projeto. Então, quando você cria o settings.json no próprio projeto,

**[06:24]** Vale somente para esse projeto. Poderia colocar isso no settings global? Poderia, aí vai de acordo com a forma que você quer trabalhar. Nós temos essa mesma opção aqui, você pode editar o seu... settings global e colocar todas as instruções necessárias. Eu quero deixar como referência também a página de documentação do VS Code. Nós temos outras smart actions, por exemplo, essa aqui eu adoro, que é a parte de resolução de conflitos. Então, quando você pega ali, faz um rebase na sua máquina, está pegando uma pull request, aconteceu alguma coisa e resolver conflitos pode ser muito complexo, ele aparece, ele é a parte do Merge Editor, mas ele permite que você clique e aí ele vai abrir no Chat View a parte só cuidando desses... do Merge, de resolver esses conflitos. Ele coloca ali a mensagem, mas já é algo específico pra isso, que ajuda bastante. Então, dê uma olhada aqui, porque conhecer essas Smart Actions faz com que você seja também mais produtivo com o Copilot.

---

← [Checkpoints](../m02-chats/fc20-m02-a05-checkpoints.md)
