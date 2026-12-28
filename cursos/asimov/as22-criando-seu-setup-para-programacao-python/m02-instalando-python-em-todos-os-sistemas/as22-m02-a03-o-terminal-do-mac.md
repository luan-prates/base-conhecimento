---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Criando seu Setup para Programação Python"
modulo: "Instalando Python em todos os sistemas operacionais"
aula: 3
titulo: "O terminal do Mac"
duracao: "05:36"
status: transcrita
conteudo_id: 1023
video_id: "79ade6ad-a34b-49b5-ab8d-8b4efd732520"
temas: []
---

# O terminal do Mac

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Criando seu Setup para Programação Python](../as22-criando-seu-setup-para-programacao-python.md) › [Instalando Python em todos os sistemas operacionais](as22-m02-instalando-python-em-todos-os-sistemas.md)

← [Instalando Python no Windows](../m02-instalando-python-em-todos-os-sistemas/as22-m02-a02-instalando-python-no-windows.md) · [Instalando Python no Mac](../m02-instalando-python-em-todos-os-sistemas/as22-m02-a04-instalando-python-no-mac.md) →

Material: <https://drive.google.com/file/d/150By-AOXCjjxADwz7vYTFq3OQxC7JBNc/view?usp=sharing>

## Transcrição

**[00:00]** Beleza, galera. Vamos agora aprender a fazer aqueles mesmos passos de instalação e de uso do terminal em Mac. A mesma coisa que a gente viu em Windows, a gente vai replicar agora em Mac. Então, o terminal do Mac já vem instalado por padrão. Se a gente vai aqui no Launchpad, com todos os aplicativos instalados, e a gente buscar aqui em cima por terminal, vocês devem encontrar. É um terminal que abre assim, com um estilo branco e escrito preto. E basicamente tem a mesma função que o CMD no Windows, mas como a gente comentou antes dos comandos, as vezes são um pouquinho diferentes entre Windows e Mac e Linux, porque eles têm aquela distinção entre o Windows ter sido baseado no MS-DOS e tanto o Mac quanto o Linux serem baseados no UNIX. Então, o comando para listar o conteúdo de uma pasta, por exemplo, não é dir, é ls. ls de listar. Se eu der ls, eu vou ver que assim as pastas estão sendo exibidas.

**[00:49]** Então, ele lista dessa forma aqui, mas tem algumas formas de a gente controlar isso. Se eu passar ls, espaço, tracinho L, isso daqui assim é uma flag, ela vai alterar o comportamento desse comando aqui. No caso, essa flag, tracinho L, ela vai listar como se fosse aquela mesma lista que a gente viu com o comando dir no Windows. Então, parece que assim agora cada uma das pastas listadas, uma embaixo da outra, fica um pouquinho mais organizada. E se a gente passar ainda ls, tracinho LA, a gente vê que aparecem umas entradas novas aqui assim, que são aquelas que começam com um ponto. Por que isso? Porque em sistema UNIX, Mac e Linux, os arquivos que começam com ponto, eles são considerados arquivos ocultos. Então, essa forma de criar um arquivo oculto, a gente começa no nome dele com ponto. Isso pode ser tanto pasta quanto um arquivo propriamente dito.

**[01:35]** E a flag A, ela faz com que todos os arquivos, inclusive os ocultos, apareçam no output do ls. Então, passando ls, tracinho LA, a gente vai listar todos eles um embaixo do outro e também exibir os arquivos e pastas que estão ocultas. Para trocar de pasta, a gente também usa cd, então esse comando é igual ao comando do Windows. Então, por exemplo, cd desktop, poderia entrar no desktop. Quando eu dou o comando ls aqui, a gente vê que não aparece nada, porque o desktop está vazio, não tem nenhum arquivo ali dentro do desktop, por isso não aparece nada. Se eu usar ls, tracinho LA, a mesma coisa que aparecia lá no Windows, vai aparecer aqui assim o ponto que seria a pasta atual, ponto, ponto que seria a pasta acima. E até, na verdade, tem um arquivo oculto aqui assim como é que já cria, ponto localize, que está no desktop, como é um arquivo oculto, ele não é exibido aqui assim nessa listagem.

**[02:24]** E uma diferença em relação ao Windows, de novo, são os caminhos, então os caminhos são escritos com barra para frente. Se eu quiser acessar a pasta da raiz do sistema, ao invés de ser a pasta C, ela simplesmente barra para frente, então aqui acento na raiz, que eu posso listar as pastas que tem. Tem uma pasta que chama de users, que são todos os arquivos de usuário, então eu posso dar cd users, aqui eu posso listar novamente, vou ver que tem a pasta juliano, e aqui é, digamos, a pasta do meu home. Cd juliano, ls, eu estou de volta para aquela pasta que eu estava inicialmente quando eu abri o terminal. E assim como em Windows, também existem variáveis de ambiente, aqui assim no Mac, e uma forma que a gente tem de exibir elas, ao invés de ter um menuzinho lá como a gente estava fazendo através do Windows, eu posso simplesmente usar echo, o echo vai mostrar uma variável ou algum valor que a gente botar no terminal, e a variável que eu quero mostrar vai ser cifrão path, tudo maiúsculo dessa forma.

**[03:18]** Esse path é que assim corresponde a essa variável que a gente quer observar, a variável de ambiente, dos caminhos onde ele busca pelos programas, e o cifrão é uma forma desse terminal entender que eu quero encontrar o valor dessa variável. Então na hora que eu dou esse comando aqui, ele mostra aqui uma listagem de pastas, então essas são as pastas do sistema onde todos os comandos do terminal são buscados, da mesma forma como aquela ideia que a gente tinha antes de encontrar o caminho que está o Explorer, encontrar o caminho que está o Python quando a gente instalar, essas são as pastas que vão ser procuradas. E a gente pode até confirmar isso com outro comando, se eu usar witch ls ele vai me retornar onde que o comando ls está armazenado, da mesma forma como o where no Windows, no caso de Unix é witch, então vai aparecer que o comando ls na verdade está na pasta barra bin, barra ls, e se a gente for ver aqui assim, a barra bin está dentro do path, por isso que o comando ls é encontrado na hora que eu digito aqui no terminal.

**[04:16]** Então a mesma ideia do path que vale para o Windows, vale aqui assim também no caso do Mac, e vai valer depois no caso do Linux também. E por fim, vamos tentar rodar Python aqui, se eu simplesmente escrever Python e der Enter, opa, escrevi errado, mas dando Python e apertando Enter, vocês vão ver que ele vai rodar, e na verdade eu estou rodando na versão 2.7, e aqui em cima já tem um aviso, warning, Python 2.7 não é recomendado. O que está escrito é que sim que essa versão é incluída no Mac para compatibilidade com alguns softwares mais antigos do próprio Mac, mas que não é para usar e não é para encostar nessa instalação aqui, eles já estão avisando isso de antemão, na verdade a versão 2 do Python já foi descontinuada lá em 2020, portanto é realmente não aconselhável usar essa instalação, ela vem aqui assim por padrão mesmo, até dependendo da versão do Mac eu imagino que as mais atuais nem venham mais com Python 2, então eu vou sair aqui com Exit, e se eu tentar usar Python 3, vocês vão ver que o Mac vai sugerir que uma instalação de ferramentas de linha de comando para desenvolvedores é mais ou menos uma ideia parecida com o que tinha no Windows, onde eles tentam direcionar para que você use o ecossistema deles para instalar Python e etc, até uma solução viável caso queiram seguir por aí, mas eu vou mostrar para vocês como é que a gente instala novamente usando o instalador oficial lá do python.org, e esse vai ser o conteúdo da próxima aula, até lá.

---

← [Instalando Python no Windows](../m02-instalando-python-em-todos-os-sistemas/as22-m02-a02-instalando-python-no-windows.md) · [Instalando Python no Mac](../m02-instalando-python-em-todos-os-sistemas/as22-m02-a04-instalando-python-no-mac.md) →
