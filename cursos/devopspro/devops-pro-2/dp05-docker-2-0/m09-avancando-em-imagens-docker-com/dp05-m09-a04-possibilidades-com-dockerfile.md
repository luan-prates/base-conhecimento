---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Avançando em imagens Docker com Dockerfile"
aula: 4
titulo: "Possibilidades com Dockerfile"
duracao: "03:29"
status: transcrita
conteudo_id: 487
video_id: "b8c084ff-7b98-486d-9b60-e65f5f640041"
temas: []
---

# Possibilidades com Dockerfile

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Avançando em imagens Docker com Dockerfile](dp05-m09-avancando-em-imagens-docker-com.md)

← [Como funciona a construção com Dockerfile](../m09-avancando-em-imagens-docker-com/dp05-m09-a03-como-funciona-a-construcao-com-dockerfile.md) · [WORKDIR](../m09-avancando-em-imagens-docker-com/dp05-m09-a05-workdir.md) →

## Transcrição

**[00:00]** Você agora, então, já sabe como criar uma imagem utilizando o Doc File, entende o uso das camadas, como não cair em algumas armadilhas. A gente vai falar depois mais sobre boas práticas, mas eu tenho certeza que você está aí se perguntando, pô Fabrício, beleza, a gente criou aí uma imagem utilizando o From, o Run, botamos aí o Cull, mas, cara, o mundo é muito mais complexo do que isso, né? Eu tenho muito mais coisas a inserir numa imagem de container para colocar, para rodar minha aplicação, né? Só o run não vai resolver minha vida, só o from não vai resolver minha vida. Eu não vou só executar comandos. Não tem aí mais opções de uso aqui no Dockerfile, mais instruções, mais possibilidades?

**[00:46]** É claro que tem, né? E eu quero falar com você agora sobre elas, né? E eu quero passar aqui com você sobre cada um e a gente vai ver cada um aí ponto a ponto também. O primeiro é o From, onde você inicializa o build de uma imagem a partir de uma imagem básica, né? você inicializa o build de uma imagem a partir de uma imagem base, você sempre vai ter aqui o from inicializando o seu dockerfile para você especificar qual vai ser a sua imagem base, o run que vai executar a instrução, você já viu como é que funciona, o workdir que define o seu diretório corrente, com o workdir você define o diretório de trabalho você vai criar um diretório dentro da sua imagem e vai entrar dentro dele para poder fazer o que deve ser feito eu tenho o Copy que vai fazer a cópia de arquivos ou diretórios para adicionar dentro da minha imagem base eu tenho o Edge que também copia os arquivos ou diretórios mas ele também faz a cópia de arquivos remotos na arquivos que estão na internet então se você tem uma URL que tem lá um arquivo que você queira você pode utilizar o Edge e você tem também aí o Edge para fazer o uso de arquivos compactados você pode fazer a cópia de arquivos compactados para dentro da sua imagem ele também vai descompactar eu tenho label que vai adicionar metadados a minha imagem eu tenho o env que vai definir variáveis de ambiente o volume que vai definir volumes que devem ser definidos no meu container quando eu criar o meu container. Esse cara, o volume, a gente vai ver

**[02:26]** mais quando formos falar sobre volume, certo? Eu tenho o arg, que vai definir argumentos que eu posso utilizar para construir a minha imagem. O expose, para determinar que eu vou expor uma porta no meu container. Eu deixo lá claro que eu vou expor uma porta no meu container, eu tenho o user para definir o usuário que vai ser utilizado na minha imagem, quando eu criar ali o meu container, qual usuário que eu vou estar utilizando, eu tenho o cmd que vai fazer aqui a inicialização do meu container ou adicionar parâmetros na inicialização e eu tenho o entry point onde eu consigo também utilizar para inicializar o meu container e eu consigo utilizar ele combinado com o CMD para criar uma execução mais otimizável, mais diversa no meu container.

**[03:21]** A gente vai ver cada um deles agora, mas aquele foi só um overview. Vamos agora passo a passo aqui entender cada um desses caras.

---

← [Como funciona a construção com Dockerfile](../m09-avancando-em-imagens-docker-com/dp05-m09-a03-como-funciona-a-construcao-com-dockerfile.md) · [WORKDIR](../m09-avancando-em-imagens-docker-com/dp05-m09-a05-workdir.md) →
