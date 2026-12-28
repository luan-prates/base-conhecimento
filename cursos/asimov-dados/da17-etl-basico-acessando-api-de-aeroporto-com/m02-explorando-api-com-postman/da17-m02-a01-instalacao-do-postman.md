---
tipo: aula
curso: "Analista de Dados"
disciplina: "ETL básico: acessando API de aeroporto com Python e Postman (projeto)"
modulo: "Explorando API com Postman"
aula: 1
titulo: "Instalação do Postman"
duracao: "07:32"
status: transcrita
conteudo_id: 63787
video_id: "703acf6e-c6c6-47d4-9ff3-544e37edf726"
temas: []
---

# Instalação do Postman

[Analista de Dados](../../00-analista-de-dados.md) › [ETL básico: acessando API de aeroporto com Python e Postman (projeto)](../da17-etl-basico-acessando-api-de-aeroporto-com.md) › [Explorando API com Postman](da17-m02-explorando-api-com-postman.md)

← [Explorando Documentação e Testando API](../m01-explorando-a-api-do-aeroporto-de/da17-m01-a04-explorando-documentacao-e-testando-api.md) · [Principais Conceitos do Postman](../m02-explorando-api-com-postman/da17-m02-a02-principais-conceitos-do-postman.md) →

Material: <https://drive.google.com/file/d/1vdcCv42q-pzq2yWdyehLqfu3ljxE0VYt/view?usp=sharing>

## Transcrição

**[00:00]** Olá, bem-vindos a mais uma aula do nosso projeto de ETL e como prometido na aula passada faremos a instalação do Postman. Essa instalação vai ser feita em dois sistemas operacionais, no Windows na versão 10 e no Linux. O sistema Linux, depois eu vou dar mais detalhes qual que eu escolhi. Antes da gente fazer a instalação, a gente tem que criar uma conta no Postman, então vamos fazer aqui rapidamente o processo de criação da conta. Então no site do postman.com você vai clicar aqui em sign up for free, ele sempre tem essa história de ficar te identificando se é humano ou não, é um pouco chato, mas vai se acostumando. Você coloca o seu e-mail, nome de usuário e passo o outro. Você também pode criar a conta usando o e-mail do Google. Só um detalhe aqui no nome do usuário, às vezes você pode colocar um nome de usuário muito genérico como aluno ou estudante ou algo do tipo.

**[00:53]** E esse nome já foi escolhido por alguém, então tem que ter um pouco de paciência para escolher um nome que ainda não tenha sido escolhido. Quando você colocar aqui verificar se é humano e criar a conta, você vai receber um e-mail, naquele e-mail que você passou ou no e-mail do Google que você escolheu. E nesse e-mail do Postman vai ter lá um código que você precisa retornar depois aqui a página e preencher o código, são se não me engano 6 dígitos. Então fazendo esse processo, a gente vai fazer o que agora? O download, então o download na página principal postman.com, como a gente está no Windows, vamos colocar aqui o símbolo do Windows e apertar aqui o Windows 64 bit.

**[01:39]** Eu já fiz o download, então ele já está aqui na minha parte de downloads, então vou dar um clique duplo e tentar ver a instalação ocorrendo. A coisa é meio que automática, não tem muito o que fazer. Só para não confundir a janela do Postman com a janela do navegador, porque é tudo branco, vou minimizar a janela do navegador. Aí ele pede para você criar uma conta, continuar com o Google, fazer sign in. Eu vou continuar por enquanto sem a conta, só para a gente abrir logo a janela do Postman. Aí nessa janela eu boto Open Lightweight API Client, aí você está com o Postman aberto, só que nesse momento você não tem conta, então todas as alterações que você fizer, quando você não está com a conta logada, todas as alterações vão ficar só na sua máquina, então é melhor que você faça o login.

**[02:33]** No caso aqui no Postman, você faz com o sign in que está na parte de cima, do lado do Create Account. Você também poderia criar a conta direto daqui, ele abre para possivelmente um navegador em algum momento. De novo essa história de identificar que você é humano, aí você aponta para o navegador que você tem instalado e ele vai fazer o login baseado nesse navegador. Verifica que é humano, aí eu vou pegar aqui meu nome de usuário e senha. Eu usei no caso o meu nome de usuário, mas você também pode colocar o e-mail que você criou a conta, ele vai reconhecer. Eu botei aqui para continuar conectado, verifiquei que era humano e vamos aqui para o sign in, que é fazer o login. Às vezes demora um pouco, está dependendo da máquina, aí eu vou pedir aqui para ele abrir o Postman, aí eu vou permitir acesso à internet ao Postman, o Windows está dando um alerta de segurança.

**[03:24]** Vou minimizar aqui o navegador, porque confunde muito com a janela do Postman, ele é todo branco, é difícil de você às vezes ver o limite, pelo menos no ângulo que eu estou aqui no monitor, então deixa só o Postman aberto. Bom, eu estou aqui com a conta, está aqui minha conta, a partir daqui a gente pode, todas as modificações que a gente fizer, a gente pode ter salvo na nuvem. Depois em outra aula a gente vai ter mais detalhes de como gerenciar o Postman, nessa aula de instalação, e agora nós vamos fazer o mesmo processo de instalação no Linux. Então novamente nós estamos no site do Postman.com, só que agora eu estou no sistema operacional Linux, vou minimizar aqui o navegador, você vai notar que as coisas estão um pouco diferentes do que tem no Windows.

**[04:12]** Esse sistema operacional Linux, tanto quanto o Windows, eles estão dentro de uma máquina virtual, cada um em uma máquina virtual diferente, porque eu gosto de fazer assim, porque eu posso fazer todas as modificações que eu quiser e não tem perigo de eu desconfigurar a minha máquina de uso diário. Então o Linux utilizado aqui é o Lubuntu, deixa eu ver se eu consigo escrever isso aqui para você. Então como é que se escreve? Lubuntu, ele é uma variação de outro sistema chamado Ubuntu, são sistemas Linux, então eu peguei esse Lubuntu porque ele é muito mais leve, então ele roda muito bem dentro de uma máquina virtual. Então novamente aqui no site, no site do Postman, você vai clicar agora no Pinguim, que é do Linux e fazer o download. No caso, muito provavelmente você tem uma máquina virtual Linux x64, não é ARM64, a 64 é mais incomum, é mais para servidores.

**[05:06]** Então vai clicar aqui e vai aparecer o download. Se eu não me engano já fiz o download, então aqui na parte de downloads eu já tenho o Postman, deixa eu só minimizar as coisas aqui do navegador. Você vai colocar o botão direito no gerenciador de arquivos e extrair aqui. É bem simples a instalação. Aí ele cria uma pasta de Postman, está terminando de descompactar e você pode entrar dentro dessa pasta e executar aqui Postman, mas eu vou querer fazer uma coisa um pouco diferente para organizar para você no dia a dia. Então você vai recortar isso aqui. Então bota aqui o botão direito do mouse, recortar, vai na pasta do usuário, no caso meu usuário é o Daniel, cola com o CTRL V. E aqui, em vez de você executar Postman diretamente, que a gente pode fazer, eu posso criar um lançador.

**[05:53]** Então aqui no desktop do Lumbuto eu boto o botão direito, criar lançador, aí eu vou botar aqui o nome Postman, aí o comando eu vou escolher. Então eu navego até a pasta Postman e aquele Postman executável. O ícone, pode ser qualquer um, mas eu vou escolher o ícone que vem com Postman. Então eu vou na pasta Daniel, Postman onde eu coloquei o Postman instalado, App, Icons e tem um ícone do Postman. Eu aperto aqui OK. Então está aqui criado o ícone do Postman no seu desktop. Você dá o clique duplo, ele abre o Postman, assim como abriu no Windows, do mesmo jeito. E você pode fazer o login da sua conta. Você pode botar aqui a OpenLat8 API Client, que aí ele vem para essa tela principal.

**[06:39]** E você vai fazer aqui Singin, onde ele vai abrir possivelmente o navegador para você fazer o seu login. Então esse foi o vídeo de instalação do Postman. O Postman você viu como instalar no Windows versão 10 e no Linux uma variante do Ubuntu, o Lumbuntu. E todos os dois ocorreram, todas as instalações ocorreram em máquinas virtuais. Cada uma em uma máquina virtual separada. Mas daqui para frente eu aconselharia você a utilizar o Linux, se possível em uma máquina virtual. Porque as ferramentas de engenharia de software, normalmente elas são mais compatíveis com o Linux. Principalmente com o Airflow, que é uma ferramenta que a gente vai utilizar nesse projeto mais na frente. Então até a próxima aula, onde nós vamos ver como explorar os principais conceitos do Postman.

**[07:28]** E toda a interface gráfica dele. Até a próxima aula.

---

← [Explorando Documentação e Testando API](../m01-explorando-a-api-do-aeroporto-de/da17-m01-a04-explorando-documentacao-e-testando-api.md) · [Principais Conceitos do Postman](../m02-explorando-api-com-postman/da17-m02-a02-principais-conceitos-do-postman.md) →
