---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - RPI & Frontend"
aula: 20
titulo: "Gerando guia de testes do Next.js"
duracao: "02:47"
status: transcrita
conteudo_id: 17958
video_id: "d9e24e95-d514-49f0-b276-ab15558c1bed"
temas: []
---

# Gerando guia de testes do Next.js

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - RPI & Frontend](fc08-m10-projeto-pratico-workflow-base-rpi.md)

← [Melhorias nas instruções de playwright e msw](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a19-melhorias-nas-instrucoes-de-playwright-e-msw.md) · [Criando plano de implementação da fase 02 de frontend](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a21-criando-plano-de-implementacao-da-fase-02-de.md) →

## Resumo da plataforma

### Guia de testes como artefato vivo
O guia de testes não é documentação estática. Ele precisa evoluir junto com a codebase, porque decisões de ferramentas, convenções e estrutura de testes mudam ao longo do projeto. Se o projeto usa hoje MSW com API fake, Playwright e Vitest, esse conjunto pode ser alterado depois sem que isso represente erro de processo. O ponto central é manter o guia sincronizado com o estado real do repositório.

### Regeneração após mudanças de regras
Retomando a skill já criada anteriormente, o valor dela está em rastrear código, configurações e instruções vigentes para produzir orientações compatíveis com o projeto atual. Quando novas regras são adicionadas ao CLAUDE.md ou quando convenções de ferramentas como Playwright e MSW são ajustadas, o guia anterior deixa de refletir a realidade. Nessa situação, a ação correta é regenerar a skill, em vez de continuar usando instruções potencialmente desatualizadas.

### O que a skill revisada incorpora
A nova geração do guia tende a absorver detalhes que antes não estavam explícitos, mesmo quando a base técnica continua parecida. Isso inclui orientações adicionais sobre MSW, pontos de interceptação, gotchas e convenções ligadas ao Playwright. A mudança nem sempre é estrutural; muitas vezes ela aparece como refinamento de boas práticas e aumento de precisão nas instruções.

### Alinhamento entre guia, regras e implementação
Um guia de testes desalinhado com as regras do projeto gera inconsistência operacional: a IA pode propor testes com padrões antigos ou incompatíveis com a configuração vigente. Por isso, o guia funciona como camada derivada das decisões registradas na codebase e nos arquivos de regras, não como fonte independente de verdade. Depois de atualizado, ele volta a servir como base confiável para o próximo passo do workflow, que é o planejamento da implementação da fase 2.

## Transcrição

**[00:00]** Nesta aula, nós vamos falar novamente da skill de guia de testes. E aqui é algo importante para que nós entendamos o processo de desenvolvimento, que vai mudando ao longo do tempo. Nós vamos tomando outras decisões. Temos aqui MSW com API Fake, Playwright e VTest. Daqui a pouco, essas coisas podem mudar. Eu posso tirar o Playwright e usar outra ferramenta. Isso é totalmente natural. E a nossa skill de guia de testes, ela precisa acompanhar isso. Nós já vimos ao longo das aulas que ela vai usar o que está na codebase, ela vai rastrear código, ela vai ver o que você tem de configurações e assim vai criar essa skill de guia para criar os testes, as boas práticas de como eles têm que ser montados, estruturados e tudo mais.

**[00:58]** Então, uma vez que nós adicionamos essas instruções de Playwright, adicionamos algumas outras coisas de MSW, ela vai ficar desatualizada. Pode até ser que alguma decisão que tem nela não esteja alinhada com o que nós definimos no Cloud MD ou nas regras. Então, quando nós mudamos essas informações nos arquivos de regras, nós devemos regerá-la. E eu já fiz isso aqui anteriormente, para que a gente não tenha que fazer outro processo, nós já vimos aqui como que isso acontece, é mais a lição em relação ao que nós precisamos fazer. Então, vai lá e faça a geração novamente. Então, nós vamos ter uma atualização desses guias, os artefatos aqui que ele acabou colocando, inclusive é até interessante...

**[02:01]** Verificar aqui MSW, vamos ver o que ele pegou aqui de MSW agora. Questão de intercept, tem a parte de gotchas, Playwright. Pode ser que não tenha mudado muito porque nós estamos usando as mesmas, a mesma base, mas com certeza algumas dicas a mais, alguns detalhes vão ter nessa skill e ela é a base aqui para que a gente tenha os bons. Então, com isso aqui agora, nós já podemos criar o nosso plano de implementação da fase 2.

---

← [Melhorias nas instruções de playwright e msw](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a19-melhorias-nas-instrucoes-de-playwright-e-msw.md) · [Criando plano de implementação da fase 02 de frontend](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a21-criando-plano-de-implementacao-da-fase-02-de.md) →
