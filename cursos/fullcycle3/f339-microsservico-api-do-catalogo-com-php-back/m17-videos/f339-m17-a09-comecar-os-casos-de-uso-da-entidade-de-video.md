---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Videos"
aula: 9
titulo: "Comecar os casos de uso da entidade de video"
duracao: "08:49"
status: transcrita
conteudo_id: 11690
video_id: "717e5983-dd73-4852-88eb-a77eabeec82e"
temas: []
---

# Comecar os casos de uso da entidade de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Videos](f339-m17-videos.md)

← [Alterar e testar o estado da entidade](../m17-videos/f339-m17-a08-alterar-e-testar-o-estado-da-entidade.md) · [Criando e testando o caso de uso de recuperar o video](../m17-videos/f339-m17-a10-criando-e-testando-o-caso-de-uso-de-recuperar-o.md) →

## Transcrição

**[00:00]** Embora a entidade de vídeo é mais complexa, no sentido de ter mais propriedades, mais recursos, mais detalhes, os use cases em si, eles são bem semelhantes, então por conta disso, obviamente, para adiantar o nosso processo de trabalho aqui, a gente pode aproveitar aquilo que já tem. Começando então pelos testes, vamos ver aqui os nossos testes, aqui na antiquar, posso pegar de categoria, tanto faz, generic, as members, tá na mesma, vou pegar de categoria que é o nosso base aqui, aí nós temos aqui a nossa camada de application e aqui nós temos o use case, vou copiar esse carinha aqui ó, copy, vou copiar ele justamente a partir do use case, então agora o que a gente faz, vem aqui dentro de vídeo, a gente vem com um direto chamado application, exatamente como tá aqui, copy, e dentro de application eu colo o meu use case, aí a gente vem aqui no meu arquivo, realmente, eu define no plural videos, e esse outro é get video, eu quero um vídeo, vou começar por esse daqui, pode ser mais simples, obviamente, vamos trabalhar nele aqui, então primeira coisa, dou aquele replace padrão, 1.h, onde tiver a categoria, a gente coloca vídeo, beleza, tem um monte

**[01:44]** de coisa que ainda não existe, por exemplo, esse get shows ainda não existe, legal, esse mock da categoria aqui é um pouco mais complexo, um pouco não, bastante mais complexo, vamos criar esse use case, aliás, vamos criar primeiramente o get shows, o get shows a gente pode aproveitar do que já tem né, vou tirar um pouco do zoom, vamos lá no get shows, a gente vai pra implementação em si, então vem no end source, a gente categora, application, temos aqui o get shows, vou copiar essa partinha, vem aqui dentro de vídeo, aqui dentro eu colo o get show, vou renomear esse get shows aqui todo, input videos, input video, output videos, output video, renomei meus arquivos, agora renomei as classes de cada um, beleza, perfeito.

**[03:28]** Pronto, nossos get shows estão brevemente criados, obviamente aqui, por exemplo, se sair daqui, a gente tem que trabalhar ele, porque esse carinha aqui, ele tem todas aquelas propriedades que a gente tem na categoria de vídeo, nossa entidade de vídeo, a gente vai partir o nosso vídeo, e praticamente eu vou devolver tudo isso aqui em formato string, vou copiar tudo aqui por enquanto, aí eu venho aqui nesse output, que é o nosso output base, eu mudo tudo que é público para, primeiramente, region, e deixo aqui como público, o título, mais informações, o rating aqui eu posso devolver, nosso rating, deixa eu só conferir ele é do tipo string, então eu devolvo um string, sem problema, aqui eu devolvo um string, um rating, o ID eu posso passar lá em cima, como a gente fez os outros, eu faço aqui, ID, sempre vou devolver isso, published, não vou deixar nenhum valor de full, o dateTime ele vai ser string, não vai ter valor de full, eu sempre vou ter o nosso createAt, esses aqui, eles sim podem ser NULL

**[05:12]** e o nosso fromEntity, a gente vai ver o self, onde eu vou passar esses valores aqui, a partir da entidade, vou colocar aqui, e a gente remove tudo aquilo que eu não vou precisar, vamos ver esse aqui, para a gente conseguir, deixar mais simples, e aqui a gente pega o vídeo, que é a nossa entidade, que eu vou passar aqui, a partir dela a gente pega esses valores, então eu pego o ID, o título, a descrição, o ano de ato, a duração, nosso openAt, o rating, esse rating aqui, a gente tem um NULL, então aqui eu pego um, as opções desse rating, eu tenho que pegar apenas o valor,

**[06:59]** o que que esse rating me retorna? ainda não é o value mesmo que pega do NULL, depois a gente valida isso, mas acho que assim a gente vai ter que pegar o valor, que é o string em si, eu posso até fazer um casting aqui, o publish está ok, o createAt a gente tem um método que retorna o string certinho, o ThumbFile a gente tem que pegar aqui o ThumbFile e a gente pega o path, lembrando que esse path aqui ele pode ser vazio, beleza, eu retorno aqui um valor de default vazio, você quer essa mesma linha para os outros?

**[07:56]** no caso do vídeo aqui, do trailer, é um objeto de valor, vamos utilizar aqui o nosso operador NULLSAFE para ter segurança, para não ter erros, e deixa eu abrir aqui o nosso mídia, aqui a gente pega o filePath, beleza, o filePath ou NULL, se não tiver nada, maravilha, esse GTO está prontinho, e agora é depois criar esse nosso Use Case, então por hora está bem encaminhado, o mais importante é ter os GTOs todos bonitinhos, tudo certo, e bora continuar.

---

← [Alterar e testar o estado da entidade](../m17-videos/f339-m17-a08-alterar-e-testar-o-estado-da-entidade.md) · [Criando e testando o caso de uso de recuperar o video](../m17-videos/f339-m17-a10-criando-e-testando-o-caso-de-uso-de-recuperar-o.md) →
