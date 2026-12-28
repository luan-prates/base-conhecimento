---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Videos"
aula: 10
titulo: "Criando e testando o caso de uso de recuperar o video"
duracao: "04:36"
status: transcrita
conteudo_id: 11691
video_id: "5890476c-364a-4d3e-89f5-3e0c44bedaff"
temas: []
---

# Criando e testando o caso de uso de recuperar o video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Videos](f339-m17-videos.md)

← [Comecar os casos de uso da entidade de video](../m17-videos/f339-m17-a09-comecar-os-casos-de-uso-da-entidade-de-video.md) · [Criando e testando o caso de uso de recuperar videos](../m17-videos/f339-m17-a11-criando-e-testando-o-caso-de-uso-de-recuperar.md) →

## Transcrição

**[00:00]** Bom, agora vamos criar o nosso UseCase e GetVideoUseCase, que é este carinha aqui, exatamente neste path, para conseguir testar. Então, a gente já tem essa lógica previamente pronta em outros módulos, que é justamente o de categoria, ou seja, é de categoria, pode pegar dele ou de qualquer outro. Vamos em este de categoria, Application, UseCase, e nós temos este carinha aqui. Criando um novo folder aqui, UseCase, e cola este cara, e no meio, primeiro de GetVideoUseCase, e no meio, primeiramente o nome do arquivo, e no meio aqui, faço o nosso contra-gás, onde tiver categoria, eu coloco o vídeo, onde tiver categoria...

**[00:52]** Falta algo importantíssimo aqui, o repositório de vídeo, a gente não criou este cara, super importante criar ele. Antes disso, se eu terminar aqui, onde tiver categoria, eu coloco o vídeo. Vamos criar o nosso repositório de vídeo, que faltou criar este cara. Vamos lá, vamos dentro de vídeo, a gente vem aqui dentro de Domain, vou recolher aqui, aqui a gente tem então, o repositório, ou seja, a interface do repositório, que diz exatamente como a camada de infra retorna os dados, ou seja, exatamente como a camada de infra lida com a entidade.

**[01:40]** E deixa eu pegar aqui, onde tiver categoria, repositor interface. E aqui, onde tiver categoria, eu coloco o vídeo. Perfeito. E a gente tem apenas o FindOne e o FindAll. Maravilha, veja que ele já parou de dar erro. Tá certo. Depois que eu erro, agora aqui no mock do repositório. Tudo certo.

**[02:27]** E só este mock da entidade aqui, que ainda está errado, porque a gente está criando um mock da entidade vídeo, mas essa entidade tem várias informações que eu preciso passar. Deixa eu abrir aqui a nossa entidade vídeo. Então eu preciso passar essas informações aqui obrigatoriamente. Vamos lá, informações, não, no. Aqui ó, nesse mock. Vamos ver aqui, então eu passo primeiramente o title. Depois eu passo a description do vídeo. O ano de lançamento. Duração, vou passar um valor aqui. Um time. Um opening eu posso passar como falso, o valor que eu quiser.

**[03:16]** E um rating, eu pego aqui o nosso rating. E qual que é status. Vou pegar aqui um de 16 anos. Pronto, um mock aqui que eu precisava. Beleza. Vamos rodar aqui e vamos ver o que vai acontecer. Lembrando da nossa id, nosso createId. Aqui um valor, um input de show. Preparar um vídeo, beleza. Tudo certo. Lembrando que tudo expliquei com detalhes lá no mock.

**[04:03]** Tudo certo. Lembrando que tudo expliquei com detalhes lá no módulo, no capítulo especificamente de categoria. Rodar esse cara aqui. Olha só, passou de primeira. Deixa eu rodar todos os testes. E tá funcionando. Então com isso a gente tem o nosso Use Case de GetVideo funcionando. Tudo certinho. Exatamente como tem que ser. Depois a gente faz o teste de integração, o valor da retorna, enfim. Mas de forma geral, por hora tá ok. Vou tirar esse vídeo aqui. Rodar de novo. Perfeito.

---

← [Comecar os casos de uso da entidade de video](../m17-videos/f339-m17-a09-comecar-os-casos-de-uso-da-entidade-de-video.md) · [Criando e testando o caso de uso de recuperar videos](../m17-videos/f339-m17-a11-criando-e-testando-o-caso-de-uso-de-recuperar.md) →
