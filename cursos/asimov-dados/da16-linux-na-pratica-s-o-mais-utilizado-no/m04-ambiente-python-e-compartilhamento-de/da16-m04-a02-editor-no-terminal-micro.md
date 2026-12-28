---
tipo: aula
curso: "Analista de Dados"
disciplina: "Linux na Prática: S.O. mais Utilizado no Mercado"
modulo: "Ambiente Python e Compartilhamento de Arquivos"
aula: 2
titulo: "Editor no Terminal – Micro"
duracao: "06:47"
status: transcrita
conteudo_id: 64653
video_id: "80a6ec77-715b-4602-af1c-dd0043274196"
temas: []
---

# Editor no Terminal – Micro

[Analista de Dados](../../00-analista-de-dados.md) › [Linux na Prática: S.O. mais Utilizado no Mercado](../da16-linux-na-pratica-s-o-mais-utilizado-no.md) › [Ambiente Python e Compartilhamento de Arquivos](da16-m04-ambiente-python-e-compartilhamento-de.md)

← [Instalação do Python e VScode](../m04-ambiente-python-e-compartilhamento-de/da16-m04-a01-instalacao-do-python-e-vscode.md) · [Instalação de Adicionais de Convidado do VirtualBOX](../m04-ambiente-python-e-compartilhamento-de/da16-m04-a03-instalacao-de-adicionais-de-convidado-do.md) →

Material: <https://drive.google.com/file/d/1j1cRAANKIgCWvW2KLccGKiALSt9AgAYG/view?usp=sharing>

## Transcrição

**[00:00]** Olá, muito bem-vindos novamente ao nosso curso de Linux e agora vamos ver como utilizar um editor de terminal. Por que um editor de terminal é importante? Ele é importante porque você, quando colocar algo em produção, muito provavelmente na nuvem, você vai ter acesso somente a um editor de terminal. Então, você precisa ter alguma proficiência nesse tipo de editor. Existem diversos editores, eu vou apresentar um para vocês que ele é simples de usar e principalmente para quem vem do Windows, porque os atalhos dele, pelo menos os principais atalhos dele, são os mesmos atalhos que você encontra no bloco de notas. Então, para instalá-lo, vamos aqui no terminal, colocar aqui permissão de administrador, apt, install e o editor micro, ou micro, como queira chamar.

**[00:46]** Às vezes eu chamo micro, às vezes chamo micro, eu mesmo me enrolo. Então, é bem simples a instalação dele, não demora nada, é bem rapidinho. E aí, a gente está na pasta home, do usuário Daniel, e vamos começar editando um arquivo de teste. Então, para isso, eu boto o micro, o nome do arquivo, que chamar de teste.txt, ele é apresentado com essa tela simples, ele não tem muita coisa para se fazer. Então, eu vou ensinar só os atalhos principais para você, para que você consiga se virar no terminal com esse editor. Então, as coisas básicas como editar texto, você começa editando sem precisar de uma tecla especial. Então, por exemplo, vou colocar aqui, eu estou usando o Linux e o editor micro, ou micro.

**[01:35]** E para salvar isso daí, você simplesmente aperta ctrl s, e ele aparece aqui embaixo, saved, teste.txt. Para sair, ctrl q, ele sai. Vamos novamente ver o arquivo, realmente ele foi criado, editado. Os números que aparecem aqui na esquerda, eles não aparecem no arquivo final, somente o texto, esses números são para te guiar, saber em que linha você está, está certo? Ele também diz em qual coluna você está, bem aqui, linha, coluna. Então, quando avança nas colunas, na mesma linha, o primeiro número permanece, o número 1, porque eu estou na linha 1. Número 2, agora porque eu estou na linha 2, e coluna 1, que é o primeiro caractere da linha. Então, vou escrever mais alguma coisa, vou fazer isso, vou escrever mais alguma coisa.

**[02:25]** Aí salvar, vamos supor que eu quero desfazer, aí o que eu faço? Ctrl z, vou fazendo ctrl z, mas vou botar assim, mais algum texto, aí eu posso salvar. Então, eu tenho o desfazer, que é o ctrl z, e eu tenho o refazer, então, por exemplo, eu posso digitar uma palavra, vou botar aqui palavra mesmo, palavra, e aí eu faço o ctrl z, aí isso é o meu VRA, e faço o ctrl y, e ele volta ao que estava. Então, ctrl z é o desfazer, e ctrl y é o desfazer. Outras coisas interessantes, é que ele suporta o mouse, então você pode selecionar um texto, e você pode copiar com o ctrl c, aí apareceu aqui o copy selection, e pode colar com o ctrl v.

**[03:12]** Se você quiser recortar um texto, que é tirar o texto para ser colado em outro lugar, você faz com o ctrl x, e cola novamente com o ctrl v. Então, esses atalhos principais, que são provavelmente os únicos que você vai precisar para editar pequenos arquivos de texto, são os mesmos lá do bloco de notas do Windows. Então, eu acho o Micro, o editor muito versátil, simples de usar, e que para quem vem do Windows, não vai sentir nenhuma dificuldade. Vou salvar, com o ctrl s, e sair com o ctrl q, e meu arquivo foi criado. Para confirmar que o arquivo é o mesmo, vou aqui no gerenciador de arquivos, e abrir com o feeder pad, e está aqui o arquivo que eu tinha criado no editor de terminal. Então, o editor de terminal é bastante legal, porque se você aprender ele aqui na sua máquina virtual, em produção você pode usar também, basta instalá-lo lá no local que você vai colocar um serviço em nuvem, por exemplo.

**[04:10]** A última coisa que a gente precisa cobrir é que, na verdade, existem vários editores de terminal, e na verdade, vários editores de terminal e interface gráfica aqui no Linux. E, às vezes, você quer que o Micro, ele seja o editor padrão. Por que você quer isso? Por exemplo, se você usa o Git, e você vai fazer um commit, você precisa comentar o commit, que é editar um texto, sabe, antes de colocar no versionamento. Ele vai chamar o editor padrão, para poder fazer a edição. Então, era melhor que fosse um editor que você conhece. Então, para selecionar o editor, você ganha primeiro as permissões de usuário, com o sudo iupdate-alternatives-config-editor. O que esse comando faz? Ele pergunta para a distribuição Linux quais são as alternativas de editores que existem, que ela conhece, que estão instaladas no caso, e aí você vai selecionar o qual você quer.

**[05:05]** Então, ele apareceu aqui, com asterisco, tem o tal de Nano. Esse é o editor padrão do Umbutu, acredito que do Debian também. O Nano é um ótimo editor, não é um editor ruim, só que ele é muito parecido com o Micro, é muito parecido mesmo. Só que os atalhos dele são bem chatos, bem diferentes do bloco de notas. Então, eu prefiro o Micro, porque ele tem essa coisa de ser parecido com programas que a gente usa há muito tempo. Eu usei o Windows há algum tempo na minha vida, e eu usava bastante o bloco de notas. Então, querendo ou não, eu memorizei esses comandos, estão na minha cabeça há bastante tempo. Inclusive, o Office do Linux usa esses atalhos, Ctrl-S, Ctrl-X, Ctrl-C, Ctrl-V. Então, de certa forma, esses atalhos são o meu cotidiano também no Linux.

**[05:57]** Então, para selecionar o editor Micro, você vai botar aqui o número 4 na seleção. Pronto, aí ele já selecionou. Para confirmar, vamos repetir o comando e ele vai mostrar que está selecionado o editor Micro. Então, o editor Micro agora tem o editor padrão. Então, comandos que chamem o editor, agora eu vou chamar o editor Micro. Então, veja bem que existia a possibilidade de você botar o VSCode. No caso, aqui nessa máquina virtual, aqui nesse momento, eu estou com o VSCode instalado. Então, poderia. Só que o VSCode não é um editor de terminal. Então, se você tiver, por exemplo, uma máquina virtual na nuvem e você tiver acesso somente ao terminal nessa máquina virtual, não vai dar certo o VSCode.

**[06:42]** Então, é melhor que você tenha uma opção. Então, a gente fica aí com essa aula e até mais.

---

← [Instalação do Python e VScode](../m04-ambiente-python-e-compartilhamento-de/da16-m04-a01-instalacao-do-python-e-vscode.md) · [Instalação de Adicionais de Convidado do VirtualBOX](../m04-ambiente-python-e-compartilhamento-de/da16-m04-a03-instalacao-de-adicionais-de-convidado-do.md) →
