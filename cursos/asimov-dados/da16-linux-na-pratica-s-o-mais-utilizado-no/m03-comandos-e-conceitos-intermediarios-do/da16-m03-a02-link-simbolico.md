---
tipo: aula
curso: "Analista de Dados"
disciplina: "Linux na Prática: S.O. mais Utilizado no Mercado"
modulo: "Comandos e Conceitos Intermediários do Linux"
aula: 2
titulo: "Link Simbólico"
duracao: "07:13"
status: transcrita
conteudo_id: 64642
video_id: "3f44bc0f-ed1d-45cd-b9d3-024b9a842fe3"
temas: []
---

# Link Simbólico

[Analista de Dados](../../00-analista-de-dados.md) › [Linux na Prática: S.O. mais Utilizado no Mercado](../da16-linux-na-pratica-s-o-mais-utilizado-no.md) › [Comandos e Conceitos Intermediários do Linux](da16-m03-comandos-e-conceitos-intermediarios-do.md)

← [Permissões de Arquivos: Usuário e Grupos](../m03-comandos-e-conceitos-intermediarios-do/da16-m03-a01-permissoes-de-arquivos-usuario-e-grupos.md) · [Comando SUDO](../m03-comandos-e-conceitos-intermediarios-do/da16-m03-a03-comando-sudo.md) →

Material: <https://drive.google.com/file/d/1j1cRAANKIgCWvW2KLccGKiALSt9AgAYG/view?usp=sharing>

## Transcrição

**[00:00]** Olá, muito bem-vindos novamente a nossa aula sobre Linux e agora eu vou falar sobre links simbólicos ou symlinks. Na aula que a gente falou de permissão de arquivos com aquela história da poder ler, escrever ou executar, que era dividida em dono, do arquivo, grupo, do arquivo e outras pessoas. Você lembra que quando a gente faz o ls-l aqui no terminal do Linux, aparece as vezes essa letra D no começo ou o traço. Então o traço significa arquivo e a letra D significa diretório. Mas tem outros caracteres que podem aparecer aqui. Se eu não me engano o L que é de link simbólico, C que é de character, S de socket, P de pipe e B de block. Mas o que é mais importante pra gente é arquivo, que é traço e diretório, que é o D. Mas tem mais um que é bem importante, que vai aparecer em vários lugares e principalmente quando você for fazer configuração de softwares mais avançadas, você vai precisar, que é o link simbólico. Então o link simbólico aparece uma letra L aqui no começo. Então pra que esse link simbólico existe primeiro? Ele existe para criar atalhos, pode ser atalho de pasta ou atalho de arquivo, tanto faz.

**[01:27]** Então por exemplo, se eu tenho esse novo arquivo bem aqui e esse novo arquivo é um arquivo propriamente dito, eu posso criar um link simbólico com o comando ln-s, eu boto o nome do arquivo e o nome do atalho, vou chamar de atalho-arquivo.txt. Bom, foi criado. Se eu fizer a listagem, você vai perceber que aparece um "-L", em referência a esse arquivo, que na verdade é um link simbólico e o ls ainda dá uma setinha dizendo a que arquivo ele se liga. O link simbólico não duplica arquivos, ele simplesmente faz uma referência ao arquivo. No caso, atalho-arquivo.txt está fazendo uma referência, um atalho ao novo arquivo.txt. E o que isso significa? Significa que se eu for aqui no gerenciador de arquivos, por exemplo, eu vou ver aqui o conteúdo do novo arquivo, com o editor de textos, não tem nada, né? Eu vou colocar 3Ks, não, alguns Ks, como se fosse uma risada, e eu vou fechar. Então eu vou abrir de novo para verificar se está tudo ok, beleza.

**[02:36]** Aí agora eu vou fazer o seguinte, eu vou tentar editar o atalho e ele está com o mesmo conteúdo. Então se fossem dois arquivos diferentes e eu botasse agora um monte de Ms e salvasse, somente o atalho e o arquivo seriam modificados, né? Se fossem dois arquivos separados, mas não são dois arquivos separados. Vamos olhar agora no novo, é o mesmo arquivo na verdade. Então são referências para o mesmo arquivo. Então, onde que isso é utilizado na prática? Onde que esses atalhos são utilizados na prática? Por exemplo, no começo, lá quando era o sistema Unix e na transição para o Linux, que o Linux é meio que inspirado nos sistemas Unix, os programas eram salvos na pasta bin, barra bin, programas para usuários comuns e os programas para super usuário, quer dizer, o administrador do sistema, era na pasta barra sbin. Então, bin, usuário comum, sbin, administrador. Então programas separados de acordo com o propósito, propósito geral para todos os usuários ou então específico para a configuração do sistema. Agora, houve ao longo do tempo uma mudança. Muitos programas de usuário passaram a ser colocados em barra usr barra bin e programas do administrador barra usr sbin, né? Barra usr barra sbin. Só que começou a ficar espalhado, né? Tinha certos programas de usuário que estavam em barra bin e outros programas em barra usr barra bin e certos programas do super usuário, do administrador, em barra sbin e barra usr barra sbin. Então, ficou espalhado. Então, o que é que eles pensaram? Não, vamos fazer

**[04:19]** o seguinte, vamos juntar todos esses arquivos dentro de barra usr em bin interno a usr e sbin interno a usr. Só que isso gera um problema, porque está há décadas assim, tá? Então você não pode simplesmente mover todos os programas para um lugar, porque às vezes os usuários escreveram seus próprios programas, seus próprios scripts que dependem de um local específico onde os programas do sistema estão. Então, qual foi a solução que eles fizeram? Se a gente fizer agora uma listagem do diretório barra, que é o raiz do sistema, você vai perceber que existem atalhos, ó. Um link simbólico onde o bin, ele é um link simbólico para o srbin. Então, a pasta bin não existe. O que existe é um link para o srbin. E a mesma coisa para a pasta sbin. Ela é um link para o sr barra sbin. Então, você agora pode colocar todos os programas de usuário dentro de um diretório e todos os programas de administrador dentro de outro diretório. E para os diretórios antigos, onde se esperava esses programas também, que eram divididos, você faz somente um link simbólico. E agora todos os programas que esperam, por exemplo, que dentro de bin barra tenha o barra bash, o nosso bash, ele fica aqui, ó. Barra bin, barra bash. Só que na verdade ele não está aqui, porque isso aqui foi um link simbólico. Ele não está aqui dentro de barra bin, porque a gente viu que o barra bin, ele é simplesmente um link simbólico. Onde é que ele está na

**[06:02]** verdade o bash? Ele está em barra osr, barra bin, barra bash. Ele está bem aí na verdade. Então, o local esperado dele normalmente é barra bin, barra bash. Mas aí, como tem essa história do link simbólico, ele está meio que nos dois lugares, mas na verdade está em um lugar só, que é dentro de barra osr e barra bin. Então, essa é a vantagem do link simbólico. Eu acabei criando uma compatibilidade retroativa somente usando atalhos. E isso vai acontecer várias vezes em configurações que você for fazer no seu Linux. Mas as configurações mais avançadas, quando você for instalar programas que precisam que outro comando, ou outro programa, ou outro arquivo esteja em um local específico e você não quer duplicar o arquivo. Você não quer que o arquivo exista em dois lugares.

**[06:57]** Principalmente se for um arquivo de configuração, por exemplo, aí você tem que editar em dois lugares. Não é uma boa. Então, você faz o que? Faz um atalho. Então, a gente fica por aí na nossa aula, onde você aprendeu o que é o link simbólico e para que ele serve. Então, até a próxima aula.

---

← [Permissões de Arquivos: Usuário e Grupos](../m03-comandos-e-conceitos-intermediarios-do/da16-m03-a01-permissoes-de-arquivos-usuario-e-grupos.md) · [Comando SUDO](../m03-comandos-e-conceitos-intermediarios-do/da16-m03-a03-comando-sudo.md) →
