---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "CI"
aula: 3
titulo: "Criar processo de ci com github actions"
duracao: "04:13"
status: transcrita
conteudo_id: 10013
video_id: "3a1c4080-d294-4265-be01-7366fee5e183"
temas: []
---

# Criar processo de ci com github actions

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [CI](f338-m39-ci.md)

← [Usar o laravel pint](../m39-ci/f338-m39-a02-usar-o-laravel-pint.md) · [Boas-vindas ao módulo de logs com elk](../m40-logs/f338-m40-a01-boas-vindas-ao-modulo-de-logs-com-elk.md) →

## Transcrição

**[00:00]** Então, agora vamos efetivamente fazer o nosso processo de CI utilizando o GitHub Actions. Então, a gente vai fazer esse primeiro processo de CI aqui utilizando ele e vamos fazer ele de forma bem simples, bem simples mesmo, depois a gente vai melhorar esse processo. Então, primeiramente, a gente vai simplesmente deixar o GitHub rodar nossos testes, ou seja, rodar nosso process de continuous integration toda vez que recebe um novo push na branch main. É exatamente o que a gente vai fazer agora. Então, primeira coisa, vou ter certeza que eu estou realmente na branch main, no git branch, várias branches aqui que eu vou fazer backup para cada aula, está aqui, beleza. Então, realmente eu estou na branch main, maravilha. O próximo passo então, a gente vai vir aqui na raiz do nosso projeto, criar aqui um novo arquivo que vai estar dentro de .github, já que a gente utiliza o GitHub Actions, workflows, no plural, e o nome de, por exemplo, CI, CI.yml, beleza.

**[01:02]** Então, a gente vai trabalhar nesse cara aqui, para facilitar para a gente, o que nós podemos fazer? Eu vou lá no GitHub do nosso projeto, nesse projetinho aqui, está aqui o DevFullCycle, FullCycle3, Admin, Catálogo de Vídeos PHP, a gente pode vir aqui em Actions e eu vou utilizar esse Action o mais simples possível. Aqui ele tem vários workflows que ele traz para a gente, de acordo com o projeto, veja que ele trouxe aqui para mim uma chamada Larval, e eu vou utilizar essa daqui. Se não aparecer para você, você pode pesquisar aqui por Larval. Então, vamos em reconfigurar, só para pegar o arquivo, para ter como referência. Vou copiar tudo isso aqui, posso, sei lá, vou fazê-lo por aqui, só para a gente entender o que está acontecendo, esse processo aqui.

**[01:49]** Vou trabalhar apenas com o Push na BranchMain, então toda vez que a gente tiver um Push na BranchMain, ele vai rodar esse processo aqui, chamado CI, por exemplo, vou utilizar um Ubuntu Latest, aqui é simplesmente fazer um health check, vou utilizar aqui o PHP versão 8.1, que é a versão do nosso projeto, para testar, é importante testar na mesma versão do projeto, o nosso Dockerfile está com PHP 8.1. Aqui estamos fazendo o Checkout, com a versão 3, é importante segurar essa tag aqui. Criamos o nosso arquivo .env, bem simples, só de lendo aqui a gente entende o que acontece. Inclusive, aqui está dando até um nome para o nosso arquivo, criou, copiou o nosso arquivo .env, instalou as dependências, criou o nosso aqui, mudou as permissões, ou seja, deu permissão um full no diretório bootstrap cache, criou o nosso database com o SQLite, então criou o nosso arquivo para rodar o nosso banco de dados SQLite, e aqui por último para rodar nossos testes, setando a variável de ambiente dbconnect com SQLite, e passar no path onde está o nosso banco, e por último roda aqui um Vendor.bin.phpionit.

**[02:52]** Se você tiver utilizado, por exemplo, o PHP Test, que é muito bom também, aí você simplesmente passaria o binário aqui do PHP Test, então só isso e nada mais. Um workflow bem simples, e depois obviamente a gente vai melhorar isso, que é a primeira etapa. Então vamos fazer o commit disso aqui, vamos aqui de RCI, vamos publicar esse branch, volta aqui para o nosso GitHub, GitHub, workflows, vamos aqui em Actions, vê se deu certo, já está rodando aqui o nosso teste, vê se vai passar todo aquele workflow que a gente criou. Iniciando e vamos aguardar aqui.

**[03:46]** Como a gente fez um cobertor de testes bem legal, a gente garantiu bastante coisa aqui, obviamente a gente pode melhorar essa cobertura de testes, eu acredito que vai passar de primeira. A gente conseguiu passar de primeira, ainda mais em um projeto relativamente grande, com uma cobertura de testes bem grande, mas por justamente ter uma cobertura de testes grande, onde que garante que passa de primeira? E foi o que aconteceu, veja, passou de primeira. Acho isso lindo, maravilhoso, e fica até bonitinho aqui em nossos Actions, vê que está todo verdinho. Então é isso aí, e bora para o nosso próximo vídeo.

---

← [Usar o laravel pint](../m39-ci/f338-m39-a02-usar-o-laravel-pint.md) · [Boas-vindas ao módulo de logs com elk](../m40-logs/f338-m40-a01-boas-vindas-ao-modulo-de-logs-com-elk.md) →
