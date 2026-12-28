---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Apresentação e configuração de ambiente"
aula: 4
titulo: "Configurando o ambiente para java 17"
duracao: "06:56"
status: transcrita
conteudo_id: 8261
video_id: "46c7ce11-3083-4c2e-a676-dd004f01099f"
temas: []
---

# Configurando o ambiente para java 17

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Apresentação e configuração de ambiente](f330-m01-apresentacao-e-configuracao-de-ambiente.md)

← [Mais detalhes do microservice de catálogo de vídeos](../m01-apresentacao-e-configuracao-de-ambiente/f330-m01-a03-mais-detalhes-do-microservice-de-catalogo-de.md) · [Configurando a IDE IntelliJ](../m01-apresentacao-e-configuracao-de-ambiente/f330-m01-a05-configurando-a-ide-intellij.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem com vocês? Na aula de hoje eu vou ensinar a configurar o ambiente, e primeiro vamos configurar a peça-chave que é o Java e o SDK Man, beleza? Bom, antes de começar a instalação, eu preciso falar pra vocês que é um passo fundamental, principalmente se você está no Windows, porque no Linux e no Mac não importa tanto, mas se você está no Windows, pause agora o vídeo, vá até o curso de Docker, e lá vai ter um capítulo que é como instalar o WSL2 no seu sistema operacional Windows, tá? O que é o WSL2? É o Windows Subsystem Linux, né? Então é o Linux, o kernel do Linux embarcado no seu sistema Windows, né? E aí eu não vou entrar tanto detalhe, mas com ele você vai ter o bash, o terminal do Ubuntu, que é um terminal muito completo e que a gente vai utilizar para os projetos e vamos utilizar daqui pra frente, combinado? Então, pause o vídeo, vai lá, configura o WSL2 bonitinho no seu Windows e volta aqui pra gente continuar, ok?

**[01:10]** Bom, feito isso, a gente vai primeiro instalar o SDK Man, né? Quem que é esse cara? O SDK Man é a ferramenta que vai ajudar a gerenciar as SDKs que a gente tem no nosso ambiente local, na sua máquina, e ele gerencia Java, gerencia Scala, Kotlin, Spring, Micronaut, Quartos, ele gerencia um monte de coisa, né? Desde frameworks até SDKs e justamente a gente vai configurar ele, né? Porque ele é uma peça também muito chave aqui pro nosso ambiente e inclusive ele é tão chave, né? Que ele permite que a gente tenha várias SDKs ao mesmo tempo no nosso ambiente local, né? Isso é importante principalmente para empresas corporativas que têm vários projetos funcionando em versões diferentes, né? Ele facilita muito.

**[01:55]** E como eu já tenho instalado no meu ambiente local, eu tirei prints, né? Instalando no meu Windows pra gente fazer junto, né? E vocês não ficarem perdidos. Então, primeiro de tudo, vá até o Google e digite SDK Man e aí você vai ver o primeiro site que é o sdkman.io, entrem nele e vocês vão ver essa página aqui, né? Depois disso, né? Clique em install, né? Lá em cima, o primeiro botão da navibar e ele vai vir pra esta telinha aqui, combinado? Uma vez nessa tela, o que eu quero que vocês façam? A gente vai copiar cada um desses comandos aqui de baixo, né? Cada um dos comandinhos e executar no terminal, né? Então, eu vou até abrir aqui, ó, sdkman.io install pra vocês irem vendo e a gente vai fazendo aqui junto. Então, esse é o primeiro comando, vocês vão copiar e vão colar lá no terminal de vocês, exatamente como tá aqui no print.

**[02:50]** Colou? Apertou enter? Ele espera prosseguir e vê o que vai acontecer. Muito provavelmente, tá? Muito provavelmente ele vai dar um erro. Por quê? Porque vocês ainda não têm o zip e o unzip instalado no bash padrão do Ubuntu, né? Então, pra isso, eu peço que vocês instalem o zip e o unzip. Ele até comenta aqui, ó, que é super importante que tenha essas ferramentas aqui, ó, zip, unzip, curr. O curr, gzip, esses caras já vem pro padrão, agora o zip e o unzip não vem. Então, basicamente, o que você precisa rodar é sudo apt-get install zip. E aí você pode vir aqui no Google e install zip Linux, por exemplo.

**[03:37]** E aí, vem no primeiro carinha aqui e sudo apt-get install zip. Não tem segredo, ao instalar o zip, ele já vai instalar o unzip também e aí você volta aqui e executa novamente. E aí, provavelmente, você vai ver essa telinha aqui de que o sdkman está bonito, né? De que ele foi instalado. Eu deixei em vermelho aqui, que é importante vocês saberem, tá? Aonde que o sdkman vai ser instalado e aonde que vai ficar todos os SDKs que ele está gerenciando. É dentro de barra-home, barra-o-seu-usuário e aí .sdkman, tá? Ele vai ficar tudo nesse cara aqui, né? E beleza. Próximo passo, vir aqui até o próximo comando.

**[04:25]** Fez isso bonitinho, copie aqui o segundo comando, cola no seu terminal, executa e aí ele não vai printar nada, ele só vai inicializar o sdkman e aí você vai conseguir avançar para mais ou menos aonde eu estou aqui, que seria sdkversion e aí ele vai printar a versão que tem aí no seu ambiente local, muito provavelmente, né? Então o meu está aqui, ó, 5.15.0 e aí se você executar o sdkversion aí você deve ver algo parecido, beleza? Feito isso, o sdkman já está pronto para a gente instalar SDKs, né? Então, o que que a gente vai fazer agora? Eu vou avançar aqui e é importante que você entenda, né? Dois comandinhos principais, né? O comandinho do sdklistjava e aí ele vai listar aqui pra gente, né?

**[05:15]** Deixa eu até dar mais um zoom pra vocês. E aí ele vai listar aqui pra gente todas as versões do Java, tá? Então ele lista aqui o vendor, né? Quem que é a empresa por trás, a versão, gist e o identifier, né? Então é esse identifier que a gente vai utilizar. Então no meu ambiente local eu já tenho instalado aqui a 17.0.2.open, tá? Mas eu tirei um print instalando com vocês e pra instalar é basicamente sdkinstalljava e o identifier, né? Que seria 17.0.2-open, ok? E aí uma vez que você der ENTER ele vai aparecer essa telinha, vai começar a instalar o Java e ele vai terminar bonito e bem feito, né? Uma vez que terminar esse progresso eu quero que vocês venham aqui no terminal e digitem java-version, né? Ou só java, java-v. E aí ele provavelmente vai aparecer isso aqui pra vocês, tá?

**[06:16]** Ele vai aparecer comandjava not found. O que que significa? Isso significa que você só precisa rebootar o seu terminal. Então fecha o terminal, vá até o Windows de novo, digita ubuntu e abre o terminal novamente e execute o comando e aí você provavelmente vai ver o java-version funcionando, tá? Você vai ver que o Java tá instalado na sua máquina e ele já tem o java, você até pode conferir, digita java, vê o que que aparece, javac, vê o que que aparece e muito provavelmente ele já vai tá funcionando e bonito pra gente utilizar nos nossos projetos. Combinado? Bom, espero que vocês tenham gostado. O vídeo de hoje é esse. Fiquem com Deus. Até a próxima!

---

← [Mais detalhes do microservice de catálogo de vídeos](../m01-apresentacao-e-configuracao-de-ambiente/f330-m01-a03-mais-detalhes-do-microservice-de-catalogo-de.md) · [Configurando a IDE IntelliJ](../m01-apresentacao-e-configuracao-de-ambiente/f330-m01-a05-configurando-a-ide-intellij.md) →
