---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Helm"
modulo: "Helm na Prática"
aula: 2
titulo: "Apresentação"
duracao: "05:24"
status: transcrita
conteudo_id: 19076
video_id: "01cad00f-b5c8-425a-9730-945a84f559c5"
temas: []
---

# Apresentação

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Helm](../f424-helm.md) › [Helm na Prática](f424-m01-helm-na-pratica.md)

← [Introdução](../m01-helm-na-pratica/f424-m01-a01-introducao.md) · [Conceitos Helm Papel Kubernetes](../m01-helm-na-pratica/f424-m01-a03-conceitos-helm-papel-kubernetes.md) →

## Transcrição

**[00:00]** Olá, seja muito bem -vindo. Eu me chamo Douglas e eu sou especialista em engenharia de software e serei seu instrutor aqui nessa jornada de aprendizado sobre o Helm Shards. Vamos mudar aqui para outra tela. Se você já trabalha com Kubernetes, sabe que eu gerenciar manifestos, IEMs ali, os arquivos que a gente cria, nossas receitas, a gente especifica quais são nossos servers, nossos deployments, de forma manual. Principalmente quando a gente está lidando com ambientes distintos, falando de desenvolvimento, homologação, produção, pode se tornar um pesadelo. Quando a gente está falando, precisa fazer uma manutenção de forma rápida, está fazendo uma correção de um eventual bug, precisa estar testando uma nova funcionalidade de uma forma um pouco mais ágil.

**[00:51]** Então, quando a gente está falando ali no mercado de trabalho, essa eficiência e a padronização não são opcionais. É extremamente importante você ter uma ferramenta que te auxilie nessa... essa agilidade de você estar produzindo novos recursos no seu ambiente, dentro do seu cluster, e é exatamente nesse ponto onde o Helm se torna indispensável. Ele se trata de um gerenciador de pacotes, falando aqui de uma forma bem simples, a gente vai estar aprofundando ali dentro do seu contexto, entendendo um pouco mais dos seus benefícios e suas limitações. Mas para agora, para essa primeira introdução que explica na nossa emenda, ele é o nosso gerenciador de pacote padrão utilizado dentro do Kubernetes e dominar ele será um diferencial muito grande e um impacto profundo na forma como você entrega software e principalmente nos seus próximos projetos.

**[01:51]** Então, avançando aqui na nossa trilha, vou me apresentar. Eu sou o Hugo Santos, eu trabalho como especialista em software no Itaú. Sou criador do blog do Betcode .io, então trago ali alguns artigos sobre tecnologia, dia a dia e melhores práticas. Eu trabalho mais de 12 anos com tecnologia, então comecei muito cedo na minha carreira, então tive a oportunidade de estar trabalhando em um dos maiores bancos da América Latina e isso me trouxe uma bagagem muito grande, quando a gente fala no desenvolvimento e entrega de software. E há mais de 7 anos eu não tenho atuado em cargo de liderança, desde o papel de tech lead e atualmente ali atuando como especialista em engenharia de software. E avançando aqui, esse curso foi desenhado para ser direto e focado em prática, então no primeiro módulo a gente vai estar falando um pouquinho mais teórico, vai ser um pouquinho mais para entender e explicar para você como que o HemShark pode nos ajudar e como que funcionam suas arquiteturas quando a gente está aplicando ele dentro de um cluster Kubernetes.

**[02:58]** Mas também a gente vai estar falando ali dos fundamentos e a instalação dele. Então, a gente vai partir do zero, a partir de um cluster existente do Kubernetes. Então, como a gente vai fazer a instalação, entendendo o papel de um chart, O que é um chart e fazer a personalização desses deploys no nosso ambiente. A gente vai estar também trabalhando com... Com charts já prontos, Então essa é uma grande vantagem de a gente estar utilizando o Helm, Porque a gente consegue estar criando os nossos, Mas também estar utilizando Helm's prontos, Que isso é uma grande ajuda e a gente visa bastante a nossa entrega de software. Eu não preciso toda vez estar aqui criando um chart novo, Eu posso pegar uma base já existente e estar utilizando ali no meu projeto. Também vamos estar conhecendo ali, se aprofundando sobre os templates, Então a gente vai entender como que é a estrutura de um chart, A gente vai estar utilizando os templates para poder estar criando Essas configurações para que elas sejam mais dinâmicas e reutilizáveis, Isso é um ponto importante quando a gente Está falando de desenvolvimento de software, Ser reutilizável e ter ali parametrização para que a Gente consiga estar tendo mais dinamismo na nossa criação.

**[04:04]** A criação dos prop charts, como eu comentei, Então a gente vai estar estruturando como que a gente vai estar criando esses Nossos pacotes e como você vai poder estar utilizando a sua empresa. E por fim ali o gerenciamento de valores, Os Helm Values e como que a gente consegue estar Usando esses arquivos de valores e também estar Adaptando ali para que a gente consiga fazer o deploy Em qualquer ambiente de uma forma bem simplificada. Beleza? Então, é isso. Ao final deste treinamento, Você apenas saberá instalar uma aplicação, Mas também será capaz de gerenciar todo o ciclo de vida completo de um deploy. Então, desde a gente estar criando um chart, Seja ele de uma fonte já criada E disponibilizada tanto pela sua empresa quanto pela comunidade, E como que a gente vai estar fazendo a gestão e a estratégia, tanto de upgrades, Rollbacks, como que a gente vai estar lidando ali Com a gestão dos estados dos nossos charts.

**[05:08]** Então, o meu objetivo é que você termine esse Curso com essa confiança necessária para organizar E compartilhar seus deployments ali de maneira profissional e Eficiente dentro do seu ambiente de trabalho. Certo? Então, prepare seu terminal, ajuste sua IDE, Que vamos começar. Te vejo na próxima aula.

---

← [Introdução](../m01-helm-na-pratica/f424-m01-a01-introducao.md) · [Conceitos Helm Papel Kubernetes](../m01-helm-na-pratica/f424-m01-a03-conceitos-helm-papel-kubernetes.md) →
