---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de video"
aula: 20
titulo: "Testes manuais de regressão"
duracao: "08:07"
status: transcrita
conteudo_id: 10296
video_id: "96244b73-9fe5-4c29-b133-c9e402a9c3d6"
temas: []
---

# Testes manuais de regressão

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de video](f330-m29-api-de-video.md)

← [Configurando os beans dos usecases de vídeo](../m29-api-de-video/f330-m29-a19-configurando-os-beans-dos-usecases-de-video.md) · [Customização de size de request no spring](../m29-api-de-video/f330-m29-a21-customizacao-de-size-de-request-no-spring.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e na aula de hoje a gente vai fazer os testes de regressão, ou seja, os testes manuais, aqui da nossa Video API, então vamos ver o que a gente pega. Vou executar aqui a nossa aplicação, já estou com o meu Docker de pé rodando o MySQL e rodando o Revit, já fui no terminal e rodei o Flyer Migration para o meu banco de dados então ele já está todo preparado aqui, inclusive eu acho que ele já tem algumas informaçõezinhas, mas vamos lá, vamos começar do zero, então vamos criar uma categoria nova aqui, vou dar um send, beleza, categoria 14.5 criada, então vamos listar aqui, temos duas, a 14.5 o filme, e uma outra também com o mesmo nome, vamos cadastrar um gênero novo, fazendo associação a 14, então vamos listar aqui, beleza, gênero criado, a partir desse gênero vamos criar um Cast Member, então Cast Member criado, AE, vamos listar, AE e o 61, então ele está aqui embaixo, e a partir de agora a gente já tem todas as informações para armazenar e criar o nosso vídeo, então já tem aqui uma request, ela é o endpoint full, então estamos enviando um form data aqui, então o header vai multi-parte,

**[01:40]** a gente já viu isso no teste, então estamos enviando o title, description, year launched, open at rate, in duration, published, category, Cast Member, categoria de novo, gênero, e por último um video file, trailer file, banner file, thumb file, e thumbhouse file, então eu estou enviando o mesmo arquivo aqui, um png, que é um arquivo pequenininho que eu tenho aqui, uma simples foto, só para exemplificar, e a gente vai enviar aqui então, send, e perfeito, vídeo criado com sucesso, a gente tenta recuperar esse vídeo, vamos passar aqui esse identificador, recuperamos aqui o vídeo, ele está bonitamente aqui com todas as informações, vamos fazer o seguinte, vamos tentar fazer um get aqui de medias, barra vídeo, que é o type do vídeo, vamos fazer um get, obtivemos aqui a nossa imagem do funko ricky, então se a gente for mudar aqui para banner, fizer um get, ele também vai retornar, tudo a mesma coisa, então thumb, nail, todos eles vão retornar a mesma informação, mas o get já está funcionando, vamos fazer o teste, mudar, fazer um post, vamos fazer a sobrescrita desse cara, então media, underline, file, e ele é do tipo file,

**[03:24]** vamos sobrescrever, vamos colocar aqui o bmains para a thumbnail, beleza, então created, fez a sobrescrita, agora vamos mudar para get de novo e remover esse parâmetro, e obtivemos o bmains aqui, se a gente voltar aqui para vídeo, por exemplo, ele tem o ricky, porque a gente mudou só o do thumbnail, então mais um endpoint funcionando, vamos ver a listagem, categories não, vídeos, então, endpoint de listagem de vídeos, 8080 aqui, olha como está performático nossa listagem de vídeos, excelente, então até já foi criado duas vezes aqui, a gente pode fazer um delete, então vamos fazer um delete aqui, esse foi criado a umi13, esse a umi11, esse é mais antigo, vamos deletar o de baixo, vamos fazer um delete aqui, vídeos barra o id, na porta 8080, no content, então se a gente ver a listagem de novo, perfeito, está bonito, e também é possível fazer um update, então aqui, vídeos, colocar esse id aqui na porta 8080, o body está como um bodyzinho aqui qualquer, vamos ver o without files aqui, vamos copiar esse body, colocar aqui,

**[05:04]** e categorias, vamos lá buscar a categoria 14, vamos colocar aqui, nas categorias, é bom, se bem que é o mesmo valor, vamos pegar o de baixo, vamos pegar o de baixo, vamos fazer o seguinte, cadê o get do vídeo, vamos fazer o get do vídeo, vamos deixar ele aqui armazenado, cadê as categorias, estão tudo aqui embaixo, vamos alterar para as categorias aqui que são antigas, então vamos colocar essa, essa, para gênero, e o cacete, apaguei aqui, cast member, perfeito, esse aqui, não, é esse aqui né, é esse aqui, para cá, perfeito, e aí também está mudando esses campos aqui, colocando valores dummy né, então vamos fazer o put e, opa, aparentemente algum errozinho, because ids, no toIdentifier, para qual, cast members, opa, categories, ah, acho que o problema pode ser no bind aqui, vamos ver, categories, members e genres, e cadê, vamos ver aqui, o videoAPI,

**[06:45]** o update, cadê o update, o update, o update, ah, ele está sem os ids no final, então é isso, vamos tirar aqui os ids do final, categories, cast members, genres, algum probleminha aqui, Julian Valley, ah tá, a gente não está mandando o published, depois seria interessante fazer um tratamentinho aí né, no pointer nunca é bacana galera, mas agora editou com sucesso, mas no pointer nunca é bacana, então todos esses lugares de no pointer que vocês pegarem, façam um tratamentinho, vamos fazer o get aqui para ver se mudou os campos, então, nós fizemos o get aqui, mudou os campos, inclusive deletou esses caras aqui, então mudou todas as informações, foi de bola, bom, o teste de regressão é isso né, então a gente já viu que está tudo funcionando, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Configurando os beans dos usecases de vídeo](../m29-api-de-video/f330-m29-a19-configurando-os-beans-dos-usecases-de-video.md) · [Customização de size de request no spring](../m29-api-de-video/f330-m29-a21-customizacao-de-size-de-request-no-spring.md) →
