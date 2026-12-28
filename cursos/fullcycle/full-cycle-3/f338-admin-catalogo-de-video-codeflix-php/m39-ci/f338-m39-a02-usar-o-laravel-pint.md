---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "CI"
aula: 2
titulo: "Usar o laravel pint"
duracao: "05:09"
status: transcrita
conteudo_id: 10012
video_id: "d79f2bfe-6dd9-41c0-a1d0-d7f6a8433ff3"
temas: []
---

# Usar o laravel pint

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [CI](f338-m39-ci.md)

← [Boas-vindas ao módulo de ci](../m39-ci/f338-m39-a01-boas-vindas-ao-modulo-de-ci.md) · [Criar processo de ci com github actions](../m39-ci/f338-m39-a03-criar-processo-de-ci-com-github-actions.md) →

## Transcrição

**[00:00]** Então, a primeira coisa que a gente vai fazer agora é utilizar o Laravel Pinch para dar uma melhorada no nosso projeto aqui. Se você olha o projeto e pensa, não, ele não tem nada o que melhorar, eu posso garantir que tem. Por exemplo, só para exemplificar aqui, a gente mostra a instalação do Laravel Pinch e tudo mais. Vamos abrir aqui o nosso corre da aplicação. Ele está bem feito? Super bem feito. Então, você vai ver que ele está seguindo todas as partes, ou seja, todas as questões de domain, de domain design, arquitetura limpa, está tudo muito bem dividido, tudo claro. Por exemplo, vamos pegar aqui os nossos Validation, pegar aqui o Domain Validation, a gente olha para essa class. Ela está seguindo a PSR-12? Sim. Então, o que eu poderia fazer? Faltou melhorar aqui, não melhorar, mas poder deixar mais explícito. Qual que é o retorno deste método aqui?

**[00:46]** Ele tem retorno? Não tem. Então, põe um void. Ele vai estourar um exception? Ou pode estourar um exception? Então, a gente poderia colocar aqui um void ou never, para indicar que nunca vai retornar. Se ele fosse estourar um exception, eu colocaria um never. Enfim, então veja que a gente tem alguns pontos, são coisas simples, mas que a gente pode aplicar um nível mais de melhorias. E é justamente isso que essa ferramenta vai fazer para a gente, de forma automática, sem você se preocupar. Então, vamos lá. Primeira coisa, vou vir aqui na documentação. Ela é muito simples essa ferramenta. A gente vai vir aqui nos pacotes oficiais. Vamos aqui pelo pinch, que é sem pronúncia mesmo, então, me perdoe. Basicamente, a gente vai fazer a instalação. Veja que ele vai aplicar ali debaixo dos panos. Essa ferramenta que é muito boa, que é a pcsfixer, que ajuda bastante.

**[01:31]** Vai garantir que a nossa PSR-12 vai estar seguindo certinho, tudo bonitinho. Vou mostrar a instalação dela. Vou copiar aqui. Vou vir aqui no nosso projeto. Inclusive, tem essa melhoria aqui que a gente vai corrigir também. Não é um erro, mas deu um namespace ali errado. Alguma coisa errada nesse arquivo, a gente vai corrigir depois. Beleza? Fez a instalação dele. Próximo passo. A gente pode voltar aqui na documentação. Veja que ele faz exatamente o que tem que fazer. Simplesmente roda o binário dele. Quando a gente vem do rbin, tem o binário do pinch. Só isso e nada mais. Posso passar o "-v", rodar de forma verbosa e etc. Aqui, simplesmente, a gente pode criar um arquivo pinch.json na raiz do projeto Pra ele dizer qual é o preset, por default, Largo.

**[02:17]** Posso simplesmente criar esse preset aqui. Vamos lá. Vamos rodar aqui o pinch. Antes de rodar o pinch, vou fazer exatamente o que está mandando aqui. Normalmente, eu não faço isso. Criar esse preset, que ele já pega por default. Vou entrar aqui no pinch. Então, pinch é pinch. pinch.json Aqui, a gente coloca o preset. Perfeito. E agora, eu posso simplesmente rodar. Que ele vai pegar o nosso preset. Vê que eu podia utilizar, digamos, o gpsr12. Mas aqui, ele vai pegar específico pro Largo. Utilizando, novamente, o gpsr12. E agora sim, a gente roda o nosso vendor bin pinch. Então, volta aqui. Vamos no ctrl-j.

**[03:03]** Entra no terminal. E se prepara. Antes de fazer isso, é só fazer a instalação. Fazer o commit. Beleza. E agora sim, eu vou rodar a ferramenta. Veja que está corrigindo muitas coisas. Então, todos os arquivos estão corrigindo aqui. Veja que tem muita mudança. E agora, nós podemos verificar. Veja aqui, o nosso próprio domain que eu tinha dito. Ele melhora o que tiver que melhorar. Ou seja, a questão de espaçamentos. Aqui, ele não colocou um void. Porque a gente pode ter um exception. Em muitos casos, não tivesse um exception nem nada. Não tivesse nenhum retorno. Não tivesse nenhuma chance de ter um exception. Ele colocaria um void ali. E aqui, a gente pode ver o que mudou.

**[03:51]** O nosso API adapter. Veja que tinha uma chave aqui. Que eu abri e fechei aqui. Ele jogou para baixo. Então, são mudanças simples. Vou pegar aqui o nosso RaptMQ Commander, por exemplo. Então, veja. Ele melhora o espaçamento. Podia deixar tudo junto. Então, são coisas simples. Mas, que fazem uma diferença gigantesca. Então, veja. Eu estou importando duas coisas do mesmo namespace. E deixando a mesma linha. A questão de functions. Beleza. Veja, ele corrigiu tudo aqui para a gente. O que eu posso fazer também? Vou em um ctrl-j. Vou pegar um php. Ação test. Para ver se tudo está ok. Não quebrou nada. O que é bem importante. Por isso que é importante ter a cobertura de teste. Então, pronto.

**[04:36]** Com isso, agora eu tenho a garantia que está tudo ok. Vamos fazer o nosso projeto agora. Em relação a código. Inclusive, eu te convido a verificar arquivo por arquivo. Verificar o que mudou. Mesmo para você ir pegando as técnicas e tudo mais. E validar o que realmente mudou. Então, veja. São coisas simples. Coisas que a gente acaba fazendo. Pelo menos, eu faço por default. Padrão. Eu praticamente achava isso mais interessante. Mas, as PCRs indicam que a gente deve fazer sim. Então, vamos seguir as boas práticas. E daí. São coisas simples. Muito simples. Mas, que fazem uma diferença bem interessante. É isso aí. E, bora para o nosso próximo vídeo.

---

← [Boas-vindas ao módulo de ci](../m39-ci/f338-m39-a01-boas-vindas-ao-modulo-de-ci.md) · [Criar processo de ci com github actions](../m39-ci/f338-m39-a03-criar-processo-de-ci-com-github-actions.md) →
