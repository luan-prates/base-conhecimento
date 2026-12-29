---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Tracing com Jaeger"
modulo: "Instalação"
aula: 1
titulo: "Instalação com Docker"
duracao: "05:32"
status: transcrita
conteudo_id: 230
video_id: "2e677f1f-8b5b-4bde-8632-30296dc3b486"
temas: []
---

# Instalação com Docker

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Tracing com Jaeger](../dp11-tracing-com-jaeger.md) › [Instalação](dp11-m02-instalacao.md)

← [Introdução ao Jaeger](../m01-introducao/dp11-m01-a02-introducao-ao-jaeger.md) · [Instalação no Kubernetes - All in One](../m02-instalacao/dp11-m02-a02-instalacao-no-kubernetes-all-in-one.md) →

## Transcrição

**[00:00]** Bom, então agora que você sabe o que é Tracing, sabe o que é o Jager, vamos começar a instalar o Jager nos ambientes e colocar esse cara para funcionar e ver como é que tudo funciona. Eu vou mostrar a forma de instalação com o Docker e com o Kubernetes. A instalação com o Docker, eu sugiro que você utilize no seu ambiente local, para que você faça os seus testes, para que você faça os seus boxes, para que você tenha um ambiente muito rápido rodando na sua máquina e consiga ter eficiência no desenvolvimento. Agora, se você for usar em produção, por favor, utilize o Kubernetes, não vai fazer cagada e colocar essa solução aqui do Docker em produção, não faça isso. Por quê? Porque essa solução aqui do Docker em produção, não faça isso por que? essa solução que eu vou mostrar com o Compose é aquela solução do Jager que roda em processo único onde eu não tenho escala e eu também tenho ele utilizando o database em memory então eu não vou ter nem acesso a persistência desses dados se morrer a minha instância do container já era, vai embora então não faça isso você sabe que o container é efêmero, ele nasce e morre a qualquer momento, então não vai perder os seus dados, vai botar em produção?

**[01:15]** coloca no kubernetes, quer testar também o kubernetes com k3d com k3s pode fazer também, mas o dock é a solução aqui mais rápida para ter o seu ambiente o IEager certo então vamos utilizar aqui o IEager nosso ambiente docker com compose abrir aqui o vs code ao mesmo tempo que deixa eu fazer aqui um touch docker compose.yml para criar aqui o meu arquivo beleza tá aqui e eu vou colocar aqui o meu compose lembrando botar aqui a versão nessa imagem a última versão não vou deixar o latest não para versionar isso aqui que vai que sai uma versão mais recente quebra tudo vamos colocar aqui a tag bonitinho seguindo boas práticas aqui ó 1.28 certo e agora eu vou expor aqui as portas que estão aqui 5775

**[03:09]** barra UDP eu vou colocar junto aí da plataforma a tabela do que significa cada porta certo vou colocar embaixo na plataforma a tabela da documentação. 16832, 16686, certo? Aqui eu vou botar 14268.

**[03:59]** E agora eu vou botar a 9411. Beleza? Certo? Está aqui. e agora eu vou botar a 9411 beleza certo aqui e agora eu vou subir esse cara compose up menos d ele vai fazer o pull da imagem e rodar ele aqui no meu ambiente aqui ó, já tá rodando deixa eu ver aqui ó docker container ls tá aqui ó, rodando no meu ambiente, certo? e agora vamos acessar aqui ver se pelo menos tá tudo rodando certinho a gente não vai colocar junto com a aplicação mas vamos ver se tá tudo funcionando 686 Está aqui Agora eu tenho o meu Jager Funcionando aqui Utilizando o container doc Daqui a pouco ele até começa a aparecer Aqui alguns serviços Já está aqui funcionando Dele mesmo O tracing do Jager Query Daqui a pouco a gente vai ver Também com a nossa aplicação Mas a instalação foi feita com sucesso vamos partir agora para a instalação do Kubernetes

---

← [Introdução ao Jaeger](../m01-introducao/dp11-m01-a02-introducao-ao-jaeger.md) · [Instalação no Kubernetes - All in One](../m02-instalacao/dp11-m02-a02-instalacao-no-kubernetes-all-in-one.md) →
