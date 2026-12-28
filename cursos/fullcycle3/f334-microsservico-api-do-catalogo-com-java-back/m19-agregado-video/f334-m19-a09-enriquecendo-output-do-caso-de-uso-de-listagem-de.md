---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Agregado video"
aula: 9
titulo: "Enriquecendo output do caso de uso de listagem de video"
duracao: "03:30"
status: transcrita
conteudo_id: 12658
video_id: "5aadda54-74c8-4b3b-a852-c8bb8f50e251"
temas: []
---

# Enriquecendo output do caso de uso de listagem de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Agregado video](f334-m19-agregado-video.md)

← [Configurando os beans dos usecases de video](../m19-agregado-video/f334-m19-a08-configurando-os-beans-dos-usecases-de-video.md) · [TDD e implementação do caso de uso de getbyid](../m19-agregado-video/f334-m19-a10-tdd-e-implementacao-do-caso-de-uso-de-getbyid.md) →

## Transcrição

**[00:00]** Bom, vamos aqui então corrigir o caso de uso de listar vídeo, porque faltou sim propriedade lá. Eu acabei esquecendo de somar as propriedades dos recursos, né? É super importante. A gente precisa retornar esses carinhas aqui. Então vamos colocar lá. A gente está retornando a id, o título, a data de publicação, a data de lançamento, as categorias, os cast members, os gêneros e agora a gente tem que retornar esses caras na verdade, o banner, eu diria até que é mais importante na verdade o título, o ano, a data de publicação e faltou também a descrição, a descrição também é importante, porque se o cara, imaginando aqui o meu uso no description, imaginando o uso aqui na Netflix, por exemplo, quando a gente está lá na listagem a gente deixa o mouse em cima ou seleciona, aparece meio que uma prévia ali eu acho que esse cara poderia ser uma request a parte mas podemos deixar aqui por enquanto.

**[01:26]** Tenho quase certeza que no Netflix é uma request a parte, que acontece bem rápido. Porque é menos informação que eles contrafegaram na hora de listar, na hora de fazer a listagem do catálogo ali. Mas vamos colocar aqui também não somos o Netflix acho que o ponto é esse Published Launched Rating Banner ah tá, aqui tem um banner, mas a gente tem que devolver também o thumbnail e o thumbnail thumbnail e o thumbnail half o vídeo acho que não faz sentido retornar aqui porque por que eu vou querer o link do vídeo aqui o link do vídeo estaria depois numa próxima num próximo cara ou vamos devolver aqui também e também tá faltando um né ah tem o trailer o trailer trailer tem que retornar o banner vamos retornar o link de tudo vai vídeo trailer banner thumbnail off beleza tá então aqui ó vídeo trailer banner thumbnail thumbnail off beleza vamos até o nosso teste aqui vou dar todos os testes beleza todos os testes estão passando aqui até porque a gente não verifica a gente não verifica esse cara né

**[03:07]** aqui a gente tem o from quando a gente usa ele a gente não tem nenhum teste aqui em cima, pode ser interessante ter um teste aqui também para garantir que essa logiquinha aqui não está errada mas é isso, o vídeo já está corrigido, já colocamos mais informações ali informações super pertinentes, super importantes, que não tem como não ter um catálogo sem o link dos recursos. Então, até já.

---

← [Configurando os beans dos usecases de video](../m19-agregado-video/f334-m19-a08-configurando-os-beans-dos-usecases-de-video.md) · [TDD e implementação do caso de uso de getbyid](../m19-agregado-video/f334-m19-a10-tdd-e-implementacao-do-caso-de-uso-de-getbyid.md) →
