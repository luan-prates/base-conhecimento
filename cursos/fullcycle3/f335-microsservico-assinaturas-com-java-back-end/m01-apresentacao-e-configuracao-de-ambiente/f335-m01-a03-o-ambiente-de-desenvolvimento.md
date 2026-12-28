---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Apresentação e configuração de ambiente"
aula: 3
titulo: "O ambiente de desenvolvimento"
duracao: "04:46"
status: transcrita
conteudo_id: 12829
video_id: "65f36bc3-9f07-4f7a-941b-69871078d03e"
temas: []
---

# O ambiente de desenvolvimento

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Apresentação e configuração de ambiente](f335-m01-apresentacao-e-configuracao-de-ambiente.md)

← [Diagrama c4 do projeto](../m01-apresentacao-e-configuracao-de-ambiente/f335-m01-a02-diagrama-c4-do-projeto.md) · [Código-Fonte](../m01-apresentacao-e-configuracao-de-ambiente/f335-m01-a04-codigo-fonte.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, vamos falar um pouquinho sobre a configuração do ambiente, que na verdade eu imagino que vocês já devam ter o ambiente bem configurado, se fizeram o admin depois do catálogo. Então, a gente não vai ter muita coisa de diferente, a gente vai mudar só a versão do Java. Mas, vamos lá. Então, se você está no Windows, eu recomendo que você faça a instalação WSL2. A gente tem um repositório muito famoso aqui da FullCycle que mostra exatamente como fazer essa configuração. Recomendo que vá lá e dê uma olhada, passe pelo guia.

**[00:45]** Também temos aqui na FullCycle um módulo falando sobre Docker, também falando sobre como instalar o WSL2. Recomendo fortemente que faça isso antes de continuar, caso você não tenha, a não ser que você use Linux como eu ou Mac, porque daí não vai precisar. Depois disso, com o WSL2 instalado, a gente consegue instalar o SDKMAN lá na distro Linux, dentro do Windows. Recomendo muito o SDKMAN porque ele fica muito fácil de gerenciar as SDKs do Java que a gente tem rodando na nossa máquina. Para instalar é super fácil, é só seguir o installation guide. Ele até comenta que, antes da instalação, é importante verificar se tem alguns pacotes básicos, como, por exemplo, zip, unzip, curr, tar, igzip.

**[01:37]** Se não tiver algum desses, porque pode acontecer no WSL de não ter, é só mandar instalar. E depois instalar o SDKMAN seguindo esses passos que tem aqui. São basicamente dois passos e um passo de inicialização. Aqui eu mostro um pouquinho como fazer. Depois de ter instalado o zip, gzip, tar, dentre outros, já estava bonito, era só executar esse comandinho. E aí ele vai fazer essa instalação para a gente. E aí a gente pode ou abrir o terminal novamente, ou executar esse comandinho de source, para no mesmo terminal ele já atualizar e executar o SDKMAN. Depois disso, estamos disponíveis para fazer qualquer utilização aqui do SDKMAN.

**[02:28]** Então nesse exemplo eu mostro como instalar a versão do Java 17, mas para o projeto de hoje a gente vai começar já com o Java 21, que é o próximo LTS depois do 17, com bastante novidade. Então, recomendo que execute o sdk list java, vai listar todas as versões do Java, e eu recomendo que use a 21-02-open, se eu não me engano, que é a da própria Javanet, a distroficial, mas vai ter aí na listagem certinho. Beleza, pode ser que depois que você instale o Java ele não encontre de cara, mas aí você faz um reboot do terminal e eu tenho certeza que ele vai encontrar certinho.

**[03:25]** Um outro cara que eu utilizo, e também recomendo utilizar, é o IntelliJ. Se eu não me engano a gente ganhou as licenças aqui no curso da FullCycle de IntelliJ, da JetBrains, por um certo tempo. Mas eu particularmente uso o Community, não vejo problema algum em vocês utilizarem também. Ambos, tanto o Community quanto o Ultimate, são excelentes. Para baixar, basta ir no site da JetBrains e fazer o download lá comum do executável, ou se você está utilizando o Linux igual eu também, tem ali, você baixa ele, ou seja, você tem que construir um executável em cima do arquivo de bin de IntelliJ SH lá, mas aí é tranquilo.

**[04:16]** Beleza, aqui mostrando um pouquinho só como instala, mas para mim não tem muito segredo, é basicamente um instalador, next next next, e está tudo bem. E você está pronto com o IntelliJ para ser utilizado, e aí a gente vai criar projetos que utilizam a JDK 21 a partir de agora. Show de bola? Então é isso, não vejo a hora de colocar as mãos no código, porque a gente tem muita coisa que fazer. Até já!

---

← [Diagrama c4 do projeto](../m01-apresentacao-e-configuracao-de-ambiente/f335-m01-a02-diagrama-c4-do-projeto.md) · [Código-Fonte](../m01-apresentacao-e-configuracao-de-ambiente/f335-m01-a04-codigo-fonte.md) →
