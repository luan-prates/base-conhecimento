---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Otimização de imagens docker"
aula: 4
titulo: "Introdução a análise de imagens e debugging"
duracao: "03:20"
status: transcrita
conteudo_id: 16634
video_id: "b0e6e110-9f26-4eaa-a133-a1e4d19b0dd7"
temas: []
---

# Introdução a análise de imagens e debugging

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Otimização de imagens docker](f405-m05-otimizacao-de-imagens-docker.md)

← [dockerignore](../m05-otimizacao-de-imagens-docker/f405-m05-a03-dockerignore.md) · [docker image inspect](../m05-otimizacao-de-imagens-docker/f405-m05-a05-docker-image-inspect.md) →

## Transcrição

**[00:00]** Nesta aula eu quero introduzir análise de imagens e debugging, porque nós vamos precisar fazer isso principalmente para as nossas imagens de produção. Nós iremos querer verificar metadados dessas imagens. informações que estão sendo geradas na imagem final, uma porque eu quero atestar alguma coisa, ou porque eu preciso verificar se alguma informação não está vazando, ou até mesmo porque aconteceu algum erro e eu preciso resolver como que eu posso lidar com boas práticas e técnicas para poder inspecionar uma imagem. Nós vamos ver isso nas aulas seguintes. Então, eu reuni aqui algumas técnicas valiosas para que a gente possa Aprendê-las nas próximas aulas. Nós vamos ver a inspeção de imagem, que é algo muito simples, mas é um comando que já vai te dar algumas informações sobre os metadados. Isso aqui é crucial para que você veja, principalmente, o comma de entry point, variável de ambiente e outras informações relevantes que estão nesses metadados.

**[01:12]** Debug do build runtime, isso aqui é justamente pra poder resolver erros e verificar informações que no processo de build pode ter alguma questão que você quer verificar como que eu faço que o build ele não tem como fazer um debug como nós fazemos com a nossa aplicação que você coloca o cursor ali no breakpoint e ele para ali não existe isso no momento como que eu consigo então avaliar arquivos pastas e verificar o que está acontecendo nós vamos ver isso também Nós vamos usar um debug com container, que aqui seria basicamente um docker run fazendo um exec ou um docker compose exec Vamos ver também como analisar imagens utilizando comandos mais avançados, como o Docker History, que te mostra as camadas que estão sendo geradas, a data delas e também quanto cada camada está ocupando. É muito importante para que a gente veja se uma camada, às vezes, não está gerando arquivos desnecessários ou se ela deveria ficar junta com outra camada.

**[02:29]** E o Dive, que é uma ferramenta que pode ser até usada no CI, que faz uma análise até mais completa do que o Docker History. Pode ser um complemento, você pode trabalhar com os dois. E o Docker Debug, que está no Docker Desktop. é uma ferramenta paga eu não vou exigir que vocês façam o teste mas é importante você saber que ela existe e ela pode ser importante para que você possa ela consegue fazer análise tanto de imagem a gente consegue na verdade fazer debugging tanto em imagens quanto também em containers tá então essas técnicas aqui já vão ser suficientes para que a gente consiga de fato ser bons mantenedores das nossas imagens de produção.

---

← [dockerignore](../m05-otimizacao-de-imagens-docker/f405-m05-a03-dockerignore.md) · [docker image inspect](../m05-otimizacao-de-imagens-docker/f405-m05-a05-docker-image-inspect.md) →
