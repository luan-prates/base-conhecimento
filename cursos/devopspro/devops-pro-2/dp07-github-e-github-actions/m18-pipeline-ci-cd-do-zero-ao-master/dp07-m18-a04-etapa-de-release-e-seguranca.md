---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Pipeline CI / CD do Zero ao Master"
aula: 4
titulo: "Etapa de Release e Segurança"
duracao: "16:05"
status: transcrita
conteudo_id: 979
video_id: "3aacadce-edbd-4e45-88ae-fd0b6a98ce28"
temas: []
---

# Etapa de Release e Segurança

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Pipeline CI / CD do Zero ao Master](dp07-m18-pipeline-ci-cd-do-zero-ao-master.md)

← [Criação dos Testes](../m18-pipeline-ci-cd-do-zero-ao-master/dp07-m18-a03-criacao-dos-testes.md) · [Deploy](../m18-pipeline-ci-cd-do-zero-ao-master/dp07-m18-a05-deploy.md) →

## Transcrição

**[00:00]** Então, agora que a gente criou aqui a nossa etapa de qualidade, nós criamos aqui o nosso processo de QA, vamos agora fechar essa integração contínua, executando aqui essas etapas de qualidade também da nossa release. Porque a release já está pronta. A nossa release aqui já está sendo executada. Eu já estou criando aqui a nova versão da minha imagem. Mas aqui, junto na release, agora eu vou adicionar a verificação do meu Dockerfileile a análise do meu dockerfile e também fazer aqui a verificação de segurança aqui da minha imagem certo vou verificar aqui a qualidade da minha imagem beleza e aí para isso eu vou utilizar aqui deixa eu pegar esse carinha não deixou pegar ele aqui eu vou adicionar aqui na análise botar aqui ó nem me a análise do doc a e aí eu vou colocar o uses aqui o hadulint barra, opa, hadulint barra, tá certo, barra, hadulint traço action e aí eu vou botar aqui a versão

**[01:47]** v3.1.0 o que é esse radulint? o radulint é uma ferramenta utilizada para análise de dockerfile eu analiso, é uma ferramenta de link para dockerfile aqui analiso é uma ferramenta de lint para dockerfile aqui ó cadê opa padulhint cadê tá aqui aqui ó é uma ferramenta de lint para análise de dockerfile que eu consigo integrar no meu no meu GitHub action, então ele vai verificar se esse carinha aqui, se esse dockerfile aqui, ele tá seguindo as boas práticas. No meu curso de docker eu tenho lá um capítulo mostrando como funciona o Hadolint. Então aqui a gente basicamente vai integrar ele utilizando essa action. E aí o que eu vou fazer aqui? Eu vou passar aqui o meu Dockerfile pegando aqui o caminho.

**[03:06]** Certo? Dessa forma aqui. Tão simples quanto isso. Certo, pessoal? E aí agora eu vou executar. Ou melhor, eu vou deixar para executar ele depois. Porque agora a gente também vai fazer aqui o seguinte. porque agora a gente também vai fazer aqui o seguinte, junto com o meu rado lente aqui, eu preciso garantir a qualidade da minha imagem. Eu tenho que verificar se a minha imagem tem alguma vulnerabilidade, se tem algum problema, se está tudo seguindo também os padrões de qualidade que eu especifiquei. E aí, para isso, para garantir essa qualidade aqui da minha imagem, eu vou utilizar uma outra ferramenta que eu coloquei aqui, que é o Triv o Triv ele é utilizado deixa eu abrir ele aqui o Triv ele é utilizado para verificar a qualidade não só de imagens doc você pode utilizar aqui para VMs você pode utilizar aqui para sistema de arquivo kubernetes infraestrutura como código, utilizando o Terraform.

**[04:27]** Tem aqui o Terraform também, aqui em algum lugar. Terraform, Kubernetes. Você pode utilizar ele aqui, um Helm também. Então, você pode utilizar de diversas formas. Aqui, no caso, a gente vai fazer o scan de vulnerabilidade da nossa imagem. E um outro ponto muito importante. Certo? Aqui no caso a gente vai fazer o scan de vulnerabilidade da nossa imagem. E um outro ponto muito importante, eu vou listar todas essas vulnerabilidades no GitHub. Então agora eu vou fazer isso aqui. Eu vou adicionar essa action. A primeira action que eu botei aqui do Hadwin, eu coloquei aqui no início, que eu quero verificar o Dockerfile antes de fazer a construção aqui da minha imagem. Deixa eu até botar aqui separado. Vou botar aqui uma linha aqui para separar. Eu coloquei esse cara aqui antes. A verificação de segurança eu vou botar depois.

**[05:15]** Eu vou botar uma action de verificação depois que eu construí a imagem. Porque eu vou escanear a minha imagem. Então, coloco aqui. E aqui eu vou executar o triv certo vou botar aqui para executar o meu triv ok e aí agora eu vou definir o uso dessa action é que no caso é a aquc, deixa eu até pegar ele aqui, vou mostrar aqui para vocês aqui foi o Hadolint, aqui eu vou botar o Triv, vouocs e a Ecosystem eu consigo botar CICD e eu consigo integrar aqui com o GitHub Actions e mostra a Action que eu posso fazer essa integração, vou? utilizar esse carinha aqui, certo? então vamos lá pegar aqui papapá cadê meu arquivo aqui então agora eu boto aqui ó é aqua security barra triv traço action e boto aqui o arroba 0.23.0 certo?

**[06:56]** e aí eu vou vir aqui o if scan type coloco aqui scan escamType como image, opa, bota aqui, image, vou definir aqui o imageRef ref como a minha imagem que eu acabei de criar, certo? Vou botar aqui o image ref, certo? O format, o output aqui da minha saída, eu vou botar size. E aí, depois você vai ver por quê. Vou gerar aqui a imagem de output, ou melhor, o arquivo de output e aí eu vou botar triv.docresult.paris e aqui eu vou botar a severidade, qual a severidade que eu quero que a análise e aí eu vou pegar aqui da documentação tá que é melhor novo eu vou fazer vou fazer cagadinho na hora de copiar aqui deixa eu pegar e aqui da documentação e a botar aqui todos esses carros que eu tô usando aqui, todos esses recursos eu vou colocar aí na plataforma até aqui ó mostrar aí o que eu estou utilizando aqui beleza ok e agora é que para o pulo do gato

**[08:53]** aqui eu escaneei a minha imagem só que o resultado do scan tá aqui ó tá aqui né agora que que eu vou fazer eu vou pegar uma nova action aqui e aí eu vou fazer o seguinte upload do arquivo priv para o github e aí que que eu vou? eu vou definir aqui o use e eu vou utilizar aqui um recurso chamado uploadSarif eu vou subir aqui ou melhor vou utilizar action aqui é codeql action barra upload-sarif certo pra que pra subir esse resultado aqui esse output lá pro meu git loader e aí eu venho aqui né vou criar uma categoria pra que isso Para eu saber quais são as vulnerabilidades que ele achou.

**[10:09]** Aqui, ó, catégoria docker result. E aí eu boto aqui, ó, salife file. E aí eu pego aqui o arquivo. Certo? Tão simples quanto isso. E aí o que vai acontecer? Agora, junto aqui com esse upload do arquivo, eu vou botar no meu GitHub aqui esse arquivo. Eu venho aqui, subo, vamos lá, priv, e aí eu subo esse caso vamos lá e aí eu venho aqui ele vai executar certo?

**[11:04]** beleza beleza tá fazendo aqui o processo de build ele vai fazer aqui todo o processo e vamos acompanhar fazer aqui todo o processo e vamos acompanhar. Por quê? Porque agora ele vai fazer o scan de qualidade da minha imagem e vai me mostrar aqui em Security. Eu vou conseguir ver quais são as vulnerabilidades da minha imagem. E aí, é claro, eu posso barrar, caso tenha ali alguma vulnerabilidade, eu posso subir aqui para o relatório para eu poder verificar depois, ou eu posso simplesmente, dependendo do nível de severidade, bloquear ou não.

**[12:02]** Ah, putz, falhas leves, falhas que são baixas pode passar não falha crítica você barra eu posso fazer esse controle também aqui no caso eu não vou barrar eu poderia vir aqui na própria documentação aqui do triv eu poderia vir aqui quer ver eu poderia vir aqui e barrar esse cara. Quer ver? Aqui na documentação, ele tem exit code. Caso dê algum problema, eu posso botar aqui o exit code como 1. E aqui embaixo, eu tenho como também definir, cadê aqui a documentação aqui na tabela, eu posso botar aqui o exit code, posso botar aqui o tipo de vulnerabilidade, certo?

**[12:54]** E aqui, cadê aqui, cadê, cadê, cadê, cadê, cadê? Deixa eu pegar aqui, tá aqui exit code. Ah, tá aqui, é code, ah, tá aqui, ó, é no exit code mesmo, ó, ele vai fazer um exit, né, ele vai executar o exit code quando achar uma vulnerabilidade, aí eu boto aqui o exit code como 1, e aí ele, se der erro, ele vai dar ruim ali, e aí ele não continua a pipeline, ali no caso eu não coloquei, aí, ó, tá fazendo aqui a criação da release ai tá fazendo o build push no caso aqui ó o o triv cadê não aqui o rado lindt ele passou tá vendo aí passou aqui ó tá? mas poderia também não ter passado se eu pegar ali e botar um latest ele iria barrar tá?

**[13:54]** então isso é importante pra você garantir a qualidade da sua release, certo? deixa ele terminar. Beleza. Vamos lá, deixa ele fazer aqui o upload. cadê cadê cadê cadê tá aqui no meu arquivo aqui vai executar aqui agora já foi deixa eu pegar aqui a action já foi aqui ó ele executou mas no caso aqui, ele subiu as vulnerabilidades que tem aqui no meu projeto. Eu tenho aqui algumas vulnerabilidades que eu tenho que tratar depois, ou posso bloquear, tem algumas vulnerabilidades críticas e por aí vai então eu decido se vai ou não então aqui ó por exemplo mostra aqui ele me dá o link para falar sobre a vulnerabilidade né e aí me ajuda inclusive como resolver certo então dessa forma aqui a gente conseguiu montar a nossa pipeline CI de integração contínua, fazendo todos esses processos de scan de vulnerabilidade, fazendo aqui a verificação da minha sintaxe e tudo mais.

**[15:41]** Beleza? táxi e tudo mais, beleza? Então agora eu tenho uma pipeline CICD aqui pronta garantindo as boas práticas de segurança para o meu projeto. E caso algo falhe ele vai barrar e não vai subir ali para o meu código, ou melhor, para o meu projeto, beleza?

---

← [Criação dos Testes](../m18-pipeline-ci-cd-do-zero-ao-master/dp07-m18-a03-criacao-dos-testes.md) · [Deploy](../m18-pipeline-ci-cd-do-zero-ao-master/dp07-m18-a05-deploy.md) →
