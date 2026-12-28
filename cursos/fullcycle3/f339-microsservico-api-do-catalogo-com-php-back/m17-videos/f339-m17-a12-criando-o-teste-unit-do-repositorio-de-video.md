---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Videos"
aula: 12
titulo: "Criando o teste unit do repositório de video"
duracao: "06:13"
status: transcrita
conteudo_id: 11693
video_id: "279a9f93-27da-449a-ab91-78423f2b3a10"
temas: []
---

# Criando o teste unit do repositório de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Videos](f339-m17-videos.md)

← [Criando e testando o caso de uso de recuperar videos](../m17-videos/f339-m17-a11-criando-e-testando-o-caso-de-uso-de-recuperar.md) · [Criando o repositório de video](../m17-videos/f339-m17-a13-criando-o-repositorio-de-video.md) →

## Transcrição

**[00:00]** Então agora a gente vai começar a nossa parte de infra, justamente criando a nossa infraestrutura de vídeo. Aqui, embora vídeo tem mais detalhes, não muda questões de complexidade, ou seja, é basicamente mais do mesmo. Então o que a gente tem? Vamos começar aqui pelos nossos testes, vou aumentar aqui o zoom. Nós temos aqui os nossos testes, aqui dentro de core, aqui o nosso vídeo, que bonitinho. Veja que de categoria nós temos o nosso teste de infra, então o que a gente pode fazer? Vou copiar aqui, esse infra da categoria, colo ele dentro de vídeo. Aqui eu chamo ele de vídeo repositor e vamos trabalhar nele. Então a primeira coisa que a gente faz é usar esses padrões, onde tiver categoria, a gente coloca vídeo, beleza, vídeo repositor e vamos trabalhar nesse cara.

**[01:14]** Obviamente que dá erro, porque o nosso vídeo repositor não existe ainda, a gente tem que criar esse cara. Aqui a gente tem categorias, tem que colocar vídeos, que é o nome do índice, ou seja, qual o índice lá no Elasticsearch que a gente vai procurar. E beleza, o teste aqui está feito, é criado. Agora a gente só tem que mudar esses retornos aqui, porque vídeo ele retorna outras informações. Se a gente olhar o nosso dump de vídeos, qual que realmente vai retornar aqui, os dados que a gente tem para trabalhar, no formato que está lá no Elasticsearch. Então, no final das contas, ele vai retornar essas informações aqui. O ano de lançamento, a duração, a atualização, rating, description, vamos ver o que mais aqui. Vamos olhar o que a gente tem de dados aqui, rated, opened, resumido ele retorna todas as informações da entidade. Então vamos montar essas informações, o que é o que a gente espera. Espero que ele retorne aqui para mim o ID, o ano, passa pelo título. Como é o teste, a gente está mocando os retornos aqui, como a gente mocou esse

**[02:59]** retorno, o que eu posso fazer? Eu vou passar aqui ou ele vai estar me devolvendo? Estou só pegando dados para ver se tem alguma coisa mais real do que ele vai realmente retornar. Coloquei vídeo-title aqui, então aqui retorna o vídeo-title, para-title, retorna uma esquerda de 5ª categoria, para-vídeo, que mais que retorna? Então temos o ano de lançamento, não tem description, abre a nossa entidade de vídeo, vou copiar essas informações que eu tenho aqui, deixa que aberto o lado e a gente vai colocando então. Não temos o título, não tem description, não tem description sim, não tem ativo, year-launched, tem duration, tem duration, justamente depois do year-launched, vou colocar aqui um tiny-inch, rating, vamos usar o rating, retornar aqui um string com o valor daquele nosso enum de

**[04:40]** rating, o ID a gente já passou e esse publish, o publish não tem nesse nosso carinha aqui, não tem problema, porque é uma informação com valor default. Então o teste está criado, o que a gente tem que fazer agora, na próxima aula, para não misturar as coisas aqui, é justamente validar o repositório, a implementação em si, o teste está feito. O que a gente poderia fazer também é validar esses outros campos também, outros retornos, por exemplo, eu quero que o vídeo seja year-launched e retorne 2024, para verificar se esse valor não foi mutado ao longo do caminho aí, eu quero que a minha duration seja 1, o ativo a gente não precisa, eu espero que ele seja uma string livre e beleza. Aqui é um caso que a gente está validando, que vai se tornar exception, e nesse segundo caso aqui, a gente está validando e retornando nada, bem importante, respeito, é isso aí, agora é só criar nosso repositório em si, a camada de, ou seja, esse carinha aqui, que a gente tem que criar, então é isso aí e bora continuar.

---

← [Criando e testando o caso de uso de recuperar videos](../m17-videos/f339-m17-a11-criando-e-testando-o-caso-de-uso-de-recuperar.md) · [Criando o repositório de video](../m17-videos/f339-m17-a13-criando-o-repositorio-de-video.md) →
