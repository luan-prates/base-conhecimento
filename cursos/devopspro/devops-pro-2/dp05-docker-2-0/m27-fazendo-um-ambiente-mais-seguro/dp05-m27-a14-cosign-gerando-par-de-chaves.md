---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Fazendo um ambiente mais seguro"
aula: 14
titulo: "****Cosign - Gerando par de Chaves****"
duracao: "03:48"
status: transcrita
conteudo_id: 605
video_id: "5c759da0-374f-4244-af77-c1ff093957de"
temas: []
---

# ****Cosign - Gerando par de Chaves****

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Fazendo um ambiente mais seguro](dp05-m27-fazendo-um-ambiente-mais-seguro.md)

← [Assinatura de Imagem - Introdução](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a13-assinatura-de-imagem-introducao.md) · [Cosign - Assinatura de Imagem](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a15-cosign-assinatura-de-imagem.md) →

## Transcrição

**[00:00]** Bom, a primeira coisa que você vai ter que fazer é a instalação do Cosign no seu ambiente. Você pode colocar ele também no seu ambiente de pipeline, você pode fazer aí a construção e assinatura da sua imagem de diversas formas. Mas você tem que ter o Cosign instalado no seu ambiente. Aqui tem a página de instalação que vai estar aí embaixo, aqui no vídeo. Eu vou colocar aí no vídeo para vocês fazerem a instalação que vai estar aí embaixo, aqui no vídeo. Eu vou colocar aí no vídeo para vocês fazerem a instalação. Ele roda aqui em diversos ambientes diferentes e aí depois de fazer a instalação, aqui no terminal, você vai ver que eu tenho aqui, opa, deixa eu ver aqui, não tem aqui instalado. Deixa eu fazer aqui a instalação então dele.

**[00:45]** É bom que vocês já veem aqui como é que faz a instalação. No caso aqui, eu tenho o ambiente Ubuntu. Então eu vou utilizar aqui o dpkg. Vocês podem utilizar aqui qualquer um deles. Eu venho aqui e executo. Ele vai fazer a instalação aqui para mim. É o segundo que eu não tenho aqui instalado. Eu estava achando que tinha. Mas, beleza. Aqui, ó, está instalado. Se eu ver aqui agora, o cosine está instalado. E aí, o próximo passo para fazer aqui a assinatura da imagem é ter justamente aqui, ó, o meu parte-chave. A minha chave .key e a minha chave .pub, que vai ser a minha chave .key e a minha chave .pub, que vai ser a minha chave privada e a minha chave pública, falando aqui mais ou menos como se fosse um acesso a SSH.

**[01:33]** Então, eu vou criar aqui o meu par de chaves. Para isso, eu vou utilizar o comando cosine generate key pair. Aqui, ele vai gerar o par de chaves, ele vai uma senha eu vou colocar aqui a senha você pode colocar uma senha ou não mas é bom você coloca uma senha e aí ele criou aqui ó a chave privada e a chave pública se eu der um ls aqui ó a minha chave pública e a minha chave privada. Se eu abrir aqui com o VS Code, eu consigo ver também. Posso até deletar aqui esse arquivo .dev, que ele adiciona aqui no processo de instalação.

**[02:20]** E aqui, eu tenho a chave privada e aqui a minha chave pública. É importante guardar essas chaves. Não preciso nem dizer. É igual o acesso via SSH. Você precisa armazenar essas duas chaves em locais seguros. Então, geradas as duas chaves, eu consigo fazer aqui a assinatura. Mas, tem um detalhe importante. Aqui, por padrão, ele cria dessa forma. cosine.pub e cosine.key. Eu posso também alterar isso aqui. Eu posso gerar aqui outras chaves, outro par de chaves adicionando aqui também o output key prefix. Opa, key prefix aí eu dou um outro prefixo para a chave eu dou um outro nome para a chave eu posso botar aqui, minha chave certo? se eu botar dessa forma, ele vai pedir senha de novo aqui no caso, eu vou botar uma senha qualquer também, que eu não vou utilizar esse cara se eu olhar aqui, eu tenho mais duas chaves a minha chave .key e a minha chave .pub, certo?

**[03:28]** Aí você pode utilizar tanto o cosine e tal, mas você tem que guardar essas duas chaves, você pode colocar o nome ou não. Aqui no caso, eu vou remover essa minha chave aqui, porque a gente vai utilizar esse do cosine mesmo, certo? Então, agora que eu tenho o par de chaves, vamos ver como assinar a imagem.

---

← [Assinatura de Imagem - Introdução](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a13-assinatura-de-imagem-introducao.md) · [Cosign - Assinatura de Imagem](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a15-cosign-assinatura-de-imagem.md) →
