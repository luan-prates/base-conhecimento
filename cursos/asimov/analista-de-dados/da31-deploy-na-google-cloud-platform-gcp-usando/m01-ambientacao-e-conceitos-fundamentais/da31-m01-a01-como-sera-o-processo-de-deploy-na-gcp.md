---
tipo: aula
curso: "Analista de Dados"
disciplina: "Deploy na Google Cloud Platform (GCP) usando Cloud Run (projeto)"
modulo: "Ambientação e conceitos fundamentais"
aula: 1
titulo: "Como será o processo de deploy na GCP"
duracao: "02:56"
status: transcrita
conteudo_id: 1078
video_id: "e39f1ae2-a7b6-47df-97d0-418f01f54c86"
temas: []
---

# Como será o processo de deploy na GCP

[Analista de Dados](../../00-analista-de-dados.md) › [Deploy na Google Cloud Platform (GCP) usando Cloud Run (projeto)](../da31-deploy-na-google-cloud-platform-gcp-usando.md) › [Ambientação e conceitos fundamentais](da31-m01-ambientacao-e-conceitos-fundamentais.md)

[Instalando o Windows Subsystem for Linux (WSL)](../m01-ambientacao-e-conceitos-fundamentais/da31-m01-a02-instalando-o-windows-subsystem-for-linux-wsl.md) →

Material: <https://drive.google.com/file/d/1y1iGIKKeObPYjzcp0dl61a-HWUZhqb2c/view?usp=sharing>

## Transcrição

**[00:00]** Bem-vindos, pessoal, a mais um projeto da Asimov Academy. Um projeto que vai ser voltado mais para a área do deploy, que é a área que a gente utiliza para poder expor as nossas aplicações na internet para que qualquer pessoa de outro computador, de outro lugar do mundo que seja, possa acessar através de um link, um link público na internet. Então, nesse projeto aqui, a gente vai abordar passo a passo cada etapa, cada tecnologia necessária para utilizar. A gente vai falar em utilizar máquina virtual, utilizar subsistema, utilizar Linux. A gente não vai precisar lidar com Linux, vocês vão ver que a gente vai fazer tudo passo a passo, explicadinho da melhor forma possível para entender e compreender.

**[00:46]** Não é nada impossível, nada complexo demais, é bem tranquilo, vocês vão ver. A gente vai falar sobre Docker, vai falar sobre Container, sobre tecnologias que a gente não tem muito costume de abordar aqui na plataforma, que a linha aqui da plataforma é voltada mais para o desenvolvimento de aplicativos e enfim. A área de deploy é uma área um pouco à parte, é um outro ramo, mas que a gente também vai abordar aqui para poder proporcionar para vocês esse conhecimento de vocês conseguindo expor as aplicações de vocês na internet também. Para poder colocar em portfólio, colocar em GitHub, expor para outras pessoas, mostrar, levar para uma pessoa no trabalho, agregar no trabalho. Enfim, tem muitas utilidades poder expor uma aplicação para que qualquer pessoa, a partir de um Linux, consiga acessar. Da mesma forma como está aqui na minha tela, essa minha aplicação é uma aplicação que eu escolhi, da minha escolha, você pode ver o meu logo da desenvolvida aqui, ele até não está bem encaixado aqui, mas vocês vão colocar a aplicação que vocês quiserem aqui, uma aplicação de desenvolvimento próprio de vocês, qualquer aplicação.

**[01:41]** Aqui eu só estou usando um exemplo que vocês vão ver, esse exemplo que eu estou utilizando, como eu fiz para utilizar ele ao longo da aula. E esse é um link público, vocês podem ver aqui, dentro do meu serviço que eu criei aqui na Google Cloud Platform, eu clicando nesse link aqui é o que está exposto a minha aplicação, não é só eu que tenho acesso a isso, qualquer pessoa que acessar esse link vai ter. Provavelmente se vocês tentarem acessar especificamente esse link, vocês não vão conseguir, porque no final do projeto eu vou derrubar esse serviço aqui, eu vou explicar melhor para vocês como é que funciona a questão do serviço, porque que não é interessante a gente deixar um serviço que não vai ser útil aberto para não ficar consumindo recursos e tudo mais. Então, é um projeto bem interessante, ele tem bastante tecnologia, bastante conhecimento envolvido, mas tudo vai ser explicado devidamente para que vocês consigam acompanhar da melhor forma possível sem ficar nada para trás.

**[02:30]** Então, espero que vocês gostem, espero que seja útil para vocês esse projeto, vocês agreguem mais um conhecimento aí para as ferramentas de vocês, para vocês terem essa oportunidade, essa possibilidade de expor aplicações. Então, até a próxima primeira aula do projeto, que a gente vai dar início ao desenvolvimento do projeto de Deploy na Google Cloud Platform, utilizando o Cloud Run especificamente. Até lá!

---

[Instalando o Windows Subsystem for Linux (WSL)](../m01-ambientacao-e-conceitos-fundamentais/da31-m01-a02-instalando-o-windows-subsystem-for-linux-wsl.md) →
