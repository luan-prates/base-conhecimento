---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Github Copilot"
modulo: "Introdução"
aula: 3
titulo: "As configurações do Github Copilot"
duracao: "07:22"
status: transcrita
conteudo_id: 17488
video_id: "7782da1d-9de1-438a-bc4c-9117c9acf00f"
temas: []
---

# As configurações do Github Copilot

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Github Copilot](../fc20-nivelamento-github-copilot.md) › [Introdução](fc20-m01-introducao.md)

← [Instalação e primeiro contato com Github Copilot](../m01-introducao/fc20-m01-a02-instalacao-e-primeiro-contato-com-github-copilot.md) · [Inline Suggestions, NES e Geração via Comentários](../m02-chats/fc20-m02-a01-inline-suggestions-nes-e-geracao-via-comentarios.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos ver as configurações do GitHub Copilot no VSCode. E também eu vou te mostrar uma configuração básica que você deve ter no seu VSCode para começar a extrair o melhor dessa ferramenta. Podemos ver as configurações do GitHub Copilot através da busca de settings de duas formas. Primeiro eu vou digitar copilot, ele vai mostrar do lado esquerdo muitas opções encontradas através das configurações. Algumas delas não são relevantes como essas que estão aqui no comumente usado e também no editor de texto. Aqui do lado ele não mostra nada relevante que você tenha que fazer nenhuma modificação. Em Terminal não temos nada relevante. Notebook, a não ser que você use a opção, mas também não é nada relevante. E aqui em Chat é a primeira opção relevante. Temos como desabilitar as opções de IA, unificar as duas extensões, isso aqui já foi feito na aula anterior, e usar o novo recurso de Skills.

**[01:06]** Veja que existe a tag experimental em duas dessas configurações e em mais muitas outras, porque o GitHub Compiler já é desenvolvido diariamente. Em versão instável da extensão que você pode habilitar no VS Code, Às vezes, todos os dias, mais de uma vez no dia, vamos ter versões. Então, isso está sendo desenvolvido incessantemente. Vão ter várias dessas configurações experimentais, e elas podem trazer um comportamento inesperado para o VSCode, ou podem funcionar normalmente. É totalmente instável. Eu tenho muitas dessas configurações experimentais ativas, e elas funcionam muito bem.

**[01:55]** Aqui em GitHub Copilot, que é onde aparece as 66 opções, onde nós vamos encontrar a maioria das opções. Veja que eu tenho várias. Eu vou deixar, no final do curso, as minhas configurações para que você possa fazer as mesmas configurações do seu VS Code e desabilitar ou deixar habilitado conforme for do seu interesse. Ele vai mostrar também no GitHub pull request, que é uma extensão que eu tenho, algumas configurações em relação ao copilot. Então, esse copilot mostra apenas algumas, porque se digitarmos chat, veja que aparecem várias. Aqui em acessibilidade, que é onde ele vai começar a mostrar, tem uma que é Eu considero muito importante, aí você decide habilitar ou não. Quando ele editar arquivos, você está ali no modo de edição ou no modo agente, ele vai abrir esses arquivos editados. Eu gosto disso, porque eu já vejo tudo que ele está editando, vou aprovando.

**[03:01]** as mudanças que são feitas. Então ele mostra muito mais coisas. Na parte de terminal não temos nada relevante. Notebook eu já tinha passado. E agora em Features Chat, veja que tem 77 opções. Então vale a pena que você veja com calma. Pode ser que as vezes configurações simples como fonte de letra e outras coisas mudem a sua experiência ao trabalhar com essa funcionalidade. Temos 58 agora na extensão do Copilot, duas no Pull Requests e até uma outra que não tem nada a ver Eu faço isso sempre, eventualmente eu verifico novas opções, leio, busco na documentação habilito, testo e vejo se faz sentido. Portanto, recomendo que você olhe eventualmente, porque novas opções que podem te ajudar muito, podem estar disponíveis. Então, ative, faça o seu teste, se caso não funcionar, desabilite. É assim que nós devemos lidar com essas configurações. Aqui estão as configurações básicas para você iniciar bem com GitHub Copilot. Essas configurações podem ser aplicadas na interface gráfica dos settings ou como um JSON, habilitando a opção aqui no cantinho da tela. A primeira configuração recomendada é o GitHubCopilot.enable.

**[04:32]** que você pode habilitar quais arquivos ele está permitido fazer o InlineSuggestion. Então se eu colocar aqui test e dar um Enter, tá vendo que ele faz um GhostText? Se eu colocar um Tab, ele vai e preenche. Então, o que estiver como True, ele vai fazer. O que estiver como False, não vai fazer. Então eu tenho todos os arquivos mais o markdown e o plaintext falso. Essa é a minha configuração. Você pode fazer de acordo com o seu contexto. Você pode colocar essa listinha que está disponível exatamente aqui. Esse line suggestions até abrindo com o open settings como ele mostrou Aqui na dica, ele já mostra esse JSON e você vai colocando conforme você quer. O GitHub Compiled Chat Code Research Enabled permite que o modo agente, que é esse modo que está presente aqui, possa fazer uma busca no código de acordo com o seu prompt, uma vez que você coloque o code base. Então, ele vai forçar a busca do código fonte no projeto.

**[05:45]** Em chatTipsEnabled serve para que, eventualmente, ele mostre dicas de uso do Copilot e isso é interessante para que você continue melhorando a sua experiência. Em chatDetectParticipant.Enabled, uma vez que você possa ter vários participantes, que é um assunto que nós vamos ver aqui nesse curso, eu posso ter o arroba VS Code, o arroba workspace e vários outros, ele vai mostrar qual é o participante do chat no histórico da conversa e serve para que você entenda o que foi usado na hora de digitar essas instruções.

**[06:31]** em chat edit requests nós podemos voltar a um estado anterior veja esse ícone que está sendo mostrado aqui quando eu passo o mouse ele me permite fazer a edição e refazer novamente o prompt para enviar o comando então isso permite com que você às vezes cancele ou conserte algo que você viu que não vai dar certo, não precisa esperar a conclusão da resposta da IA. Então, existem algumas opções, eu gosto da Over, que é quando você passa o mouse, ele te dá a opção de clicar ou não para fazer o Edit Request. Então, com essas opções, você já tem um ambiente básico para extrair o melhor do GitHub Copilot.

---

← [Instalação e primeiro contato com Github Copilot](../m01-introducao/fc20-m01-a02-instalacao-e-primeiro-contato-com-github-copilot.md) · [Inline Suggestions, NES e Geração via Comentários](../m02-chats/fc20-m02-a01-inline-suggestions-nes-e-geracao-via-comentarios.md) →
