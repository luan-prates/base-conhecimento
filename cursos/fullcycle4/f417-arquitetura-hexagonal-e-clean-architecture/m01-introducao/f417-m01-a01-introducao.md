---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Hexagonal e Clean Architecture"
modulo: "Introdução"
aula: 1
titulo: "Introdução"
duracao: "06:58"
status: transcrita
conteudo_id: 17328
video_id: "70c875a9-676f-4f74-8167-97b16df9a210"
temas: []
---

# Introdução

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Hexagonal e Clean Architecture](../f417-arquitetura-hexagonal-e-clean-architecture.md) › [Introdução](f417-m01-introducao.md)

[Repositório](../m01-introducao/f417-m01-a02-repositorio.md) →

## Transcrição

**[00:00]** Salve dez, beleza? Seja bem-vindo, seja bem-vinda ao curso de Arquitetura Hexagonal e Clean Architecture. Meu nome é Luís Carlos, sou CTO e professor na Full Cycle, e serei o seu instrutor durante esse curso. Vamos começar uma jornada que vai transformar a forma como você constrói software. E antes de mergulharmos nos conceitos, deixa eu te contar porque você está realmente aqui. Você já vivenciou algumas dessas situações? Num primeiro cenário, o projeto virou um pesadelo. Começou simples, alguns controllers, algumas carries SQL espalhadas pelo código. Seis meses depois, controllers com mais de 500 linhas, SQL inline em 15 arquivos diferentes.

**[00:54]** Qualquer mudança arquitetural necessária, três meses de trabalho. Quer adicionar um novo endpoint? Você copia e cola o código porque reutilizar é impossível. Num cenário 2, o framework acaba virando uma corrente. Sua lógica de negócio está tão, mas tão acoplada ao framework que você não consegue testar sem um servidor rodando. Quer utilizar a mesma lógica que um CLI ou um CronJob? Duplica nos três lugares. O framework mudou de versão? Você precisa reescrever todo o software novamente. E num cenário 3, as mudanças quebram tudo. Você muda uma regra de validação em um lugar e quebra em outro set. Testes demoram 2 horas para rodar.

**[01:49]** Você tem medo de mexer no código porque não sabe o que vai quebrar. E claro, a velocidade do seu time ou dos times vem caindo semana após semana. E a verdade é essa. A maioria dos problemas no código não são sobre bugs. É sobre arquitetura. O Robert Martin, vulgo Uncle Bob, diz algo muito interessante. Um software tem dois valores, o que faz hoje, que é o behavior, o comportamento, e o quão fácil é mudar, que é a arquitetura. A maioria dos projetos prioriza o primeiro e ignora o segundo. E depois, quando precisam mudar, descobrem que estão presos. E é verdade, o problema não é que o seu código funciona, é que o seu código não sobrevive às mudanças.

**[02:43]** E é aí que entra a Arquitetura Hexagonal e a Clean Architecture. Esses padrões não são novos. O Alistair Cockburn criou a arquitetura hexagonal em 2005, mas já tinha idealizado no final dos anos 90. O Robert Martin formularizou a Clean Architecture anos depois, mas por alguma razão, muita gente ainda não aplica esses conceitos. E sabe por quê? Deixa eu te contar o porquê. Porque ninguém explica do jeito certo. Cursos teóricos te enfiam uma série de diagramas na cara e você fica, ah, ok, mas e daí? Neste curso, a gente vai fazer diferente. Aqui você vai aprender fazendo. Temos um projeto real chamado de Problem Project. É um sistema de um e-commerce com todos os anti-patterns que você provavelmente já viu na vida.

**[03:43]** Controllers enormes com várias linhas, SQL Online espalhado por tudo. dependências hardcoded, que vão ficar espalhadas pelo código, e lógica de negócio dentro de meters espalhadas numa série de lugares sem reúso, e código duplicado entre endpoints. No final das contas, impossível de testar sem levantar a infraestrutura. Ao longo das aulas, Nós vamos identificar o problema, aprender o conceito que resolve e refatorar o código. Vamos conhecer o conteúdo do curso. Aqui estão os capítulos que farão parte da nossa jornada. Na introdução, teremos a visão geral do curso, que inclui exatamente esta aula, e também a apresentação do projeto Problema.

**[04:39]** No capítulo 2, entenderemos os problemas arquiteturais deste projeto-problema, como acoplamento a banco de dados, frameworks e violações de camadas. No capítulo 3, entenderemos os fundamentos da clean architecture. No capítulo 4, entenderemos os fundamentos da arquitetura hexagonal. No capítulo 5, Entenderemos o que são entidades e persistência de dados, que são dois conceitos dos dois padrões que nós estamos lidando, e nós vamos aplicar isso diretamente no projeto. No capítulo 6, trabalharemos com os use cases da Clean Architecture e como fazer para orquestrar fluxos de negócio.

**[05:29]** No capítulo 7, aprenderemos a orquestrar camadas externas do projeto, como controllers, presenters, gateway, tudo aplicando no nosso projeto problema. E no capítulo 8, encerraremos com a organização e validação arquitetural, vendo conceitos como Screaming Architecture, Package By Component e validação da regra de dependência. Muito bem. Muito legal todo esse conteúdo que nós vamos ver aqui, não é mesmo? E ao final desse curso você saberá identificar problemas arquiteturais, aplicar, claro, a Arquitetura Hexagonal e a Clean Architecture no seu projeto, a testar sem levantar toda a infraestrutura do seu projeto e trocar frameworks ou até bancos de dados sem reescrever todo o software. E o mais importante, que eu deixei para o final. Isso aqui é o que mais marca. A escrever código que sobrevive a mudanças, que sobrevive ao tempo. É o mais importante. Guarde isso. Código que sobrevive a mudanças é um código que tem uma boa arquitetura.

**[06:50]** Então, essa é a nossa jornada. Vem comigo e vamos trilhar mais um caminho de conhecimento aqui na FullCycle.

---

[Repositório](../m01-introducao/f417-m01-a02-repositorio.md) →
