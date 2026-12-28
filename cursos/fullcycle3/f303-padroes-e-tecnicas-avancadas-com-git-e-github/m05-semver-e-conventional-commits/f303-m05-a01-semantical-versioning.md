---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Padrões e técnicas avançadas com Git e Github"
modulo: "SemVer e Conventional Commits"
aula: 1
titulo: "Semantical versioning"
duracao: "09:35"
status: transcrita
conteudo_id: 6770
video_id: "61eed113-fb5c-4a37-bb5a-1d59a1023225"
temas: []
---

# Semantical versioning

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Padrões e técnicas avançadas com Git e Github](../f303-padroes-e-tecnicas-avancadas-com-git-e-github.md) › [SemVer e Conventional Commits](f303-m05-semver-e-conventional-commits.md)

← [Extensão do Github para o VSCode](../m04-prs-e-code-review/f303-m04-a08-extensao-do-github-para-o-vscode.md) · [Conventional commits](../m05-semver-e-conventional-commits/f303-m05-a02-conventional-commits.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente está entrando em um ponto extremamente importante e eu gostaria que você prestasse muita atenção. Eu não sei se em algum momento você já ouviu falar em algo chamado de sem-ver ou semantical versioning. Qual é a ideia do semantical versioning? É criar um padrão para as versões da sua aplicação. Então para fazer algum sentido cada versão que você for lançando do seu sistema. Então sabe aquela história da versão 1, versão 2 ou versão 1.2 ou a versão 1.2.3 ou qualquer coisa desse tipo? Então a parte do semantical versioning ele vem colocar basicamente sentido nisso para você seguir um padrão. E é muito bacana que muitos e muitos projetos a cada dia estão adotando o semantical versioning para trabalhar com as suas versões. Então é muito engraçado porque antigamente a gente via alguns programas, alguns softwares trabalhando ali com a versão 5, 5.1, 5.2 e a gente achava inclusive que não tinha grande mudança, apesar de quebrar o nosso código da versão 5.1 para a versão 5.2 por exemplo. Mas pelo fato de ser 5.1 e 5.2, por exemplo, não ser um salto tão significativo na nossa cabeça não significava uma grande mudança. Agora quando a gente está falando de semantical versioning, quando você tem qualquer coisa que mude, que gere uma

**[01:44]** incompatibilidade na API pública do sistema, o que vai acontecer? Você vai gerar uma nova versão. Então você vai da 5 para 6, da 6 para 7 e daí quando você começa a ver a gente está em diversas versões lá pra cima, mas não tem problema desde que você esteja fazendo isso da forma correta. Eu não sei se você já viu projetos como o Angular, por exemplo, a cada seis meses tem Angular 10, Angular 11, mas é porque eles estão utilizando o semantical versioning. Então existe um site aqui chamado de semver que é semantical versioning e tem em português inclusive a documentação. É uma documentação de forma geral simples, porque basicamente são algumas regras e uma FAQ que eles acabam colocando. Eu quero passar aqui rapidamente nos principais pontos para você se ligar em relação às suas aplicações e como que você vai fazer a partir de agora caso você queira seguir o semantical versioning, que é o que eu recomendo realmente aí pra você.

**[03:03]** Então a primeira coisa que você tem que se ligar é que quando a gente está trabalhando com o versionamento semântico, nós estamos basicamente falando de três elementos na hora de você gerar a versão, ou seja, o elemento major, o minor e o patch. Então deixa eu chegar agora aqui naquele giz que a gente fez pra gente falar um pouco disso. Então vamos imaginar que eu tenho a versão 2.1.4, legal? Então aqui pra gente significa que o 2 é uma major, o 1 é uma minor e o 4, vamos lá, e o 4 é um patch.

**[03:58]** Então o que é cada coisa? O que acontece? O major version é a versão principal do seu sistema, aonde ele mantém uma API pública disponível. A versão minor significa que você pode ter até adicionado funcionalidades, mas compatível com a API, ou seja, tudo que eu adicionei não quebra o código. Então se eu adicionei uma nova funcionalidade, mudei um botão de lugar ou criei um recurso a mais, mas não quebra o meu código anterior, ou seja, quem for utilizar essa versão não precisa fazer nenhum ajuste no sistema ou qualquer coisa desse tipo, você pode subir uma versão minor aqui, legal? Ou seja, você consegue utilizar a compatibilidade anterior para manter a sua aplicação funcionando. E a patch, de forma geral, é quando você tem que corrigir bugs, fazer alguns ajustes que não foram feitos na sua aplicação. Então alguma coisa que não está funcionando da forma como você esperava, você não está adicionando funcionalidade, você não está quebrando a compatibilidade, então você vai adicionar um patch, legal? Então essa aqui é a ideia principal de quando você está trabalhando com semantical versioning. Então se você

**[05:40]** entender isso de cara, já vai mudar muito de forma perceptível quando você está trabalhando com as versões da sua aplicação. Mas tem algumas coisas importantes aqui que você tem que levar em consideração. Quando você está iniciando um projeto, a gente sabe que essa API pública não é a coisa mais estável do mundo, você está mexendo constantemente, refatorando o código, então eventualmente você tem que mudar uma assinatura de uma classe, uma assinatura de um método, porque você está trabalhando. Então nesse caso, você vai começar a versão major igual a zero, ou seja, a API instável pode mudar a qualquer momento.

**[06:34]** Então nesse caso aqui, todo mundo que ver a primeira versão, sei lá, 0.1.1 ou 0.1 ou 0.1.0 ou qualquer coisa desse tipo, sabe e tem o risco de que a compatibilidade seja quebrada a qualquer momento. Mas a partir do momento que você gerar a versão 1.0.0, aí você tem certeza que quem mexer e pegar 1.1, 1.2, 1.3 não vai ficar com medo de quebrar a compatibilidade, porque sabe que a gente está numa versão 1 e a versão 1 ela é estável. Quebrou a compatibilidade, gera uma versão 2. Quebrou a compatibilidade, gera a versão 3 e assim por diante.

**[07:27]** Existem alguns pontos interessantes, é que a gente pode fazer algumas mudanças na hora que a gente está gerando o build, na hora que a gente está gerando uma versão de pré-release, gerando uma versão release candidate, uma versão beta, uma versão alfa. Então para isso ele tem também uma regra. Então se você for aqui embaixo, você vai perceber que existem algumas regras aqui para você trabalhar. Então sempre quando você for, quando você quiser por exemplo gerar uma versão alfa, por exemplo, aqui ele está falando, você vai colocar um tracinho na frente. Então eu vou colocar 1.0.0 traço alfa. Então o que acontece? Significa que essa versão ela é menos instável que a 1.0.0, porque essa versão aqui já está funcionando, essa aqui está em alfa.

**[08:24]** Ou eu posso colocar isso aqui em beta, legal? Ou eu posso colocar release candidate 0. Então isso aqui vai deixar muito claro como as pessoas vão ver. Release candidate 0.1.2, legal? Eu posso colocar alfa.beta, então isso aqui não tem uma regra. Mas é importante você saber que você sempre vai ter que trabalhar com o traço e depois desse traço você vai colocar qual é a fase que você está trabalhando. Se é alfa, beta, se está gerando um build ou qualquer coisa desse tipo. Então essa é a ideia principal de quando você está trabalhando com semantico version. Se você entender isso de cara, você vai estar pronto para ir para a nossa próxima etapa, que a gente vai falar sobre Conventional Commits. E isso vai estar no nosso próximo vídeo.

**[09:26]** Vamos que vamos, galera!

---

← [Extensão do Github para o VSCode](../m04-prs-e-code-review/f303-m04-a08-extensao-do-github-para-o-vscode.md) · [Conventional commits](../m05-semver-e-conventional-commits/f303-m05-a02-conventional-commits.md) →
