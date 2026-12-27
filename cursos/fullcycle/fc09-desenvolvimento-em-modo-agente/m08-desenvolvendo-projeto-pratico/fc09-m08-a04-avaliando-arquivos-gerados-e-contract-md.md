---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Desenvolvendo projeto prático"
aula: 4
titulo: "Avaliando arquivos gerados e contract.md"
duracao: "04:58"
status: transcrita
conteudo_id: 17979
video_id: "b59bbf13-c921-45f7-8cc1-e7ca6bcdc738"
temas: []
---

# Avaliando arquivos gerados e contract.md

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Desenvolvendo projeto prático](fc09-m08-desenvolvendo-projeto-pratico.md)

← [SpecWriter na prática](../m08-desenvolvendo-projeto-pratico/fc09-m08-a03-specwriter-na-pratica.md) · [Desenvolvendo Landing Page](../m08-desenvolvendo-projeto-pratico/fc09-m08-a05-desenvolvendo-landing-page.md) →

## Resumo da plataforma

### Papéis de `spec.md`, `plan.md` e `contract.md`
`spec.md` concentra a especificação geral da feature, incluindo arquitetura e escopo funcional. `plan.md` traduz essa especificação em uma sequência de implementação, organizada em passos ou estágios. Retomando o fluxo já estabelecido entre especificação e contrato, o ponto novo aqui é que `contract.md` não descreve apenas o que construir: ele define as condições concretas para executar e validar a feature.

### `contract.md` como contrato operacional
`contract.md` é o artefato que transforma uma feature em algo testável por outra pessoa ou por outro agente sem depender de contexto implícito. Ele explicita o ambiente necessário, como runtime services, rota alvo e ferramentas de avaliação, por exemplo `Next.js Dev Runtime` no `VideoMax Web` e um browser real com `Playwright CLI`. Sem esse nível de detalhamento, a implementação pode até existir, mas a validação falha por ausência de infraestrutura mínima.

### Pré-requisitos de ambiente como checklist executável
Projetos simples exigem poucos componentes, mas features reais frequentemente dependem de múltiplos serviços, como Next.js, RabbitMQ, Kafka e microserviços auxiliares. O contrato precisa listar esses pré-requisitos de forma verificável, porque testar uma feature pressupõe conseguir reproduzir o ambiente em que ela roda. Se quem avalia não consegue satisfazer os pré-requisitos, o problema não está necessariamente na feature, mas na impossibilidade de executar o cenário previsto.

### Quality gates no contrato
Os quality gates registram quais verificações mínimas precisam passar antes de considerar a feature aceitável. Nesse caso, entram comandos e validações como execução via NPM, lint com ESLint e build do projeto. Isso reduz ambiguidade porque a qualidade deixa de ser uma expectativa subjetiva e passa a ser uma condição objetiva de aceite.

### Manifesto de cobertura
O manifesto de cobertura mapeia o que precisa ser validado e quem cobre cada parte da feature. No exemplo da landing page, a cobertura parte da UI `Public 01` e afirma que a rota `/` deve carregar corretamente. Esse mapeamento evita lacunas de teste, porque cada requisito visível da feature fica associado a uma surface específica de validação.

### Surfaces e detalhamento dos cenários
A cobertura é organizada por surfaces, isto é, camadas ou áreas observáveis do sistema que precisam ser verificadas. Na surface de UI com `public access`, o cenário considera um visitante anônimo acessando `/` sem cookies, em especial sem `VideoMax Session`. Essa formulação torna o teste reproduzível: ela define estado inicial, ação executada e expectativas observáveis.

### Critérios observáveis da landing page
Uma feature de UI só fica bem especificada quando o contrato descreve sinais concretos de sucesso. No caso da landing page, isso inclui exibição do produto, elementos no topo da interface, presença do CTA de registro, opção de login na navegação, comportamento de redirecionamento após autenticação e consistência de identidade visual. Esses itens orientam tanto a implementação quanto a avaliação, porque convertem intenção de produto em evidências verificáveis.

### Contrato como referência comum para implementar e avaliar
Lembra do papel do contrato como fonte de verdade já definido anteriormente: aqui ele aparece de forma prática como guia simultâneo para quem constrói e para quem valida. O mesmo documento informa o ambiente, os gates e os cenários cobertos, reduzindo retrabalho causado por interpretações diferentes da feature. Quanto mais complexa a feature e mais numerosos os critérios de aceitação, mais extenso e difícil de gerar esse contrato se torna.

### Harness e SDD trabalhando juntos
A combinação entre Harness e SDD depende de um contrato suficientemente explícito para conectar geração, execução e validação. O Harness usa esse nível de formalização para saber o que precisa estar disponível e o que deve ser verificado; o fluxo guiado por especificação usa o mesmo artefato para restringir a implementação ao comportamento esperado. O resultado é um processo em que agentes diferentes conseguem colaborar com menos dependência de contexto informal.

## Transcrição

**[00:01]** Bom, pessoal, é o seguinte, né? Ele rodou agora aqui o nosso spec writer, né? E ele gerou aqui a nossa primeira feature 01, que é a minha landing page. Se você olhar agora na minha landing page, eu tenho a minha spec.md, tá? Deixa eu fechar o meu cloud aqui, vai. Vou fechar ele só para a gente ter mais espaço na tela. Eu tenho esse meu spec.md. que no final das contas vai trazer a especificação do que eu preciso fazer de forma geral. Então, vai trazer tudo isso aqui, arquitetura e tudo mais. Aí eu tenho o meu plan.md, que ele vai trazer para mim como que eu vou fazer a implementação. Passo 1, estágio 2, estágio 3, aqui para mim. E daí, por último, eu tenho aqui o meu contract.md.

**[00:52]** Esse meu contract.md, que de forma geral, ele é o cara. Porque nesse caso aqui, o que ele vai fazer? Ele vai falar, ó, essas são as condições de ambiente que eu preciso pra deixar esse cara rodando. Então, de forma geral, ele tá falando, olha, qual é o runtime service que eu preciso? Eu preciso do Next.js Dev Runtime rodando no VideoMax Web na página barra para eu conseguir rodar. E um browser real para eu fazer a avaliação ali para mim usando o Playwright CLI. Galera, isso aqui é muito importante e eu vou dizer para vocês que deu um trabalhão para fazer. Por quê? Às vezes eu estou desenvolvendo um projeto mais complexo. Eu preciso ter não só o Next, eu preciso ter RabbitMQ, eu preciso ter Kafka, eu preciso de um microserviço ali, outro aqui. E aí, nesse caso, o que acontece?

**[01:43]** Esse camarada aqui, ele tem que ter tudo que é necessário para que ele consiga testar. Então, imagina que você está dando um documento para uma pessoa, que não sabe nada do seu sistema, e nesse documento tem uma checklist falando, olha, você precisa ter isso de pré-requisito. E daí na hora que você vê esses pré-requisitos, se eu consigo atender, eu consigo fazer. Se eu nem conseguir chegar nesses pré-requisitos, eu nem vou conseguir testar. Esse que é o grande ponto. Então aqui tem as configurações que ele trouxe aqui para mim, e os gates de qualidade. Então ele está falando, para rodar esse cara, você vai rodar aqui o NPM, você pode ter o S-Link. Você pode dar um build aqui nesse camarada aqui para rodar. Então ele falou, esses são os gates de qualidade. E aqui, a parte de cobertura, de manifesto de cobertura. O que isso significa?

**[02:34]** A página tem que carregar a partir do barra. Quem está cobrindo isso? Então é uma cobertura baseada na parte de UI, Public 01, ou seja, a feature 01 da parte de UI. Daí a gente vai ver que cada feature, cada pedaço tem... os detalhamentos, ou seja, O que vai ter nesse nosso manifesto para ser coberto, Vai ser baseado em diversas surfaces, ou seja, em diversas camadas aqui. Então, na camada de UI, public access, um visitante anônimo, Ele é capaz de visitar essa página barra. Given no cookies, ou seja, uma vez que o cara não tem nenhum cookie, etc., Em particular, no VideoMax Session. O cookie vai estar presente. Quando ele acessar isso, Ele vai ter que ver a página acessada, Ele vai ter que ver que a página expõe o produto, O top right, ele começa a dar esses detalhes.

**[03:33]** Outro ponto, CTA, o register, vai ter que ter ali, ele vai ter que colocar. O top navigation, vai ter que ter o login. A parte de redirecionamento, Quando o cara fizer uma autenticação, ele pode ser autenticado. A parte de identidade visual vai ter que estar batendo aqui com a página. Então, basicamente, Esse contrato nos ajuda a fazer com que quem for avaliar consiga garantir, Mas não somente quem vai avaliar, Mas também quem vai implementar essa feature. Então, Isso aí que para a gente acaba sendo extremamente importante. Esse documento de contrato, como é uma landing page simples, ele é bem pequeno, Mas dependendo do nível de feature que você vai desenvolver, E tem diversos critérios de aceitação, Ele fica bem longo e acaba ficando bem complexo, Por isso que gerar esses documentos não são tão fáceis assim, E daí você pode aproveitar essa skill, Mudar e adaptar para o seu uso no dia a dia. Nada perfeito, Eu criei isso aqui muito mais para que a gente consiga ter essa guidance De ter Harness e SDD simultaneamente para você Aí conseguir criar aí os seus projetos, Beleza? Então é isso aí, próximo passo que a gente vai, A gente vai falar sobre o agente implementador, né?

**[04:49]** O cara que vai realmente colocar a mão na massa e implementar, Mas ele também vai ter guidance porque ele vai ter que seguir esse contrato também.

---

← [SpecWriter na prática](../m08-desenvolvendo-projeto-pratico/fc09-m08-a03-specwriter-na-pratica.md) · [Desenvolvendo Landing Page](../m08-desenvolvendo-projeto-pratico/fc09-m08-a05-desenvolvendo-landing-page.md) →
