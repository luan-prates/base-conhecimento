---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Helm"
modulo: "Helm na Prática"
aula: 3
titulo: "Conceitos Helm Papel Kubernetes"
duracao: "09:20"
status: transcrita
conteudo_id: 19080
video_id: "f5b3a36f-7fa8-4762-bc37-7ae03a9b7644"
temas: []
---

# Conceitos Helm Papel Kubernetes

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Helm](../f424-helm.md) › [Helm na Prática](f424-m01-helm-na-pratica.md)

← [Apresentação](../m01-helm-na-pratica/f424-m01-a02-apresentacao.md) · [Helm Beneficios e Limitacoes](../m01-helm-na-pratica/f424-m01-a04-helm-beneficios-e-limitacoes.md) →

## Transcrição

**[00:00]** Olá, seja bem -vindo de volta ao curso sobre o Helm Charts. Nessa aula você vai conhecer, se aprofundar um pouquinho mais, como o Helm e o Kubernetes podem trabalhar em conjunto para melhorar a nossa experiência, no gerenciamento dos nossos deploys. E dando continuidade à nossa primeira aula teórica, a nossa introdução sobre o Helm, O que é o Helm? Como que a gente pode definir o que propriamente dito é o Helm? O Helm é um gerenciador de pacotes para o Kubernetes, assim como o IOM para distro, no caso ali da Red Hat, o Blue para o MacOS, que também funciona com o Linux, Flatpak para distros Linux e assim por diante, o Chocolatey dentro do Windows.

**[00:48]** Portanto, a sua proposta de valor é realmente ser um gerenciador de pacotes para que todos os apps que rodam dentro do Kubernetes. Simples assim. Não tem outra definição melhor que a gente pode trazer. E o Helmer foi criado para isso e ele faz muito bem isso. Isso que é o importante. Mas o que isso significa? Assim como as tradicionais gerenciadoras de pacotes que eu comentei, Como você instrui a instalação de um novo pacote, ele gerencia e realza suas dependências, né? Principalmente ali se alguma for obrigatória, ou até mesmo opcional, você tem a opção de estar colocando ali se você quer fazer a instalação dessas dependências opcionais. O Realm faz a mesma coisa usando charts. Então, charts são nossos pacotes. Então, eles são arquivos que vão conter ali todos os manifestos que a gente precisa, né? Que a aplicação, ela necessita.

**[01:40]** E quando a gente for fazer o deploy, ele acaba efetuando toda essa orquestração. Então, ele vai baixar todas as dependências esperadas e criando ali para que ela funcione corretamente como esperado ali no Kubernetes. Então, a gente avançando aqui um pouquinho no nosso slide. Então, a gente precisa entender um pouquinho por que ele é essencial para o Kubernetes. Então, quando a gente está falando do... de deploy, aplicações componentes, quando a gente está implantando nessas aplicações, a gente vai deparar com alguns desafios. Então, não tem como não aceitar quando a gente está falando da complexidade, quando a gente fala de gerenciamento de recursos. Então, conforme o seu projeto vai escalando, depende muito da maturidade do time, isso traduz em baixa performance e dedicação maior em infraestrutura.

**[02:33]** Então, um grande exemplo que eu dou quando eu estou discutindo uma solução de um projeto novo, e o pessoal vai muito no hype entre escolher um Kubernetes, eu quero utilizar um ECS, mas entender os fundamentos e também a maturidade. Então, já teve casos antigos que não fazia sentido usar o Kubernetes, justamente porque teria uma demanda maior de fazer a manutenção. Por mais que o projeto fosse simples, não precisasse de um Helmin, Geraria mais complexidade e afetaria ali a performance. Em contrapartida, também já teve situações onde o projeto demandava ali uma escala maior, maior robustez, então fazia total sentido a gente estar fazendo o uso do Kubernetes e do Helm. Porém, a gente tinha pessoas específicas ali atuando no gerenciamento, os nossos SREs, os engenheiros dentro do time também tinham essa maturidade e conseguiam apoiar nessa manutenção, nessa evolução e sustentação da nossa plataforma. Então, como você pode perceber aqui no nosso desenho, é um aplicativo simples, ele pode ter diversos recursos que precisam interagir entre si.

**[03:45]** Eles precisam ser configurados de uma maneira ali, de uma determinada maneira, como eu contei. A depender da falta de maturidade e familiaridade com a tecnologia, gerenciar tudo isso separadamente, de forma independente, pode se tornar inviável a evolução do projeto e ser extremamente desgastante, afetando a performance e moral do time. Então, um exemplo simples que poderia acontecer é se a gente atualizar um nível no nosso pod, esquecendo de atualizar o serviço ou a política de rede, isso vai afetar quem se comunica com o pod que foi atualizado. Mas, em resumo, uma ação como essa terá como consequência a inativação da aplicação como um todo. Então, a gente vai ter um downtime do nosso serviço. Então, percebam que a alteração simples pode se tornar um verdadeiro caos no ambiente de produção.

**[04:33]** E mesmo que sejam feitas algumas edições manuais para corrigir durante o deploy, fazer essas pequenas intervenções são muito propensas a erro. Então, a gente entra no fator humano, que é... Cara, é crucial você vai lá e faz alguma alteração manualmente e esquece de ajustar a via esteira depois, ou esquece em algum outro ponto, ou acaba errando ali a alteração que você fez manualmente. Então, se a gente tiver que garantir que... todos ali estejam sincronizados em várias configurações, se a gente for fazer isso manualmente ali nos nossos arquivos .im, vamos nos embaraçar nesse problema, né? A questão da síntese, configurações incorretas, ou até mesmo de nomear objetos ali inconsistentes, né? Então, garantir ali que cada recurso, ele seja configurado corretamente, pode ser um grande desafio.

**[05:24]** E reforçando, né? Sempre há essa possibilidade do erro humano, né? Isso é um princípio básico. Então, quando a gente começar a falar de configuração do nosso ambiente, em pouco tempo ela pode começar a ter muitas duplicações. O custo mais ajuda a gente a estar criando essas personalizações de uma forma específica com bases no ambiente, dependendo de algumas variáveis que a gente define, alguns valores, mas ainda carece de algumas flexibilidades adicionais. Ou vai exigir ali implementações um pouco mais complexas, mais robustas nos demais ambientes. Então, acho que um exemplo que a gente pode citar, Quando a gente quer implementar tudo o que a gente construiu ali em outro namespace, que nossas configurações sejam geradas dinamicamente por esses valores parametrizáveis, um dos fatores limitantes, então, não é só conseguir avançar nessa estratégia de deploy até certo ponto dentro dessas capacidades do Customize.

**[06:28]** Mas como que a gente vai conseguir resolver? Isso normalmente vai exigir adicionar outras ferramentas, a depender, para criar esses recursos condicionalmente, né? Ou usar ali loops para estar criando, configurando os recursos desejados. Então, não é falando que o Customizer não seja uma ferramenta interessante. Na verdade, ela é extremamente útil, mas a depender do caso ali que ela vai ser aplicada, existem... algumas outras formas que a gente pode tirar melhor proveito dela, num cenário um pouco mais simples, mais autocontido, que não exija tanta essa demanda de customização dos nossos recursos. E por último, mas não menos importante, se a gente quiser manter o histórico das nossas versões dos arquivos IEMs, pode ser desafiador.

**[07:18]** Pô, a gente pode estar falando de colocar num Git, legal, isso vai funcionar se a gente colocar uma ferramenta de versionamento, mas... pode ter situações em que não há basicamente nenhuma maneira direta de a gente reverter o estado que a gente precise. Então, se depender de uma aplicação ali, imagine a gente ter que fazer um revert no commit, aplicar de novo esse deploy, tudo isso vai levar um certo tempo. Quando a gente trabalha apenas com o manifesto Kubernetes, o controle de todas as nossas apps acaba sendo difícil e complexo com o passar do tempo. E dando todo esse contexto, surgiu uma ferramenta que a gente vai fazer o uso dela constantemente aqui no nosso laboratório, mas ela veio para incrementar na nossa caixa de ferramentas, quando a gente está falando do nosso ambiente em Kubernetes.

**[08:08]** Então, nesse caso, a gente oficialmente agora dá boas-vindas aqui ao Helm e como que a gente vai estar trabalhando e entendendo como que ele consegue gerenciar os nossos pacotes, fazer esse controle de versões para facilitar aqui o nosso deploy das nossas aplicações no ambiente Kubernetes. Bom, em resumo, o Helm vai nos permitir ter vários manifestos do Kubernetes e ele vai gerenciar isso para a gente. Mas também personalizando, adicionando flexibilidade e agilidade para o nosso deploy, por meio dos modelos, ou melhor dizendo, as nossas receitas, os nossos charts. Como também ele vai apresentar muitos recursos interessantes, como o empacotamento de todos esses manifestos, fazer o controle da distribuição, publicação dos nossos artefatos, está realizando o rollback para a versão anterior, enfim, isso e muito mais a gente vai estar explorando ao longo do nosso curso.

**[09:09]** Então, eu estou ansioso para a gente avançar e começar a fazer a parte prática. E eu espero te ver na próxima aula.

---

← [Apresentação](../m01-helm-na-pratica/f424-m01-a02-apresentacao.md) · [Helm Beneficios e Limitacoes](../m01-helm-na-pratica/f424-m01-a04-helm-beneficios-e-limitacoes.md) →
