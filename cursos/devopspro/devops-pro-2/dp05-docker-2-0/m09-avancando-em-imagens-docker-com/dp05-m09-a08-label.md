---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Avançando em imagens Docker com Dockerfile"
aula: 8
titulo: "LABEL"
duracao: "02:54"
status: transcrita
conteudo_id: 491
video_id: "19f86c13-bccb-4ff3-b083-eceecffde67a"
temas: []
---

# LABEL

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Avançando em imagens Docker com Dockerfile](dp05-m09-avancando-em-imagens-docker-com.md)

← [ADD](../m09-avancando-em-imagens-docker-com/dp05-m09-a07-add.md) · [ENV](../m09-avancando-em-imagens-docker-com/dp05-m09-a09-env.md) →

## Transcrição

**[00:00]** Muitas vezes é importante também você ter alguma informação em relação à imagem que você está construindo. Por exemplo, ter o contato de quem construiu, deixar o e-mail, o telefone, alguma informação adicional, ter metadados de informação na sua imagem. E aí, putz, o que você vai fazer? Você vai colocar aqui um comentário dentro do seu Dockerfile? Não, você vai utilizar você vai colocar aqui um comentário dentro do seu dockerfile não você vai utilizar um recurso chamado label a label ela nada mais é do que colocar aqui um elemento chave valor onde você vai ter alguma informação referente a essa imagem posso por colocar aqui é o contato e botar aqui o meu e-mail botar Fabrício arroba gmail.com e aí fica essa informação direto na minha imagem é importante o seguinte a label ela não cria camada de file system para ser empilhada na construção dessa imagem ela entra como um metadado nessa imagem então se eu executar aqui a construção na minha imagem aqui todo opa fiz aqui errado mas todo o processo de construção aqui ele não vai gerar camada de file system eu ad adicionei aqui, inclusive você vê que ele utilizou aqui o cache e nem aparece aqui a label.

**[01:31]** Em momento nenhum a label aparece aqui no processo de construção. colocar aqui o Ubuntu traço clou e verificar aqui as informações da minha imagem aqui pera aí deixa eu ver aqui ó e labels eu vou ter a informação você vê tem contato Fabrício ponto Fabrício arroba gmail.com e tem também aqui as informações referentes à imagem do Ubuntu. Então, eu herdo também as labels da imagem que eu estou utilizando como base. Mas, basicamente, o label vai adicionar aqui elemento chave valor com informações da sua imagem.

**[02:16]** E aí, ah, eu quero colocar vários. Beleza, você vai pegar e vai colocar aqui vários labels. Você pode botar aqui, sei lá, versão, botar aqui, sei lá, 1.1, enfim. Você pode colocar aqui a informação, construir aqui a imagem, deixa eu fazer aqui o build novamente, e aí eu faço um inspect, aí eu vou ter mais uma label aqui, ó, contato, vou ter a versão. Então, são informações que você vai colocar vinculadas diretamente a imagem não vai ficar aqui só no docker file vai ficar direto na sua imagem

---

← [ADD](../m09-avancando-em-imagens-docker-com/dp05-m09-a07-add.md) · [ENV](../m09-avancando-em-imagens-docker-com/dp05-m09-a09-env.md) →
