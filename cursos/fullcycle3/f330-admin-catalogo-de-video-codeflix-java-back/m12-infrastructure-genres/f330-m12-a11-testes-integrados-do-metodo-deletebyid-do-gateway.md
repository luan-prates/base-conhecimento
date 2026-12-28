---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure Genres"
aula: 11
titulo: "Testes integrados do método deletebyid do gateway de genre"
duracao: "03:51"
status: transcrita
conteudo_id: 8798
video_id: "19baf751-3bd5-4d96-b9ff-05e31db3d88f"
temas: []
---

# Testes integrados do método deletebyid do gateway de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure Genres](f330-m12-infrastructure-genres.md)

← [Implementando o método update do gateway de genre](../m12-infrastructure-genres/f330-m12-a10-implementando-o-metodo-update-do-gateway-de-genre.md) · [Implementando o método deletebyid do gateway de genre](../m12-infrastructure-genres/f330-m12-a12-implementando-o-metodo-deletebyid-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai implementar o deleteById do nosso genraMySQLGateway. Então vamos abrir aqui o nosso genraMySQLGatewayTest. Vamos lá para baixo, antes do sorted aqui e vamos criar então aqui o public void given a pre-persisted genra when calls deleteById should delete genra. Vamos corrigir aqui o g. Estou de bola, então teste. O que a gente vai fazer aqui basicamente é gerar um novo gênero, então ação e ativo true, final var e genra. Vamos utilizar esse cara para deletá-lo. Então vamos copiar aqui o seguinte, vamos fazer o count. Vamos testar aqui que o count é 1. Vamos persistir essa informação, então genra.py.a.genra, count como 1, count como 0 depois que a gente chamar o nosso querido genra gateway. Então deleteById passando a genra.getId e depois a gente verifica que está 0. Acabei de me lembrar que a gente acabou esquecendo, então given, when e then. A gente acabou esquecendo de colocar em

**[01:43]** todos os lugares, mas é sempre legal a gente pôr. Eu vou passar aqui rapidinho a given, when, then. Vou passar aqui rapidinho colocando, então aqui é o then, aqui é o when, aqui é o given, aqui é a mesma coisa, então then, when e given, para diferenciar o que é mockup do que é de fato a execução, do que é os assertions. Então estamos lá, estamos quase lá. Then, when e aqui, given, then, when e por último o nosso querido given. Show de bola.

**[02:49]** Então esse é o primeiro método do deleteById, agora a gente vai fazer um outro que é o seguinte, e se a gente passar um deleteById para um id, given a an invalid genra when it calls deleteById should return ok. Então e se a gente não persistir nenhuma informação, vamos passar um id inválido, então genraId.123 e aí ele no fim deveria não retornar exception e deveria continuar não tendo nenhuma informação no nosso banco de dados. Então vamos executar aqui os testes da nossa classe, garantir que somente esses dois caras estão quebrando para a gente então implementar na aula que vem.

**[03:37]** Então beleza, acabou que só um quebrou porque obviamente esse aqui não tem implementação, não tem nada, ele não faz nada, mas os dois em tese estão quebrados. Vejo vocês na próxima aula.

---

← [Implementando o método update do gateway de genre](../m12-infrastructure-genres/f330-m12-a10-implementando-o-metodo-update-do-gateway-de-genre.md) · [Implementando o método deletebyid do gateway de genre](../m12-infrastructure-genres/f330-m12-a12-implementando-o-metodo-deletebyid-do-gateway-de.md) →
