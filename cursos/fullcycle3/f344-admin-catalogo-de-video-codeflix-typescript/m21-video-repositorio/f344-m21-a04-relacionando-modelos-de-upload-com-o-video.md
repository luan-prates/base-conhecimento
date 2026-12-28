---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - Repositório"
aula: 4
titulo: "Relacionando modelos de upload com o Video"
duracao: "02:59"
status: transcrita
conteudo_id: 12059
video_id: "3927ba43-c198-48f9-a36d-eeb9e098b6ea"
temas: []
---

# Relacionando modelos de upload com o Video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - Repositório](f344-m21-video-repositorio.md)

← [Modelos sequelize para os arquivos do video](../m21-video-repositorio/f344-m21-a03-modelos-sequelize-para-os-arquivos-do-video.md) · [Testes para os modelos do video](../m21-video-repositorio/f344-m21-a05-testes-para-os-modelos-do-video.md) →

## Transcrição

**[00:00]** Salve, galera! Beleza? Continuando a acessar aqui o nosso CodeFlix, nosso time do catálogo. Na última aula, nós criamos ali dois modelos, um para vídeo e outro para imagem, que vai abranger as necessidades dos nossos arquivos. A gente viu que essa também é uma maneira de a gente resolver o problema. A gente poderia criar uma tabela para cada tipo de objeto de valor ali. A gente viu também que o objeto de valor pode ter um ID oculto, privado, que é conveniente apenas para poder fazer alguma operação em cima dele, mas a gente viu que no nosso caso não é necessário, porque como a gente está criando o objeto de valor numa tabela e a gente sabe qual linha que vai ser, porque ele vai estar relacionado com o vídeo, com o vídeo ID, e eu sei que ele é o banner ali, o ID não me importa muito na hora de fazer qualquer mudança em cima dele.

**[01:02]** Eu posso apagar e escrever de novo, e na hora de recuperar também, eu recupero todos relacionados com o vídeo ID. A gente viu também que, dependendo do banco de dados, pode ser conveniente você fazer de tal maneira. Por isso que é interessante conhecer a forma de armazenamento, para poder discutir quais formas. Provavelmente você consegue armazenar de várias maneiras. Qual maneira seria conveniente para poder ser rápido, para não utilizar muita memória, enfim. Todas essas questões têm impacto. O Domain Dream Design não dá essas respostas como a gente já discutiu. Então, nessa aula, eu só quero terminar o relacionamento das duas tabelas que a gente tem, com o vídeo model.

**[01:52]** No caso, como é uma tabela que vai ter lá a Forge Key, nós utilizamos o relacionamento HasMain. Aqui o relacionamento vai nos ajudar, porque quando eu quiser carregar, eu carrego tudo. E a gente vai precisar de todas as informações, tanto das imagens, quanto dos vídeos. E na hora de fazer o HasMain, eu passo qual é o model relacionado, e ele tem que saber qual é a chave estrangeira aqui do vídeo lá. Então, nos dois aqui vai ser vídeo ID. Aí eu vou ter uma coleção de uploads para um e para o outro. E não esqueça também de acrescentar ali no Props. Porque aí já está tudo modelado, tipado com TypeScript, fica muito mais fácil para poder fazer a manipulação.

**[02:42]** Então, maravilha. Na próxima aula, eu quero mostrar alguns testes só para a gente poder consolidar tudo isso aqui, também para poder ir entendendo essa modelagem que foi feita, e a gente vai montando até chegar lá no repositório, pessoal. Então, vamos seguir a nossa saga. É isso aí. E até a próxima.

---

← [Modelos sequelize para os arquivos do video](../m21-video-repositorio/f344-m21-a03-modelos-sequelize-para-os-arquivos-do-video.md) · [Testes para os modelos do video](../m21-video-repositorio/f344-m21-a05-testes-para-os-modelos-do-video.md) →
