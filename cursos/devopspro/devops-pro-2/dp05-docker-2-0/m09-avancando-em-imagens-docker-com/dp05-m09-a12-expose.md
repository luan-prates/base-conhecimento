---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Avançando em imagens Docker com Dockerfile"
aula: 12
titulo: "EXPOSE"
duracao: "06:36"
status: transcrita
conteudo_id: 495
video_id: "bda5c14c-9a77-40b4-9a7d-3a7e75c469b1"
temas: []
---

# EXPOSE

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Avançando em imagens Docker com Dockerfile](dp05-m09-avancando-em-imagens-docker-com.md)

← [ARG](../m09-avancando-em-imagens-docker-com/dp05-m09-a11-arg.md) · [USER](../m09-avancando-em-imagens-docker-com/dp05-m09-a13-user.md) →

## Transcrição

**[00:00]** O expose você vai utilizar para deixar claro a utilização de uma porta específica no seu container. Por exemplo, eu vou mudar aqui a configuração, a criação desse container para utilizar aqui o Ubuntu e fazer a instalação do Nginx. Ah Fabrício, mas antes a gente utilizou lá uma imagem do Nginx. Sim, esse cara aqui eu só vou usar para demonstrar. Então, aqui eu vou fazer o seguinte. Eu vou executar aqui o run apt update. Igualzinho que a gente fez antes com o curl. E vou colocar aqui também o apt install Nginx. Para instalar aqui o Nginx botar aqui o yes e vou fazer aqui o processo de execução ou melhor de construção da minha imagem vou colocar aqui beleza ele vai fazer aqui o build vai criar ali vai fazer a instalação do nginx na minha imagem e assim que ele terminar eu vou executar o meu container aqui com o Nginx na imagem já instalado e aí é aqui no caso como eu vou utilizar o Nginx eu teria que colocar um port bind fazer fazer ali um publish da porta do meu container com a porta da minha máquina local.

**[01:29]** Então, vou fazer lá, igual a gente fez antes, porta 8080 aqui da minha máquina com a porta 80 aqui do container. O Nginx roda na porta 80. Executo aqui esse cara, ele vai estar aqui rodando, já está aqui disponível com o terminal habilitado e eu vou executar aqui o barra usr barra sbin barra nginx vou botar aqui menos g e aí botar aqui daemon off para eu executar esse cara aqui no meu container. Beleza! Então, dessa forma aqui, se eu vir aqui no meu browser, opa, e botar aqui localhost 8080, beleza, tá lá o Nginx rodando. Então, eu tô utilizando a porta 80 do meu container, mas, se eu vir aqui e executar o docker container s, ele mostra aqui que eu fiz o port bind, certo?

**[02:35]** E dessa forma, ele especifica que eu estou utilizando a porta. Mas vamos imaginar que eu execute esse cara sem fazer o port bind. Sem usar aqui o port bind. Dessa forma aqui. Como eu tinha feito antes. Se eu executar aqui novamente a listagem. Aqui, eu não tenho nada referente a porta. Não está claro que a porta 80 deve ser utilizada. E é ali que entra o expose. Para deixar claro, para declarar o uso de uma porta no meu meu container na minha imagem então eu coloco aqui ó junto com esse cara o expose 80 para dizer olha é esse container que vai ser criado ele vai utilizar a porta 80 então eu venho aqui do um criar deixa eu sair desse container deixa eu executar aqui novamente sem fazer o porte bind e aqui ó se eu instalar novamente opa cadê cadê a não construir? Eu não fiz a construção da imagem, eu simplesmente executei novamente.

**[03:48]** Deixa eu fazer aqui o build, aqui, ó, ele fez, e percebe uma coisa aqui, ó, ele, aqui no caso, deixa eu ver se eu salvei, salvei, mas aqui no caso, ó, ele também, aqui o expose, ele não cria camada de file system, ele não constróii mais uma camada na minha imagem ele também vai como metadado na minha imagem se eu vir aqui ó docker inspect e colocar o ubuntu show deixa eu ver aqui vamos ver aqui ó ele mostra exposed ports ele mostra aqui a porta que vai ser exposta agora sim, se eu executar aqui de novo ele vai criar o container e se eu listar aqui ele mostra a porta 80 sendo utilizada e um outro ponto muito importante é o seguinte se eu não fizer o port bind se eu não quiser fazer o "-p 808080 eu posso é o seguinte é eu não fizer o porte baile é que eu não quiser fazer ali o menos p80 80 80 eu posso fazer o seguinte eu posso executar de novo aqui um container e botar simplesmente um menos p maiúsculo dessa forma ele gera o publish de todas as portas que são expostas nesse container automaticamente se eu executar aqui ele cria de novo o container e se eu listar aqui o container olha lá que maneiro ele cria o publish o bind automaticamente é claro que ele vai pegar uma porta aleatória uma porta alta então se eu pegar aqui e mudar aqui ó colocar opa ah putz eu nãoando aqui na o o engine deixa eu colocar aqui ó vai dá certo, beleza menos g daimon off

**[05:46]** dessa, opa, aqui off, beleza executo tá aqui rodando, se eu vir aqui olha lá, funciona o engine x, então o expose ele não é ali um comando obrigatório ele vai funcionar ali com port bind tranquilamente se você especificar se você souber qual é a porta que é exposta mas é muito interessante vale a pena uma boa prática você colocar ele aqui na construção da imagem porque fica é explícito uso de uma porta naquela imagem, naquele container, fora que você pode utilizar aqui esse "-p", para ele criar o Publish automaticamente. Então, ele não é obrigatório, mas eu recomendo muito que você utilize.

---

← [ARG](../m09-avancando-em-imagens-docker-com/dp05-m09-a11-arg.md) · [USER](../m09-avancando-em-imagens-docker-com/dp05-m09-a13-user.md) →
