---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Módulo ClientAdm"
aula: 4
titulo: "Criando ClientModel"
duracao: "03:37"
status: transcrita
conteudo_id: 8631
video_id: "6b99f367-911b-400f-9564-da9c7e9460af"
temas: []
---

# Criando ClientModel

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Módulo ClientAdm](f323-m06-modulo-clientadm.md)

← [Implementando FindClientUseCase](../m06-modulo-clientadm/f323-m06-a03-implementando-findclientusecase.md) · [Implementando método find no ClientRepository](../m06-modulo-clientadm/f323-m06-a05-implementando-metodo-find-no-clientrepository.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente implementou os nossos Use Cases, agora a gente vai implementar o nosso repositório. Então para isso, o que eu vou ter que fazer? Eu vou criar uma passinha aqui chamada de Repository e no nosso repositório a gente vai ter o nosso model. Então eu vou chamar esse cara de client.model.ts e esse nosso model é o cara do SQLite. Se um dia você for usar outro banco de dados, usar outro mecanismo de persistência, você implementa esse cara aí. Legal? Então agora o que eu vou fazer? Eu vou dar um export class client, client.model, extends, model, sendo que esse model aqui é do SQLite, legal?

**[00:50]** Aqui eu já vou correr com anotation, então eu vou colocar aqui table e aqui eu vou passar o nome da table, vou chamar de client, eu gosto de tabela com letra minúscula, legal? E agora aqui eu vou colocar os itens, então a gente vai precisar de um id que é uma string, a gente vai precisar de um name que é uma string, a gente vai precisar de um e-mail, do address, do createdAt e do updatedAt, legal? O grande ponto agora é que o id, ele é uma primary key e ele também, o id, ele é uma column e essa minha column aqui, eu não vou permitir dados nulos, então eu vou colocar a lá no falso, aqui para mim e tá beleza.

**[01:51]** E os outros caras eu vou manter com o mesmo nome, com uma coluna, beleza? E agora, eu não sei porque toda vez ele pega o IAP aqui, e agora eu já tenho o meu model criadão. O que eu vou fazer agora? Eu vou criar o meu repositório e para isso eu vou criar o teste primeiro, então eu vou colocar, eu vou chamar esse cara de client.repository.spec.test e vou criar aqui também o nosso client.repository.test, legal? Sendo que esse nosso teste aqui, esse cara não tem jeito galera, eu não vou ficar copiando digitando o código do zero, então eu vou pegar um repositório que a gente tem aqui e eu vou copiar até essa parte, porque é a parte da conexão com o banco de dados, então eu vou chegar aqui, legal?

**[02:56]** E eu vou começar, eu vou colocar aqui, client.repository, vou importar o SQLite e aqui vai ser client.model, eu vou importar o client.model aqui para mim, tô feliz e contente, tô pronto para começar a fazer os nossos testes do nosso repositório, legal? Para não ficar muito longo esse vídeo, vamos para um próximo vídeo onde eu vou fazer a implementação do teste e a implementação do repositório para a gente poder adicionar um novo cliente, depois a gente faz isso para buscar um cliente, fechou? Vamos nessa meu povo!

---

← [Implementando FindClientUseCase](../m06-modulo-clientadm/f323-m06-a03-implementando-findclientusecase.md) · [Implementando método find no ClientRepository](../m06-modulo-clientadm/f323-m06-a05-implementando-metodo-find-no-clientrepository.md) →
