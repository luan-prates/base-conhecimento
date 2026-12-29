---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Fazendo um ambiente mais seguro"
aula: 6
titulo: "Docker Scout - Segunda correção da imagem"
duracao: "09:15"
status: transcrita
conteudo_id: 597
video_id: "8e7545d1-b2aa-4354-b652-35fd53ddefc2"
temas: []
---

# Docker Scout - Segunda correção da imagem

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Fazendo um ambiente mais seguro](dp05-m27-fazendo-um-ambiente-mais-seguro.md)

← [Docker Scout - Primeira melhoria na imagem](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a05-docker-scout-primeira-melhoria-na-imagem.md) · [Docker Scout - Pacotes e SBOM](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a07-docker-scout-pacotes-e-sbom.md) →

## Transcrição

**[00:00]** Vamos lá, o segundo passo aqui então é atualizar aqui os pacotes da minha aplicação Deixa eu até deletar esse carinha aqui que eu não vou subir ele, né? Mas aqui a parte do Dockerfile já tá tudo certo O problema tá aqui, ó, nas versões aqui dos pacotes E se eu verificar aqui, deixa eu ver aqui no terminal Vamos rodar aqui um recommendations pra ver se ele me dá alguma recomendação. Vou botar aqui versão 3, vou botar aqui versão 2, e aí vamos rodar esse carinha. Ele vai fazer aqui a comparação, vamos ver, beleza, ele fala aqui. E aqui, ele mostra a vulnerabilidade.

**[00:48]** Aqui ele está comparando... Ah, não, eu rodei aqui a comparação, mas vamos lá. Docker, Scout, Recommendations. Certo? E botar aqui... Opa, deixa eu botar aqui deixa eu botar aqui cube dev io barra imagem caótica opa, imagem caótica e aí eu boto aqui no caso v3 vamosoto aqui, no caso, V3. Vamos lá. Aqui, ele mostra pra mim a vulnerabilidade. Cadê? Cadê? Cadê? Cadê? Cadê?

**[01:35]** É a V3 que eu subi? Deixa eu ver aqui. É a V3. É a V3. Vamos lá. Ele mostra aqui. Deixa eu rodar de novo Aqui, ó Ele não me dá nenhuma recomendação Por questão da imagem Mas vamos rodar agora o seguinte Vamos rodar o CVE Opa Dele tá aqui CVEs E aqui, ó Ele já me mostra com mais detalhes. Ele me mostra as vulnerabilidades, que são duas, do Xpress e do QS. E ele mostra aqui quais são as versões afetadas. A 417.3, que no caso aqui, eu estou utilizando a 417.1. Então, está aqui no range, a 417.3, né? Que no caso aqui, eu tô utilizando a 417.1, né? Então, tá aqui no range, ó, 417.3 pra baixo, né?

**[02:30]** E aqui é a 6.7.0 pra cima, né? E a 6.7.3 pra baixo. Então, cara, pra resolver o problema, é só eu colocar uma versão Então, cara, para resolver o problema, é só eu colocar uma versão acima aqui das versões afetadas. Então, se eu colocar aqui uma versão mais atual, já funciona. Para isso, no Node, ele tem aqui um comando no npm. Se eu botar aqui um npm install, ele já me fala aqui sobre essas vulnerabilidades. E ele me mostra aqui o comando. Se eu utilizar o npm audit fixforce, ele já corrige isso para mim. Então, eu venho aqui. Aí, no caso, você tem que ver o que a sua linguagem de programação fornece em relação a isso.

**[03:20]** Mas o próprio Docker Scout já fala. Cara, bota uma versão acima dessa que ele mostra lá e está tudo certo. No caso aqui ele já faz automático para mim, bota 4.18 e aqui é 3.1.9. E aí se eu rodar aqui agora, por exemplo, CVS usando lá o fs, o diretório corrente e executar aqui. Olha lá, ele já diz para mim que eu não tenho vulnerabilidade. Como eu mostrei lá atrás, nos vídeos anteriores, eu posso fazer aqui com o sistema de arquivos. E ele já mostra aqui para mim. Então, eu já consigo aqui, antes de criar a imagem, garantir que eu não vou ter mais nenhuma vulnerabilidade. Então agora eu posso construir aqui minha imagem de novo.

**[04:08]** Usa aqui o comando docker build. Deixa eu dar um clear aqui. Vou pegar aqui e dar um clear. Aqui no caso, deixa eu dar um zoom aqui. E executar lá. Deixa eu fazer o seguinte. Eu vou botar aqui um history. Pegar aqui um grep com o build, e aí eu vou pegar aqui o comando, tá aqui, né? Beleza. Pego aqui o comando, boto aqui versão 4, executo, e agora eu tenho que estar zerado de vulnerabilidade vamos ver aqui vamos lá vamos ver vamos lá tá subindo aqui show de bola então agora ele subiu, vamos ver, vamos rodar aqui o scan com CVS aqui só aqui com a imagem o BDEV aí eu cismei com o Fabrício né, imagem caótica, vou botar aqui V4, se eu rodar, vamos ver o que ele vai me mostrar.

**[05:27]** Vamos ver. Olha lá, zero vulnerabilidade. Irado, gente. Irado, irado. Vamos agora ver aqui. Zero vulnerabilidade. Olha que bonito. Olha que bonito. Então, o você é percebe aqui fazendo essas correções é quando você tem vulnerabilidade na sua imagem você pode ter vulnerabilidade por conta da imagem base que aí pode ser uma vulnerabilidade a nível de sistema operacional que é utilizado na imagem, no caso distribuição, ou você pode também ter em relação aos seus pacotes. Então você precisa analisar aqui na ferramenta, no Docker Scout, e ao mesmo tempo ele vai ajudar bastante sugerindo imagens mas como você viu é o conhecimento que você tem em construção de imagens em distribuições Linux também vai fazer toda a diferença vai fazer você chegar ali no zero porque se eu deixasse simplesmente a sugestão ali do docker scout ia ficar aqui em 17 mas cara, como eu conheço, eu sei que quanto menos arquivos, melhor e tal, cara, mudei ali a distribuição e pum, zerei aqui a quantidade de vulnerabilidade.

**[06:54]** E aí, eu consigo agora utilizar minha aplicação em produção com muito mais tranquilidade. E é claro, lembrando, isso aqui é momentâneo, não tem vulnerabilidade agora constantemente o docker scout vai ficar ali escaneando a imagem e pode aparecer alguma vulnerabilidade e se eu vir aqui ó e overview eu consigo ver tudo isso num dashboard ela aí fala aqui no caso são as políticas a gente vai falar daqui a pouquinho aqui no caso no caso, as vulnerabilidades, no vulnerability strength. E, no caso aqui, ele não tem muita coisa, porque eu subi isso hoje, então ele não mostra. Mas se eu vir, por exemplo, aqui, na minha organização pessoal, o Fabrício Veronese, ele mostra aqui um histórico.

**[07:40]** Quanto eu tinha, aí quando caí, porque eu fiz alguma demo aqui que diminuiu, e aí subiu, porque eu utilizei lá novamente uma demo que tinha vulnerabilidade. Então, cara, você consegue ver aqui como é que está o desempenho em relação a detectar problemas, vulnerabilidades e as correções. Se estão aumentando, se estão diminuindo. Você consegue ter um controle, você consegue ter uma gestão em cima do software que você está entregando e agora, vamos fazer o último teste verificar se está tudo rodando bonitinho, se a aplicação está rodando docker container run deixa eu dar um ls primeiro, que já tem aqui uma imagem rodando, um container rodando, docker container rm- f, deleto aqui, vamos rodar esse cara, docker container run menos d, menos p, 8080, 8080, kubedev.io barra imagem caótica. Opa!

**[08:46]** Imagem caótica. No caso aqui vai ser a V4. Executa esse cara. Tá lá. Executou. Beleza. Agora vamos ver. Local host. 8080. Tá lá. Projeto rodando. Liso. Então conseguimos aí matar as vulnerabilidades agora vamos entender aqui outros recursos que o Docker Scout tem que ajudam bastante na gestão aí do seu software

---

← [Docker Scout - Primeira melhoria na imagem](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a05-docker-scout-primeira-melhoria-na-imagem.md) · [Docker Scout - Pacotes e SBOM](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a07-docker-scout-pacotes-e-sbom.md) →
