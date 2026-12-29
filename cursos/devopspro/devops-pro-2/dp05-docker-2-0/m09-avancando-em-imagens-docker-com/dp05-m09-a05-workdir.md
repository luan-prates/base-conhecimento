---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Avançando em imagens Docker com Dockerfile"
aula: 5
titulo: "WORKDIR"
duracao: "02:54"
status: transcrita
conteudo_id: 488
video_id: "eb4c8449-abd4-4624-a799-3ca8ce635d85"
temas: []
---

# WORKDIR

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Avançando em imagens Docker com Dockerfile](dp05-m09-avancando-em-imagens-docker-com.md)

← [Possibilidades com Dockerfile](../m09-avancando-em-imagens-docker-com/dp05-m09-a04-possibilidades-com-dockerfile.md) · [COPY](../m09-avancando-em-imagens-docker-com/dp05-m09-a06-copy.md) →

## Transcrição

**[00:00]** Vamos lá, o From e o Run você já viu aqui na prática, eu não vou abordar eles aqui individualmente. Vamos começar aqui pelo WorkDir. O WorkDir, ele cria um diretório de trabalho dentro da sua imagem. Basicamente, o que o WorkDir vai fazer? É como se eu estivesse aqui utilizando o Run e utilizando aqui o MKDir para criar um diretório, sei lá, um barra app da vida. E em seguida eu estivesse fazendo aqui um cd, opa, aqui ó, dessa forma aqui. Fizesse um cd barra app. Basicamente é isso, tá? E vai criar o diretório de trabalho para você e vai entrar dentro desse diretório. Vamos ver aqui como é que esse cara vai funcionar. Se eu executar aqui, a construção dessa minha imagem e fazer aqui o processo de build, deixa eu ir fazer, beleza. Se eu executar agora um container baseado nessa imagem, eu vou vir aqui, vou botar aqui o Ubuntu Crow, barra bin, barra bash, e o que vai acontecer aqui?

**[01:09]** Opa, fiz besteira, ah, container run, certo? Se eu entrar aqui, beleza, e der um ls, eu vou estar no diretório raiz do meu container, vou estar aqui no raiz do file system e eu não tenho nenhum diretório aqui criado agora vamos fazer o seguinte vamos utilizar aqui o workd eu vou além de executar aqui a instrução eu vou vir aqui e vou especificar um diretório de trabalho vou botar aqui um barra F mesmo novamente que que eu tô fazendo aqui eu tô criando esse diretório e entrando dentro desse diretório então vou reconstruir aqui a minha imagem certo vou fazer aqui o build beleza e criou aqui ó adicionou o orkid e agora eu vou fazer o seguinte. Eu vou vir aqui e vou executar o container run novamente.

**[02:06]** Beleza? Ele criou. Só que, olha só que interessante. Olha o que mudou. Eu agora, eu estou no diretório barra app. Se eu vir aqui e executar em pwd, eu estou no diretório barra app. Se eu der um ls, eu estou dentro do diretório não tem nada nele e para ir lá para o diretório raiz eu teria que fazer um cd aqui e aí eu tenho aqui o diretório raiz com o diretório barra app criado então basicamente eu crio um diretório de trabalho e entro dentro desse diretório de trabalho eu posso inclusive ter vários workd eu posso ter um work day fazer um processo depois abrir um outro work day não tem problema nenhum mas normalmente você tem um só tá mas você pode ter mais de um caso você queira

---

← [Possibilidades com Dockerfile](../m09-avancando-em-imagens-docker-com/dp05-m09-a04-possibilidades-com-dockerfile.md) · [COPY](../m09-avancando-em-imagens-docker-com/dp05-m09-a06-copy.md) →
