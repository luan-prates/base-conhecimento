---
tipo: aula
curso: "Analista de Dados"
disciplina: "Linux na Prática: S.O. mais Utilizado no Mercado"
modulo: "Introdução ao Shell do Linux"
aula: 2
titulo: "Caminhos Relativos e Absolutos"
duracao: "08:17"
status: transcrita
conteudo_id: 64639
video_id: "96c0d4e6-f413-481d-b80c-d66ac776bee5"
temas: []
---

# Caminhos Relativos e Absolutos

[Analista de Dados](../../00-analista-de-dados.md) › [Linux na Prática: S.O. mais Utilizado no Mercado](../da16-linux-na-pratica-s-o-mais-utilizado-no.md) › [Introdução ao Shell do Linux](da16-m02-introducao-ao-shell-do-linux.md)

← [Introdução ao Shell](../m02-introducao-ao-shell-do-linux/da16-m02-a01-introducao-ao-shell.md) · [Criando e Deletando Arquivos e Diretórios pelo Shell](../m02-introducao-ao-shell-do-linux/da16-m02-a03-criando-e-deletando-arquivos-e-diretorios-pelo.md) →

Material: <https://drive.google.com/file/d/1j1cRAANKIgCWvW2KLccGKiALSt9AgAYG/view?usp=sharing>

## Transcrição

**[00:00]** Olá, bem-vindos novamente ao nosso curso de Linux. Comprometido, vamos ver a parte de caminho relativo e caminho absoluto. A gente meio que já usou caminho absoluto e usou caminho relativo na aula passada, só que eu não falei o que era. Então, todo caminho absoluto aqui no Linux, no shell, começa com barra. Então, por exemplo, se eu for listar todos os arquivos do diretor raiz, são esses aqui. Eu vou aqui pela interface gráfica e clicar em raiz. Você vai ver que é a mesma coisa, só que aqui eu estou botando os escondidos. Então, deixa eu tirar aqui os escondidos, ocultos, pronto. Vai ficar a mesma coisa, o mesmo conteúdo. Então, quando começa com barra, é absoluto.

**[00:47]** Então, por exemplo, ls barra home, eu tenho uma parte de Daniel. Então, vamos aqui em home, eu tenho uma parte de Daniel, está tudo ok. Mas tem um relativo, como é que seria o relativo? Por exemplo, em que pasta eu estou agora? Eu estou na pasta barra home barra Daniel. Então, o caminho absoluto para a minha pasta é barra home barra Daniel, certo? Mas como eu estou na pasta barra home barra Daniel, eu posso ir para a pasta home sem fazer assim, cd barra home. Isso aqui eu estou fazendo o caminho absoluto. Então, eu vou para home e estou vendo a pasta Daniel.

**[01:32]** Vou voltar de novo para barra home barra Daniel. Agora, eu quero saber, eu estou em barra home barra Daniel, a minha pasta. Como é que eu faço para ir para a pasta home? Eu vou usar um caminho relativo, o caminho relativo é ponto, ponto. Ou seja, eu estou usando uma referência a um diretório acima. Então, ponto, ponto, você pode botar ponto, ponto, barra ou ponto, ponto, é a mesma coisa. E você acabou indo para home. E como é que seria se eu estivesse em barra home barra Daniel? Eu ir para o diretório barra, o raiz, sem fazer cd barra. Ou seja, sem um caminho que comece com barra, que seria um caminho direto. Como é que eu faria usando o relativo?

**[02:17]** Bom, se eu estou em barra home barra Daniel, se eu fizer cd ponto, ponto, eu vou para barra home, que é o diretório acima. Então, se eu fizesse cd ponto, ponto duas vezes, daria em barra. Só que eu posso fazer em um comando só, eu boto ponto, ponto, barra, ponto, ponto. Ou seja, eu estou dizendo o diretório acima e outro diretório acima. E quando eu observo, eu estou no barra, quer ver, pwd, estou em barra. E dá para fazer algumas coisas bem diferentes, por exemplo, eu posso misturar caminho absoluto com caminho relativo. Como, por exemplo, cd barra, eu estou no diretório barra, cd barra home, barra Daniel, barra documentos.

**[03:05]** Então, eu espero, usando isso daí, eu espero ir direto para o diretório documentos. Mas se eu fizer assim, ponto, ponto, imagens, por que eu fui parar no diretório imagens? Por que eu fiz isso? Por que eu fui parar direto no imagens se tinha documentos no meio do caminho? O que eu estou dizendo é o seguinte, misturando caminho absoluto com relativo. Barra home, barra Daniel, barra documentos é o caminho absoluto para a pasta documentos. Aí eu misturo com caminho relativo, que é dois pontos. Dois pontos significa uma pasta acima. Se eu estou na pasta documentos, uma pasta acima é a pasta Daniel. Então, até aqui significa pasta Daniel. E depois, dentro da pasta Daniel, tem a pasta imagens. Então, entrei na pasta imagens.

**[03:52]** Então, se eu tivesse feito simplesmente cd barra home, barra Daniel, barra documentos, ponto, ponto, eu iria para a pasta Daniel. Está aqui, tio ou barra home Daniel. Como eu fiz com barra imagens, ele acabou indo para imagens. Por exemplo, se eu fizer, deixa eu ver alguma coisa que tem na pasta Daniel. Vamos ver aqui imagens e imagens não, vamos pegar outro, vamos pegar aqui documentos. Eu vou criar uma pasta aqui, pasta, deixa eu ver, documentos, deixa eu ver, pessoais, pessoais. Então, se eu fizer algo assim, tipo barra home, Daniel, documentos, dois pontos, dois pontos.

**[04:38]** Então, a gente já sabe que é acima de documentos, então estou em home. Eu posso botar documentos novamente e pessoais. E ele vai bater lá na pasta documentos, pessoais. É claro que isso aqui é redundante, porque eu coloquei isso até aqui para chegar na pasta Daniel, sendo que eu já tinha colocado a pasta documentos. Era melhor ter feito assim. E direto, tá? Mas você pode misturar, então, você pode misturar caminhos absolutos e caminhos relativos, com tranquilidade. Lembrando que o absoluto, ele sempre começa com barra. Outra coisa interessante, vamos voltar aqui para a pasta do usuário Daniel.

**[05:25]** Lembra que tio representa a pasta barra home, barra Daniel. Eu quero mudar para a pasta documentos. Quando eu faço assim, cd documentos, ele entra, ok, na pasta documentos. Eu vou voltar para a pasta home. Mas esse caminho não é um caminho absoluto, ele é um caminho relativo. O caminho relativo, ele começa com ponto ou ponto, ponto. Lembra-se que ponto é o diretório atual. Então por que esse aqui não começa com ponto? É porque é implícito. Quando você bota ponto, barra, você está dizendo, olha, a partir do diretório atual, entre no diretório documentos. Como o diretório atual, eu sei que é Daniel, tem uma pasta documentos dentro da pasta Daniel. Então, tranquilamente eu vou conseguir entrar. Então aqui é como se fosse esse ponto, eu substituir por a pasta atual, que é barra home, barra Daniel.

**[06:14]** É como se fosse esse caminho completo. Mas claro, relativo a essa pasta Daniel. Eu entro na pasta documentos. Só que você não precisa colocar esse ponto, ele funciona, mas você não precisa. Você viu que eu consegui fazer o CD documentos diretamente funcionou. Ah, uma outra dica. Você vê que eu estou voltando os documentos, os documentos, não, os comandos, e eles começam a aparecer. Eu estou usando as setas para cima e para baixo, tá? O interpretador best, ele guarda o histórico dos comandos, dos últimos comandos que você utilizou num arquivo específico. Vamos aqui na pasta Daniel, vamos exibir com o Ctrl H todos os arquivos. E esse arquivo best history mostra os últimos comandos digitados por você em algum momento.

**[07:00]** Esses comandos foi que eu ditei em algum momento. No caso, esses comandos aqui foram na última sessão que eu utilizei, fazendo alguns testes aqui na máquina virtual. Então, ele tem um histórico dos comandos, então você pode utilizar setas para voltar comandos, tá? Então, ficou claro nessa aula o que é o caminho absoluto, que sempre começa com barra. O caminho relativo, ou ele começa com o diretório atual, ponto, ou ele pode começar com o diretório acima, que é o ponto, ponto, né? Você pode misturar caminhos absolutos com relativos, tá? Então, é um semi-absoluto relativo, né? Mas, essa mistura às vezes é um pouco confusa, tá? Então, eu sugiro que você dê uma treinada nisso, tá? Porque não tem como em uma aula de 5 minutos, 10 minutos, você ver tudo que você precisa.

**[07:47]** Você tem que parar aqui no Shell e fazer os comandos, tá? E não se preocupe, porque esses comandos até agora que a gente utilizou não são destrutivos. Não tem perigo de você apagar qualquer coisa que você fizer aqui na máquina virtual, tá bom? Então, a gente fica assim nessa aula e na próxima aula eu vou começar a utilizar comandos aqui no Linux que criam arquivos, criam diretórios, destrói arquivos e destrói diretórios, tá? Então, são comandos mais avançados aqui do Linux, tá bom? Então, até a próxima aula.

---

← [Introdução ao Shell](../m02-introducao-ao-shell-do-linux/da16-m02-a01-introducao-ao-shell.md) · [Criando e Deletando Arquivos e Diretórios pelo Shell](../m02-introducao-ao-shell-do-linux/da16-m02-a03-criando-e-deletando-arquivos-e-diretorios-pelo.md) →
