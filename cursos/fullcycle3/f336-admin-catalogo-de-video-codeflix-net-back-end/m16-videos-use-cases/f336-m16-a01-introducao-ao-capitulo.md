---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 1
titulo: "Introdução ao capitulo"
duracao: "03:04"
status: transcrita
conteudo_id: 9759
video_id: "87695416-38eb-43cf-adc8-80c462fe71f7"
temas: []
---

# Introdução ao capitulo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando o relacionamento com CastMembers](../m15-domain-video/f336-m15-a38-implementando-o-relacionamento-com-castmembers.md) · [Setup testes Create Video](../m16-videos-use-cases/f336-m16-a02-setup-testes-create-video.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula aqui a gente vai dar para o segmento, então, né? Na última aula a gente terminou ali a questão da entidade, né? A parte do domínio. Nesta aula a gente vai partir, então, para os use cases, ok? Que são os carinhas ali que vão ser responsáveis, né? Por fazer todo o nosso create, list, delete, get, update. E, no caso do vídeo, né? A gente vai acabar tendo um novo carinha aí, que vai ser o uploadMedia. Porque, às vezes, vai ser como se fosse um update. Porém, ele vai ser um update onde não vai enviar os dados, vai enviar somente a mídia. Então, a gente vai ter esse cara também, né? Eu vou ter um update, onde eu vou enviar somente dados. Ou, também, eu posso enviar também a própria mídia num update, né? Mas, eu vou ter o meu uploadMedia também, que é para quando eu vou enviar só a mídia.

**[00:47]** Quais mídias, né? A mídia do trailer e a mídia do vídeo, ok? A gente vai ter esse carinha aí também. E, no mais, a gente vai ter o useCase de create, para criar um novo vídeo ali. Nosso useCase de update, nosso useCase de fazer o upload da mídia, nosso useCase de deletar e o nosso useCase de get, de só trazer. E, também, o nosso useCase de listagem. A gente vai ter todos esses carinhas aí, conforme a gente já vem fazendo. E, agora, também, a gente vai... Nesse momento, a gente não vai partir para trabalhar com os eventos, com os eventos de domínio e com o Revit, etc. A gente vai fazer a parte do cadastro do vídeo. A gente vai trabalhar já com o provider de storage do GCP. Então, na verdade, agora, como a gente está no useCase, o useCase, em si, ele vai somente utilizar as interfaces, os contratos.

**[01:37]** A gente vai, de fato, com a mão na massa lá no Gator. Mas, a gente já vai trabalhar aqui com os contratos do nosso storage. A gente só não vai trabalhar ainda com a questão dos eventos. Os eventos, depois que a gente fizer a parte dos useCases e a gente deixar a infra funcionando, aí, a gente vai partir para os eventos para ficar um capítulo focado somente nos eventos, beleza? Aí, por enquanto, a gente vai seguir. Mas, já vai ter bastante coisa nova aqui, vai ter bastante useCase novo, vai ter o useCase de upload da mídia. Também, outro ponto importante é a questão do upload, de fato, de fazer o upload ali, que a gente vai mexer com o storage. E aí, esse storage, a gente vai estar usando ele tanto... Porque o create, apesar de que a gente pode fazer o create, sim, mandar a mídia, também pode ser que o usuário ali, em questão, a pessoa que está implementando a outra parte, prefira mandar a mídia no create.

**[02:22]** Então, ele vai poder mandar a mídia também no create, ok? Bom, e é isso, então. A gente vai partir, então, para os nossos useCases. Por enquanto, vai ser ali a parte realmente bem focada nos useCases, sem questões de infra mesmo, usando somente contratos. E aí, fechando os useCases, a gente vai partir para a parte dos gateways. Que aí, sim, a gente vai para a infra, vai implementar o nosso provário de storage, vai implementar também os nossos repositórios, a implementação dos repositórios ali, na questão do vídeo, de todas as suas entidades e weblogs. Vai ser bem, bem legal. E, bom, então é isso. Vamos seguir aí. Na próxima aula, a gente estaca ali o setup para a gente partir para os useCases, beleza? Muito obrigado por estar comigo mais uma aula e até a próxima. Valeu, abração.

---

← [Implementando o relacionamento com CastMembers](../m15-domain-video/f336-m15-a38-implementando-o-relacionamento-com-castmembers.md) · [Setup testes Create Video](../m16-videos-use-cases/f336-m16-a02-setup-testes-create-video.md) →
