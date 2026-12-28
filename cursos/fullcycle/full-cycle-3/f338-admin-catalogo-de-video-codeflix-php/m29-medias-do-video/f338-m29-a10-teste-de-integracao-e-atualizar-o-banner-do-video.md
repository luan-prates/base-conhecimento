---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Medias do vídeo"
aula: 10
titulo: "Teste de integração e atualizar o banner do video"
duracao: "06:33"
status: transcrita
conteudo_id: 8916
video_id: "e4de9376-5135-4ba6-883f-37f12edcf3b1"
temas: []
---

# Teste de integração e atualizar o banner do video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Medias do vídeo](f338-m29-medias-do-video.md)

← [Validar o retorno do repositório de video](../m29-medias-do-video/f338-m29-a09-validar-o-retorno-do-repositorio-de-video.md) · [Teste de integração e validar que banner realmente foi atualizado](../m29-medias-do-video/f338-m29-a11-teste-de-integracao-e-validar-que-banner.md) →

## Transcrição

**[00:00]** Então agora, antes de fazer realmente a implementação, o que eu vou fazer? A gente já tem a nossa lógica pronta, tanto de testes quanto a lógica de implementação mesmo, para atualizar a mídia do vídeo, que no caso é a trailer, e o próprio vídeo do vídeo, que é a mídia do vídeo. E agora eu vou fazer o mesmo procedimento para a imagem, então é o mesmo para trabalhar com o model de image, etc, para a gente ver como funcionou também. Então eu vou criar primeiramente um teste, que agora já está bem claro, todos esses conceitos aqui não, vou criar um teste chamado insert, agora vamos inserir com o image, no caso eu tenho o image, que é o próprio banner, com o thumb, vamos inserir com o banner, com imageBanner.

**[00:59]** Beleza? Então, vamos clicar na entidade, olha só, já está completando aqui para mim bem legal, vamos ver aqui se ficou certo, bannerFile, caramba, inseriu, aqui ele não tem, vamos ver aqui, veja o objeto mídia, pegou um objeto de valor errado, quase saiu legal, na realidade ele copiou de cima e jogou para cá, deixa eu deletar aqui, ele ajudou na criação da entidade, o restante ele não ajudou tanto não, então agora a gente vai ter um velho objeto de image, deixa eu importar ele lá, vou importar e renomear, vou importar o mídia e vou importar o image, eu vou chamar ele de valueObjectImage, perfeito?

**[02:00]** Vamos lá no nosso novo teste, agora eu vou criar um valueObjectImage, onde eu vou passar o path, tendo o nome da imagem, só isso e nada mais, a gente criou a nossa entidade já com o valueObjectImage, aqui no caso é o banner, agora eu vou inserir isso, vou copiar aqui, vou inserir, vou verificar a quantidade do banco, vou atualizar a mídia e depois eu verifico os valores, a parte que eu posso copiar, vou inserir ela no banco, verifico se a quantidade de mídias é zero, vai ser zero, faço o update da mídia, agora ele vai inserir na tabela image, que é a image vídeos, que é essa daqui, vou verificar essa tabela image vídeos, na coluna vídeo ID tem o ID do vídeo, perfeito?

**[02:57]** E o path, deixa eu ver só o nome que eu coloquei aqui, se é path ou filePath, o path vai ser o nome de teste.jpg, e por último nós temos o type, porque quando ele vai inserir aqui ele vai falar que tipo é, a gente tem um enum para tipo de imagem, então se eu olhar aqui, nós já criamos esse enum, aqui dentro de app, enums, nós temos aqui, imagetypes, então sendo zero para banner, um para thumb e thumb health, então a gente vai ter aqui o nosso zero, vou pegar esse enum aqui para pegar esse valor, se colocou também no banco o valor correto, eu pego o nosso imagetypes, e aqui vai ser do tipo banner, no caso o valor aqui é zero, podia passar zero, mas faz mais sentido utilizar o nosso enum, mas é melhor trabalhar assim, convenhamos, ok, o nosso teste está feito, acho que está tudo ok, aí por último aqui eu vou verificar se a quantidade também no banco continua como 1, vou ter certeza que não inseriu mais de 1, embora que já está garantindo isso, deixa assim, porque de qualquer forma se tiver menos de 1, ele dá um erro, então não faz sentido, a não ser que eu chame o update de novo, aí sim, faria sentido, o adaptive vai falhar, tem que falhar mesmo, e agora vamos lá no nosso update, mídia, e vamos implementar ele, vamos abrir o repositório, e vamos lá no nosso update mídia, por enquanto eu vou fazer aqui, depois eu vou mostrar como a gente pode tirar esse cara daqui, para deixar esse

**[04:41]** método com o princípio da responsabilidade única, é algo bem importante, agora aqui eu vou trabalhar com a banner, agora está pegando a nossa entity, que eu recebi ali, nós temos um método chamado bannerFile, é isso mesmo, se não for, vai dar erro, e a gente já pega isso, a action, eu pego através do relacionamento do model, qual que é o nosso relacionamento, chamado banner, vamos conferir, agora que o nosso model vídeo, é banner, perfeito, então se existe o banner, o metasupdate, se não existe o metasecreate, faço a action, muito cuidado para não deixar errado aqui, e já vai inserir na tabela, ou alterar, a coluna path, então a gente está pegando aqui o nosso banner path, e eu só preciso do tipo, o tipo aqui é image types, tomar bastante cuidado para não colocar o tipo errado em qualquer hora, e vai ser do tipo banner, pronto, nossa lógica está feita, não esqueci nada, nenhum detalhe, ok, bota aqui de novo, e está falhando, vamos ver porque, olha não conseguiu pegar essa propriedade path, porque ela está privada, acho que eu coloquei, acho não, eu lembro que eu coloquei o método que retorna para a gente, aqui eu consigo pegar este path através de um método, beleza, bota de novo, e passou,

**[06:27]** legal, então com isso agora a gente está atualizando também a imagem.

---

← [Validar o retorno do repositório de video](../m29-medias-do-video/f338-m29-a09-validar-o-retorno-do-repositorio-de-video.md) · [Teste de integração e validar que banner realmente foi atualizado](../m29-medias-do-video/f338-m29-a11-teste-de-integracao-e-validar-que-banner.md) →
