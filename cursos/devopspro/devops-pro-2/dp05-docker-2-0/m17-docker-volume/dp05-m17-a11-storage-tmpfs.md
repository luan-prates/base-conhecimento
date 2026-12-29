---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Volume"
aula: 11
titulo: "Storage tmpfs"
duracao: "06:58"
status: transcrita
conteudo_id: 533
video_id: "66d7d41e-365e-43ca-b23e-deda99dfa495"
temas: []
---

# Storage tmpfs

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Volume](dp05-m17-docker-volume.md)

← [Exemplo com Docker Volume](../m17-docker-volume/dp05-m17-a10-exemplo-com-docker-volume.md) · [Como criar algo funcional com o que aprendemos](../m17-docker-volume/dp05-m17-a12-como-criar-algo-funcional-com-o-que-aprendemos.md) →

## Transcrição

**[00:00]** Bom, legal, a gente falou então sobre o uso de volume utilizando o bind, deixa eu até colocar aqui, vai ficar melhor, utilizando o bind, onde eu faço ali a ligação entre um diretório do meu container com o diretório da minha máquina local. Eu utilizei aqui também o volume, onde eu peguei aqui e utilizei o volume gerenciado pelo docker onde o docker vai gerenciar o diretório e mapear no container no final das contas fica dentro também do file system mas é gerenciado pelo docker não por mim e agora quero falar com você sobre a última forma aqui de utilizar storage, de utilizar volume, que é o TempFS, o TMPFS, que é o Temp File System.

**[00:52]** Esse cara, ele é diferente do bind e do volume, por quê? Porque esse cara, ele fica em memória. Então, quando eu estou trabalhando com o Temp File System, eu estou trabalhando com dados quepFileSystem, eu estou trabalhando com dados que eles vão ser perdidos, certo? Mas o diretório do container está sendo mapeado na memória RAM. E isso acaba me dando muito mais velocidade quando eu estou trabalhando com o sistema de arquivo. Quando a gente trabalha com memória RAM, cara, é muito mais rápido do que quando a gente trabalha com memória ram cara é muito mais rápido do que quando a gente trabalha com disco então se você quer trabalhar com um volume com o storage onde eu tenha alto desempenho você pode utilizar o temp file system mas você vai perder essas informações como se você não tivesse mapeado o volume aqui o objetivo é performance e como é que você vai utilizar esse cara é muito fácil você vai utilizar aqui utilizando é o mount na opção mount no container então eu vou utilizar aqui docker container run utilizando aqui o it e você vai botar aqui ó o mount também na opa mount e aí o type você vai definir como temp file system certo dessa forma aqui e vai especificar aqui o target né onde eu vou botar aqui o diretório.

**[02:26]** Ah, Fabrício, mas poxa, e o source? O source não faz sentido você colocar, por quê? Porque vai estar em memória RAM, então o source é a memória RAM. Então você só define aqui o target, certo? E aí, mesma coisa. Ubuntu barra bin barra bash. A gente roda aqui, ah esqueci de botar aqui a imagem a tag ele vai dar erro ali porque eu também botei aqui um abchaves o colchete na verdade dou um ls aqui ó tá aqui ó barra app se eu entrar aqui no app é e f pode dar um touch aqui ela teste ponto txt beleza mas se eu der um exite aqui eu perco a informação então novamente você vai utilizar quando você precisa de alta performance quando você está executando aqui um container e você precisa de alto desempenho no file system sei lá, por exemplo, vamos botar aqui docker container run utilizando aqui o "-p 3306 que eu vou rodar aqui o mysql e aí, vou botar vou criar agora sem utilizar o mount eu vou especificar aqui o temp file system opa, tmpfs, e aí aqui eu boto barra var, barra lib, barra mysql. E aí aqui eu vou botar os parâmetros, a variável de ambiente, colocando aqui o "-z", botei aqui errado, no caso vai ser aqui, lib mais qr,

**[04:12]** e aí eu vou colocar aqui, sei lá, root. Pwd. E aqui eu coloco mysql. Executo. Ele vai rodar aqui novamente, né? Local. Só que agora utilizando o tempfs. Lembrando, isso aqui vai estar na minha memória RAM. Aí, beleza. Deixa eu abrir aqui já o debívia. Deixa eu ver se ele já está rodando aqui. Ah, eu não botei o "-d", mas não tem problema. Já está rodando aqui. Eu vou adicionar aqui o banco de dados.

**[04:58]** Mais que é L. E aí, aqui eu coloco a senha como root pwd. Certo? Vamos testar a conexão. Aqui eu coloco a senha como root pwd. Certo? Vamos testar a conexão. No caso, tem que mudar aqui. Para verdadeiro. Ok. Testo. Beleza. Concluí. Eu vou conseguir acessar. Posso criar aqui uma nova tabela. Certo? Vou colocar só assim, new table mesmo, aplicar, tem que botar uma coluna, criar uma nova coluna, beleza, tão simples quanto isso, aplicar, ok, certo, ele vai estar aqui Quando eu encerrar esse cara. Deixa eu abrir aqui um outro terminal.

**[05:48]** Docker container ls. Opa. ls. Está aqui. Quando eu matar esse cara. Docker container rm-f. Passando aqui. Olha lá. Ele matou aqui o meu container, certo? E se eu rodar esse cara novamente, apesar de eu estar usando aqui um volume mapeado, ele vai limpar aqui as informações. Por quê? Porque isso estava em memória RAM. Então, só utilize mesmo se você está buscando performance no acesso a esse diretório, que os dados vão ser perdidos. E além disso, além deles serem perdidos, o TempFS você não consegue compartilhar volume entre outros containers.

**[06:37]** Com o Bind e com o Volume você consegue, mas aqui você não vai conseguir, certo? Na maioria das vezes, você vai utilizar aqui o bind e o volume o tempfs são para casos muito específicos porque você não vai manter os dados você só realmente vai ter performance de I.O naquele diretório mapeado

---

← [Exemplo com Docker Volume](../m17-docker-volume/dp05-m17-a10-exemplo-com-docker-volume.md) · [Como criar algo funcional com o que aprendemos](../m17-docker-volume/dp05-m17-a12-como-criar-algo-funcional-com-o-que-aprendemos.md) →
