---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Compose"
aula: 14
titulo: "Merge"
duracao: "05:30"
status: transcrita
conteudo_id: 564
video_id: "656c4ce4-dd49-4474-9a78-5cee25ef1f80"
temas: []
---

# Merge

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Compose](dp05-m22-docker-compose.md)

← [Extends](../m22-docker-compose/dp05-m22-a13-extends.md) · [****Include****](../m22-docker-compose/dp05-m22-a15-include.md) →

## Transcrição

**[00:00]** A outra estratégia que eu posso utilizar aqui para combinar múltiplos arquivos de Docker Compose é utilizando o Merge. E o Merge, o nome mesmo já diz, né? Ele combina múltiplos arquivos de Compose. Por padrão, eu posso utilizar aqui dois arquivos. Onde eu coloco aqui o Compose com o original, com a base para a criação da minha stack. Então, eu vou fazer aqui uma alteração. Eu vou voltar aqui com o nosso kubenews aqui para o arquivo original. Certo? Aqui está identado certinho. E agora, eu posso ter também, além do compose que vai ser a minha base, eu posso ter, deixa eu pegar aqui para renomear, eu posso ter, deixa eu pegar aqui para renomear, eu posso ter o Compose Override.

**[00:50]** O que é o Override? Ele vai pegar as configurações originais aqui do meu projeto e vai substituir ou incluir em relação à base. Então, por exemplo, eu tenho aqui o Kubi News com a imagem Fabrício Veronese Kubi News. Ou melhor, com o Kubi Dev IO Kubi News. Mas, digamos que na versão final eu quero incluir aqui, já ia pular aqui o Kubi News, mas eu quero colocar aqui a mesma coisa que eu fiz antes. Eu quero colocar aqui a imagem como Fabrício Veronese e o Web Kubinios. Eu posso fazer dessa forma. Se eu simplesmente executar o Compose sozinho, ele vai executar aqui com o Kubinios da forma original aqui com o Kububnews da forma original aqui com o kubedev.io.

**[01:47]** Agora, se eu executar combinado, ele vai sobrescrever aqui o nome da imagem para Fabrício Veronese kubnews. Então, por exemplo, eu posso vir aqui, né? Deixa eu botar aqui o compose config. Se eu executar, ele vai estar, ó, Fabrício Veronese cube news v4 inclusive aproveita aqui a variável de ambiente mas eu posso ir além tá eu não preciso simplesmente sobre escrever uma configuração aqui com a imagem eu posso por exemplo adicionar aqui portas extras que eu vá utilizar como por exemplo digamos aqui que eu tô utilizando lá a 8080 vamos supor que eu preciso no ambiente de produção a porta 8181 também fazer um bind com duas portas fazendo isso aqui ele vai combinar os dois valores. Se eu executar aqui agora o config, olha lá, ele adiciona a 8080 e a 8181.

**[02:52]** Ele não só faz a troca, mas ele também faz a adição. Se eu colocar aqui parâmetros adicionais, ele vai adicionar também, não só sobrescrever. Ah, Fabrício, mas eu não quero utilizar esse padrão aqui com Compose e Compose Override. Não tem problema, você pode fazer o seguinte, você pode colocar aqui um homolog, Compose Homolog, certo? E aí, deixa eu colocar aqui também uma versão aqui nova, ou então uma alteração, uma ação aqui nova ou então uma alteração colocando aqui novamente o Fabrício Veronese e aqui o web Kubnews salvando aqui e agora eu vou fazer o seguinte eu vou executar aqui da mesma forma só que se eu colocar aqui o config, ele só vai pegar, cadê?

**[03:46]** O kubedev e kubenews, porque não está seguindo o padrão do override. Então, aqui, o que eu vou ter que fazer? Eu vou junto com o compose colocar o "-f", e aí eu coloco aqui o compose e emul. Passo aqui mais um arquivo, que aí eu estou dizendo dizendo, olha faz essa combinação aqui para mim de arquivos de compose e aí se eu colocar aqui o config aí sim, olha lá aí faz o merge e sobrescreve as configurações Fabrício Veronese WebCubeNews V4, aqui 8080 aqui 8181 adicionando também a porta. E aí, não só o config vai funcionar, como também vai funcionar aqui o up-d, onde ele vai fazer aqui a alteração.

**[04:38]** Novamente, ele cria aqui container orphan, porque eu alterei aqui a configuração, né? Mas é kubenewsweb, tá? Como kubenews, kubenews. Então, eu executo aqui novamente, colocando o remove órfãos, certo? Executo aqui e ele vai remover esse carinha para mim. Aí vamos ver se vai funcionar, né? O outro, a configuração tinha dado ruim, mas agora tem certeza que vai rodar. Não deveria ter tanta certeza, mas vamos ver aqui. ls docker-compose-ls docker-container-ls rodando, se eu vir aqui então agora, tá lá, beleza.

---

← [Extends](../m22-docker-compose/dp05-m22-a13-extends.md) · [****Include****](../m22-docker-compose/dp05-m22-a15-include.md) →
