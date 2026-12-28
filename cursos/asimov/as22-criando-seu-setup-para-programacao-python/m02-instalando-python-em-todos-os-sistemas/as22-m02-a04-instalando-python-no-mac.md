---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Criando seu Setup para Programação Python"
modulo: "Instalando Python em todos os sistemas operacionais"
aula: 4
titulo: "Instalando Python no Mac"
duracao: "07:08"
status: transcrita
conteudo_id: 1022
video_id: "36af4d07-65b6-4b5e-b51c-92e8e7a38e24"
temas: []
---

# Instalando Python no Mac

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Criando seu Setup para Programação Python](../as22-criando-seu-setup-para-programacao-python.md) › [Instalando Python em todos os sistemas operacionais](as22-m02-instalando-python-em-todos-os-sistemas.md)

← [O terminal do Mac](../m02-instalando-python-em-todos-os-sistemas/as22-m02-a03-o-terminal-do-mac.md) · [O terminal do Linux](../m02-instalando-python-em-todos-os-sistemas/as22-m02-a05-o-terminal-do-linux.md) →

Material: <https://drive.google.com/file/d/150By-AOXCjjxADwz7vYTFq3OQxC7JBNc/view?usp=sharing>

## Transcrição

**[00:00]** Beleza galera, então vamos ver agora como é que a gente vai instalar Python no Mac usando o instalador oficial. Eu abri aqui o Safari, eu vou buscar então para o Python, na verdade ele já sugere até aqui assim python.org, vou entrar aqui no site. Mais uma vez, na aba de download já vai detectar aqui que eu estou usando o Mac, vai solicitar, vai dar a ideia de baixar o Python 3.12 clicando no botão. Vou clicar aqui assim, permitir o download, ele vai começar a ser baixado e depois é só executar da mesma forma como a gente fez no Windows. Então está aqui o instalador, nesse caso é que a gente não precisa clicar em nenhum dos botõezinhos, porque ele já vai instalar num lugar que vai estar dentro do path, então o Mac já meio que toma conta disso para a gente. A única diferença é que ele até avisa que aqui tem um script que chama install certificates, que ele sugere instalar para instalar uma questão de certificados de SSL.

**[00:48]** Isso daqui é mais para quem for usar o Python para fazer algum tipo de conexão com a internet. Precisa ter isso instalado, senão vai dar erro no Mac e isso precisa ser feito manualmente. Mas vamos continuar aqui com a instalação, vou dar continuar. Basicamente é só ir aceitando todas as telas, não tem nenhum mistério. Beleza pessoal, a instalação foi concluída. Ele está falando aqui mais uma vez, lembrando para rodar aquele script de install certificates. Ele até já abre, o Python na hora de instalar abre a pastinha onde está instalado o aplicativo e pede para a gente instalar. Está aqui o script desse install certificates. Mas só para quem não conhece, vou fechar aqui essa pasta, vou abrir aqui de novo no Finder. E se eu entrar aqui na parte de aplicativos, vai ter todos os aplicativos que estão instalados. Vocês vão encontrar ali pelo meio o Python 3.12.

**[01:34]** Vocês entram aqui e está aqui dentro o script para rodar. Então vou só finalizar aqui o instalador em si, vou até mover para o lixo, ele sugere aqui assim. E vou rodar esse install certificates. É só dar dois cliques, ele vai rodar tudo automaticamente aqui no terminal, vai baixar o que precisa. O processo concluído, é bastante rápido. Vou dar Enter aqui para finalizar. Mentira, não dá para dar Enter, eu vou só fechar aqui a janela mesmo. E agora então para a gente verificar a instalação, vou voltar lá para o terminal, pegar aqui o programa. E agora na hora que eu rodo Python apenas, vocês vão ver que está vinculado ainda com o Python 2.7. Então nesse caso o comando que eu vou querer dar é Python 3. Então é importante frisar isso daqui. Quando eu escrevo Python 3, aparece agora o Python 3.12 que foi o que a gente instalou.

**[02:21]** Não aparece nenhum aviso desses daqui do Mac dizendo para não mexer na instalação. Então tudo certo, a gente consegue mais uma vez usar qualquer comando que a gente quer dar aqui. Olá mundo, vai exibir, 3 mais 2 vai fazer a conta e Exit para sair. No caso de Mac Linux também tem o atalho Ctrl D, que geralmente é o comando para cancelar ou para sair. Inclusive no próprio terminal aqui se eu apertar Ctrl D, ele também vai fechar, vai terminar o terminal. Então é uma forma que vocês têm também de já usar alguns atalhos que são mais utilizados para quem trabalha com isso. Como eu comentei anteriormente, a gente pode usar o witch aqui para checar onde está a instalação de Python. Witch Python 3 no caso. Então dá para ver que é assim que ficou lá dentro de uma pasta das libraries. Então esse é o local que está instalado.

**[03:06]** E da mesma forma a gente tem o pip3, que vai ser o comando que a gente vai utilizar para instalar as bibliotecas que a gente quer instalar aqui no Python. Então da mesma forma que a gente já fez antes, agora vou usar pip3 install pandas, por exemplo, para instalar a biblioteca pandas dentro dessa minha versão de Python. Vou dar Enter aqui. Vocês vão ver que ele vai baixar e vai começar a instalar a biblioteca. Download foi feito. Pessoal, baixei aqui sim bastante coisas. E agora se eu entrar novamente em Python 3 e der agora Import pandas, a gente vai ver que ele não vai dar nenhum erro. Terminou já aqui. Eu posso agora exibir pandas.version para checar a versão do pandas e ver que ele conseguiu importar sem nenhum erro. Vamos ainda ver como é que a gente pode rodar um script de Python.

**[03:53]** Tem um detalhe no Mac que por padrão ele não tem nenhum editor de texto. Ele tem, por exemplo, um aplicativo aqui, Notas, só que esse aplicativo aqui já salva os textos sempre como sendo um texto formatado. Então vai ter tamanho, vai ter cores, vai ter coisas do tipo. Não é um arquivo de texto bruto, portanto a gente não consegue usar ele para editar esse tipo de arquivo. Mas o que já vem instalado aqui é um editor de texto através do terminal. Pode parecer uma ideia um pouco confusa, mas eu quero mostrar aqui para vocês, até para vocês terem ideia de que isso existe e como é que a gente trabalha com isso. Então eu vou entrar aqui no desktop com cd desktop. E agora o que eu vou fazer é usar o comando nano, porque nano é o nome desse editor de texto no terminal. Vou usar nano e usar aqui meu script.py.

**[04:40]** Então ele vai começar um script novo chamado meu script.py e vai ser do zero porque esse arquivo ainda não existe. No momento que eu dou enter, ele vai mudar para uma outra tela aqui no mesmo terminal. E aqui dentro é como se fosse a tela de um editor de texto qualquer com um bloco de notas do Windows. Então eu posso escrever o que quiser aqui e vai funcionar como se fosse um editor de texto propriamente dito. Claro, o que é interessante de eu botar aqui dentro vai ser comandos de Python, afinal é um script de Python que eu estou tentando escrever aqui. Então eu posso botar um como print holamundo. E eu vou botar mais uma linha só para a gente ver mais uma coisa acontecendo. Este é o script de Python. Feito isso, como é que eu saio dessa tela aqui e volto para a tela anterior? Aqui embaixo aparecem alguns comandos que a gente pode utilizar nesse editor de texto do terminal.

**[05:29]** O principal deles que a gente vai querer usar agora é esse exit. Essas tetinhas para cima é que assim representa control. Então se eu apertar ctrl x, eu vou sair do editor de texto. E aí ele está perguntando aqui, quer salvar o arquivo? Se eu botar no, então eu vou destruir todas as mudanças que eu fiz. Ele não vai escrever nada, mas o que eu quero botar é yes. Então eu vou aqui apertar y, ele sugere aqui qual é o nome do arquivo que eu quero escrever. Ele já dá a sugestão do nome que eu dei antes. É esse aqui mesmo, vou dar enter. Dei enter, voltou agora aqui para fora, para o terminal que eu estava antes. Então sumiu aquela tela. Tudo está acontecendo na mesma tela, mas é como se eu tivesse saído do programa. E agora se eu der um ls aqui no desktop, a gente vai ver que aparece aqui, meu script.py. E aqui em cima também já apareceu o script de Python, meu script.py.

**[06:16]** Então como vocês podem imaginar, para executar esse script eu vou usar Python 3, meu script.py. E ele vai executar o código que estava ali dentro armazenado. Então esse é o passo a passo para a gente instalar Python dentro do Mac. É bastante parecido com o Windows, a gente usa o instalador padrão, mas é interessante já ter uma noção aqui mais do terminal do Mac, essa parte aí de editor de texto através do terminal. Vocês vão ver que vai ser muito mais parecido com o ambiente de Linux até, e tem bastante comandos, muitos comandos interessantes para quem quer usar o Mac para programar. Na próxima aula a gente vai começar a falar então do terminal de Linux e da instalação de Python em Linux. Provavelmente a instalação mais complexa dessas três que a gente vai aprender aqui no curso, mas também é uma coisa que quem está usando Linux ou quem usa Linux, provavelmente está mais acostumado com alguns comandos, não tem muito medo de usar comandos no terminal, e é isso que a gente vai abordar na próxima aula.

**[07:06]** Até lá!

---

← [O terminal do Mac](../m02-instalando-python-em-todos-os-sistemas/as22-m02-a03-o-terminal-do-mac.md) · [O terminal do Linux](../m02-instalando-python-em-todos-os-sistemas/as22-m02-a05-o-terminal-do-linux.md) →
