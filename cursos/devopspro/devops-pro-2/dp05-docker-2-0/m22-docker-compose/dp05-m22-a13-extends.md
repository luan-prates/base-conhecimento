---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Compose"
aula: 13
titulo: "Extends"
duracao: "08:31"
status: transcrita
conteudo_id: 563
video_id: "701a9a1b-ee6f-4d83-a3ea-fc793bda0230"
temas: []
---

# Extends

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Compose](dp05-m22-docker-compose.md)

← [Múltiplos composes](../m22-docker-compose/dp05-m22-a12-multiplos-composes.md) · [Merge](../m22-docker-compose/dp05-m22-a14-merge.md) →

## Transcrição

**[00:00]** Vamos começar aqui com o Extend. O Extend me dá a possibilidade de reaproveitar um serviço inteiro. Eu tenho ali declarado um serviço, um container, um arquivo e eu posso importar, meio que importar ele e estender em um outro Compose. Deixa eu mostrar na prática que fica muito mais claro. Eu vou fazer aqui um exemplo com o service do kubnews eu vou colocar ele aqui separado em um outro arquivo vou colocar aqui por exemplo é kubnews certo é ponto compose opa ponto compose dessa forma forma aqui ponto e amo certo e aí o que vai rolar eu vou pegar aqui o cubinil e vou tirar ele daqui vou colocar ele aqui direto no meu no meu outro arquivo cubnews-compose. E aí agora o que eu vou fazer? Aqui no meu compose-py, vamos dizer assim, onde eu vou ter todos os composes declarados, ou melhor, todos os services declarados aqui nesse compose, eu vou fazer o seguinte, eu vou declarar o uso aqui de um serviço, de um container, mas eu não vou nem colocar o nome dele de cubews, eu vou colocar o web, porque acaba que é uma aplicação web mesmo, então está tudo certo, mas eu vou declarar ele aqui como um serviço, um container que eu vou chamar de web e eu não preciso copiar esse cara aqui e colar direto no meu compose. Aqui, novamente, eu posso simplesmente vir aqui e fazer aqui o extends, né?

**[01:54]** Falar que eu vou utilizar aqui o recurso de extends e definir aqui o arquivo como o ponto barra, como é que é o nome? Cube News. Deixa eu pegar aqui, renomear, que vai ficar mais fácil. Pegar aqui o nome certinho, para não dar ruim. Coloco aqui o nome do arquivo. E aí, eu falo qual serviço que eu quero reaproveitar. Eu posso, por exemplo, utilizar o mesmo arquivo e reaproveitar vários services. Mas aqui eu preciso especificar que eu quero utilizar o service que no caso está como kubenews, kub underscore news. Eu vou utilizar esse carinha aqui.

**[02:40]** E aí dessa forma, quando eu executar agora esse compose, aqui. E aí, dessa forma, quando eu executar agora esse compose, ele vai pegar todas as definições do service kubenews, ou melhor, do service aqui, web, lá do kubenews. Ah, faltou aqui, inclusive, né? Faz certo, dá certo. A definição aqui de services. Colocar aqui, senão dá errado. Inclusive, ele vai pegar todas as configurações, todas as variáveis, vai pegar aqui e vai funcionar tudo como se fosse um arquivo só. Se eu vir aqui, deixa eu... inclusive vou alterar aqui, vou fazer o seguinte, eu vou matar esse desenho aqui e eu vou colocar aqui só como o ponto env, para a gente já pegar o padrão e eu não ter que executar ele sempre o env file. Dessa forma aqui eu venho, docker, compose, ao invés de utilizar o up aqui direto, eu vou fazer o seguinte, eu vou utilizar o config para a gente ver como é que fica olha lá o web ele pega tudo aí pega todas as definições do meu serviço e cubnews e coloca aqui no meu serviço web e aí eu pude eu consigo utilizar a definição do cubnews em diversos outros com poucos eu posso inclusive, pegar algum valor aqui que eu quero alterar do Kubnews e alterar aqui no meu web que ele vai sobrescrever.

**[04:11]** Se eu vir aqui, por exemplo, e botar image, ao invés de Kubedev, eu colocar Fabrício Veronese barra, sei lá, webnews. Vamos botar aqui um webnews da vida, com a tag latest, ele vai fazer o que? Ele vai sobrescrever. Fabrício Veronese, webnews, latest. Mas todo o resto ele utiliza. Inclusive, olha só, eu posso vir aqui e executar. Docker-compose-build. Ou melhor, vamos fazer aqui, up-d-build. Ele vai reconstruir ali tudo, mas ele vai aqui utilizar a minha imagem.

**[05:03]** Fabrício Veronese Cubenews. Inclusive, olha só que interessante. Como eu executei, mudei as características do container, mudei ali todo o setup do container, mudei o nome aqui do container, porque agora ele é Kubinil Web, ele pega aqui seguindo aquele padrão de nomenclatura. Ele pega aqui a pasta Kubinil e concatena com o nome do serviço. Então, esse serviço que eu tinha antes como kubenews, kube underscore news 1, ele foi alterado. Esse nome foi alterado aqui para web. Então, isso fez o quê? Ele gerou um container órfão. Se eu executar aqui, docker container ls, ou melhor, ls-a, que aqui no caso eu entrei em modo exited, deixa eu até ver aqui porque ele não rodou aqui, vamos ver aqui novamente, enfim, ele morreu aqui, mas se eu vir aqui agora, eu tenho dois containers em execução.

**[06:07]** Para remover esse container, eu posso colocar aqui a flag imove orphans. E aí ele vai remover aqui o container que está desvinculado no meu docker-compose certo deixa eu até ver aqui porque que ele ele não tá funcionando porque quem não funcionou deixa eu ver aqui cubinils postgri cubinils 1234 pg1234 cubinils a beleza, a princípio deveria estar funcionando, vamos ver aqui o que aconteceu, eu executo aqui novamente, vamos ver, ele estartou, vamos ver aqui se ele está funcionando, vamos ver aqui se ele está funcionando docker container ls não está funcionando vamos ver aqui aqui no caso postgri papapá vamos ver aqui docker logs para a gente ver aqui os logs do container, o que deu errado aqui? Falhou na autenticação do kubenews, beleza vamos ver aqui config, aqui no caso pg1234, kubenews, kubenews, pg1234, kubenews, Cubnews, PG1234, Cubnews, Cubnews, vamos ver, ah, o que acontece, como eu estou utilizando aqui o volume,

**[07:52]** eu tenho que manter a senha anterior, porque ele já tem lá persistidas informações de senha do usuário no caso então era o pg123 como eu estou utilizando volume eu não estou perdendo o estado do banco de dados eu preciso seguir a configuração inicial executo aqui beleza agora ele agora tem que funcionar verificar aqui ó agora está funcionando Se eu vir aqui, atualizar, está funcionando Então agora vamos ver a próxima forma de combinar o Docker Compose

---

← [Múltiplos composes](../m22-docker-compose/dp05-m22-a12-multiplos-composes.md) · [Merge](../m22-docker-compose/dp05-m22-a14-merge.md) →
