---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Primeiro Projeto de Pipeline"
aula: 2
titulo: "Ambiente"
duracao: "04:53"
status: transcrita
conteudo_id: 897
video_id: "3f3e85c8-833b-4574-919b-ac6f91f892e9"
temas: []
---

# Ambiente

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Primeiro Projeto de Pipeline](dp07-m05-primeiro-projeto-de-pipeline.md)

← [Introdução](../m05-primeiro-projeto-de-pipeline/dp07-m05-a01-introducao.md) · [Pipeline de CI](../m05-primeiro-projeto-de-pipeline/dp07-m05-a03-pipeline-de-ci.md) →

## Conteúdo

Link para o projeto de exemplo:
 https://github.com/KubeDev/primeira-pipeline-cicd

## Transcrição

**[00:00]** Para começar, o que eu vou fazer aqui? Eu vou mostrar para você o ambiente e quais são as tecnologias e o repositório que a gente vai utilizar. Então, para isso, deixa eu compartilhar aqui a minha tela. E nós vamos utilizar aqui como base esse projeto aqui, esse repositório que tá no GitHub Kubedev, certo? É o projeto primeira pipeline CICD. O link vai tá aí embaixo na plataforma pra você pegar aí e acessar aqui junto comigo e como esse projeto aqui, como esse repositório, ele é uma base, né? Ele é ali para gente trabalhar e criar nossa automação eu vou fazer o seguinte eu vou fazer um fork desse repositório para minha conta aqui de aulas de vocês para conta que eu tenho especificamente para dar aula para vocês se você tentar acessar aqui direto esse repositório e subir e código, você também não vai conseguir fazer.

**[01:07]** Então, recomendo que você faça aqui o mesmo processo que eu vou fazer, que é fazer o fork e que nada mais é do que fazer uma cópia desse repositório para a sua conta. E aí a gente vai ver que ele vai ter referência do repositório original e tudo mais. Então, para fazer aqui o fork, eu já falei lá no curso de Git e GitHub, mas vamos revisar. Para fazer o fork, eu vou vir aqui em cima, no canto superior direito, e clicar aqui em fork. Ele vai perguntar para qual conta, qual vai ser o owner desse fork. No caso aqui, eu só tenho essa minha conta aqui de aula, caso tivesse ali uma organização, tivesse mais contas, eu poderia colocar aqui e selecionar, e aí eu vou fazer aqui o fork, eu vou copiar só a branch main, que também só é aula que existe, e eu vou fazer aqui, ele vai levar um tempinho, normalmente ele fica aqui, você fazendo um refresh, ele vai levar um tempinho normalmente ele fica aqui você fazendo um refresh ele já aparece lá beleza já foi e aí o que aconteceu aqui ele fez essa cópia você vê que eu tenho aqui a mesma estrutura só que agora eu tô na minha conta aqui de aula e aqui você vê que ele mostra da onde esse repositório teve origem da onde esse cara veio que foi foi do Kubedev primeira pipeline CICD, certo? Então, aqui a gente já tem o repositório do projeto. Esse projeto aqui nada mais é do que um projeto escrito em Go, tá? É um projeto aqui mostrando um hello world, né? Simples assim, aqui ó, no ele vai mostrar que a aplicação exemplo nem road mais aplicação exemplo eu tenho aqui também

**[02:49]** é um um arquivo de manifesto por kubernetes na que a gente vai fazer o depoimento kubernetes eu tenho aqui também o doc file tudo que é necessário para fazer o depoimento dessa aplicação está aqui no meu repositório. Então, a gente não vai precisar pensar em nada em relação à criação da imagem, dockerfile e nada mais do que isso. Então, beleza. Criado aqui o repositório, tenho aqui tudo que é necessário. Agora, eu preciso também ter um ambiente kubernetes para fazer o deploy depois na além do código a gente vai subir para o docker hub eu preciso ter também aqui um um cluster kubernetes para isso eu aqui no caso vou utilizar a digitalocean que a gente utiliza bastante lá no curso de Kubernetes Aplicações.

**[03:46]** Eu mostro como criar esse cluster Kubernetes também na DigitalOcean lá. Qualquer dúvida, é só acessar a aula de Kubernetes Aplicações que você vai conseguir fazer numa boa. Mas se você tiver qualquer cluster Kubernetes no ambiente de cloud, no Azure, no Google, na AWS, você pode utilizar também. Eu recomendo que você use aqui o da DigitalOcean que ele é barato de criar, é fácil de configurar aqui, para o nosso objetivo aqui de criar a automação, ele é mais do que suficiente. Eu já tenho aqui um criado e a gente vai precisar depois pegar aqui o kubiconfig dele mas vamos deixar isso mais para frente não vamos fazer isso agora certo então basicamente você vai precisar desse repositório que vai estar aqui embaixo na plataforma vai estar o repositório base para você fazer o fork e o cluster kubernetes aqui na digital ocean, certo?

**[04:47]** Criado tudo isso aqui, a gente já pode criar a nossa pipeline de CI e CD.

---

← [Introdução](../m05-primeiro-projeto-de-pipeline/dp07-m05-a01-introducao.md) · [Pipeline de CI](../m05-primeiro-projeto-de-pipeline/dp07-m05-a03-pipeline-de-ci.md) →
