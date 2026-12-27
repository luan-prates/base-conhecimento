---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Princípios de Harness Engeering"
aula: 8
titulo: "Verificação funcional"
duracao: "04:06"
status: transcrita
conteudo_id: 17892
video_id: "bbbe7e15-60d1-49e1-84e6-cd90cb9f9af1"
temas: []
---

# Verificação funcional

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Princípios de Harness Engeering](fc09-m06-principios-de-harness-engeering.md)

← [Criterios de qualidade e rubrics](../m06-principios-de-harness-engeering/fc09-m06-a07-criterios-de-qualidade-e-rubrics.md) · [Observabilidade](../m06-principios-de-harness-engeering/fc09-m06-a09-observabilidade.md) →

## Resumo da plataforma

### Verificação funcional além do código
Verificação funcional em nível de browser valida o comportamento real da aplicação na interface, e não apenas a correção local do código ou o sucesso de testes unitários. Esse tipo de teste existe porque uma aplicação pode continuar “passando nos testes” e ainda assim falhar no fluxo que o usuário executa. Em front-end, isso é especialmente relevante porque mudanças em uma área podem quebrar outra sem que todos os efeitos apareçam em testes de código isolados.

### Regressões em sistemas que crescem
À medida que o sistema aumenta, cresce também a chance de regressões entre partes que evoluem em paralelo. Retomando a ideia de unidades verificáveis já estabelecida, a conclusão de uma feature não depende só de implementar um trecho de código, mas de confirmar que os pontos principais do sistema continuam operando no ambiente real. Navegar pela aplicação e validar features críticas adiciona uma camada de segurança que cobre falhas que testes mais locais podem não detectar.

### Ferramentas de navegação automatizada
Ferramentas como Playwright e Puppeteer executam ações no browser para verificar se a aplicação responde como esperado. O valor delas não está apenas em automatizar cliques e navegação, mas em permitir que a validação siga fluxos funcionais completos. Elas servem como mecanismo de execução; o critério do que deve ser validado precisa vir de uma definição anterior.

### Contrato de verificação funcional
O ponto central da verificação funcional não é mandar um agente “navegar e ver se está tudo funcionando”, mas definir um contrato explícito do que precisa ser testado para considerar a feature pronta. Esse contrato descreve o comportamento esperado do software e vira a referência comum entre quem implementa e quem valida. Sem esse acordo, a avaliação fica subjetiva, incompleta e difícil de reproduzir.

### Alinhamento entre desenvolvimento e teste
Quem desenvolve precisa saber que está implementando para satisfazer um contrato verificável; quem testa precisa validar exatamente esse mesmo contrato. Esse alinhamento reduz ambiguidade e evita o cenário em que a feature parece pronta para uma parte do processo, mas falha nos critérios da outra. Em Harness Engineering, isso transforma teste funcional em parte do fluxo de entrega, e não em uma inspeção solta no final.

### Checklist executável para agentes
Quando o contrato está definido, o agente pode usar Playwright, Puppeteer ou ferramenta equivalente para executar uma checklist objetiva. O papel do agente deixa de ser improvisar exploração livre da interface e passa a ser cumprir um mapa de ações e verificações previamente estabelecido. Se os itens do contrato passam, a feature atende ao critério funcional combinado.

### Verificação funcional como processo
Testes de engenharia não devem olhar apenas para uma feature isolada ou para um pedaço pequeno do sistema. O foco é o processo como um todo, com clareza sobre o que precisa ser testado e como isso será validado de forma consistente. Em vez de deixar a IA sair navegando sem direção, o harness deve organizar um mapa de ações que garanta cobertura dos pontos essenciais do sistema.

## Transcrição

**[00:01]** No vídeo anterior eu falei sobre critério de qualidade, onde uma IA, por exemplo, pode dar uma nota. Mas uma outra coisa que simplesmente nós temos que fazer é verificação funcional em nível do browser, não apenas em código. O que acontece muito, muitos desenvolvedores acabam vendo simplesmente se o teste está passando, se o código está funcionando e tudo mais, mas na prática acaba não testando isso no browser. E o grande ponto aí no meio da história é, já existem diversas ferramentas, sei lá, um Playwright da vida que consegue navegar na sua aplicação e ver se as coisas estão funcionando. E sim, você precisa ter esses tipos de testes funcionais. Ou seja, conforme você vai desenvolvendo a aplicação, a aplicação vai podendo ter regressões.

**[00:59]** E aí a gente começa a entrar em aspectos importantes. Por que eu estou dizendo isso? Porque imagina que você tem um sistema e esse sistema está ficando cada vez maior. E a gente sabe que quando a gente está mexendo, estou dando um exemplo agora de front-end, que conforme você mexe em uma coisa, pode dar problema em outra. E às vezes isso no front-end não vai ser pego em testes automatizados, porque você não vai testar todo o componente do front-end em código. Então, o que acontece? Quando você pede para a gente navegar, verificar as features, verificar se os pontos principais do sistema estão funcionando, isso vai gerar um outro nível de teste e de segurança na hora que você está desenvolvendo o trabalho. Agora, o grande problema aí no meio da história, e é o que eu coloco, é que muita gente já faz isso. Agora, o problema não é esse. O ponto é que o... a gente, vamos dizer, o processo de avaliação, ele tem que conseguir cumprir o contrato.

**[02:01]** Não é simplesmente chegar e desenvolver uma feature e falar navegue e veja se está tudo funcionando. Não. Eu tenho, por exemplo, um contrato onde do que eu espero que todo o meu software faça, eu tenho um contrato de tudo que vai ter que ser testado para garantir que aquela feature está pronta. Uma vez que eu tenho esse contrato feito de quem desenvolveu e daquele que está testando, aí sim o meu agente vai, pegar um Playwright ou qualquer outra ferramenta, um Puppeteer, não interessa, e ele vai fazer aquela checklist exatamente da forma como está no contrato. Se aquelas coisas passarem, está ok, entendeu? Então, se hoje você já está testando com Playwrights, se você está fazendo bastante coisas desse tipo, ótimo, tá? Agora, o que você tem que pensar é que na hora que você está pensando em testes de engenharia, você não está pensando em testar só uma feature ou só um pedacinho.

**[02:57]** Você está pensando no processo como um todo. E como um processo, você sempre tem que lembrar e tem que ter muita clareza do que tem que ser testado. Mas não apenas do que tem que ser testado. Você tem que ter um combinado entre aquele cara que desenvolveu, ele tem que saber que ele desenvolveu para aquele contrato. E aquele cara que está testando, ele tem que saber que ele vai ter que testar em cima daquele mesmo contrato. E por isso que esses tipos de contrato são importantes. E por isso que entender o que você está desenvolvendo, como as features se encaixam, que esse é o grande problema na hora que você está desenvolvendo em paralelo e etc., é uma dificuldade grande. Então, pensem sempre num contrato.

**[03:43]** E, independente hoje, se você já tem um ambiente... extremamente maduro para desenvolver ou não, repense em como você está fazendo as verificações funcionais. Se simplesmente a IA está saindo navegando ou se você tem uma forma muito mais organizada de gerar um mapa onde ela tem que fazer determinadas ações para garantir que tudo está funcionando. Fechou?

---

← [Criterios de qualidade e rubrics](../m06-principios-de-harness-engeering/fc09-m06-a07-criterios-de-qualidade-e-rubrics.md) · [Observabilidade](../m06-principios-de-harness-engeering/fc09-m06-a09-observabilidade.md) →
