---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Medias do vídeo"
aula: 2
titulo: "Teste unitário do model media"
duracao: "04:20"
status: transcrita
conteudo_id: 8908
video_id: "1757f32a-8d0f-4c49-8471-e087b06a6413"
temas: []
---

# Teste unitário do model media

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Medias do vídeo](f338-m29-medias-do-video.md)

← [Registrar e alterar o trailer no banco](../m29-medias-do-video/f338-m29-a01-registrar-e-alterar-o-trailer-no-banco.md) · [Using closures no laravel para gerar uuid](../m29-medias-do-video/f338-m29-a03-using-closures-no-laravel-para-gerar-uuid.md) →

## Transcrição

**[00:00]** O que que a gente vai fazer agora? Nós vamos então criar o nosso teste unitário da mídia do vídeo. Por que? Nós temos o nosso modelo de mídia, que é esse daqui, tá dentro de app, models, tá aqui ó. Mas a gente não testou ele. Então logo, veja que ele tá faltando algumas coisas. Porque quando a gente for fazer uma inserção da mídia do vídeo, vai utilizar esse modelo aqui, ele não tá completo. Então, ou seja, não tem o casting pra fazer, transformar a coluna aí de a falsa. O nosso atributo é protected, ou seja, quem diga incrementing. Ele não tá definido aqui. Então tem uma série de coisas que tá faltando nesse carinha daqui. Então, falta o teste unitário pra essa nossa mídia do vídeo. Então deixa eu fazer esse teste unitário, que vai ser um pré-requisito pra evitar isso mais na frente. Eu vou criar o teste unitário a partir de um outro que já existe. Então vai na área de testes, unit, na área de app, models. Vou pegar o de vídeo, vou mandar um ctrl shift s, vou salvar ele com o nome de mídia unit test.

**[01:00]** Vou renomear aqui, onde tá vídeo, e eu vou colocar mídia. Vou utilizar o modelo mídia. Beleza? Então aqui ele já estende o nosso modelo test case, foi aquele teste que a gente fez genérico, que te ajuda bastante. Então veja que o teste unitario aqui fica muito mais simples. Então retorna na string com qual modelo. Aqui eu falo quais factors que tem que utilizar. Então quais factors igual quais traits. Tá bem definido aqui. A gente não tá trabalhando com soft-delete, nesse caso aqui não precisa. Só o nosso hash vector tá ok. Quais colunas a gente vai ter lá? Nesse caso aqui eu não vou persistir o id, por isso que o id pra gente tanto faz. Deixa eu pegar aqui a nossa tabela de mídias.

**[01:49]** Vamos pegar essa tabela aqui e vamos trabalhar nela. Então o que eu vou inserir ali? Eu vou inserir o file path, então o nosso fillable vai ter o file path, vai ter encoded path, vai ter o midi status e vai ter também esse type. Esse type é bem importante pra gente saber o que essa mídia se refere. Beleza? Tá feito. Os castings é padrão. A gente também vai trabalhar com o id. Aí aqui agora entra um ponto bem interessante, a questão de o id que vai ser diferente dos outros, porque nos nossos outros casos, a gente receber esse id pronto do nosso domínio. Porém nesse caso aqui eu não recebo isso, porque o id pra mim tanto faz, é um objeto de valor. Então a gente tem que gerar esse id através do model. Aí tem n estratégias pra fazer isso, eu posso trabalhar com um escopo global anônimo, que eu acho que faz bastante sentido, ou eu posso fazer uma trade. Mas perceba que se eu tiver uma trade, aí eu preciso fingir no nosso teste e falar, olha, tem que ter essa trade. Eu acho mais seguro. Então eu vou fazer as duas maneiras pra gente chegar na conclusão de qual é o melhor modelo. Enfim, então feito isso, eu rodo esse teste que vai falhar e tem que falhar mesmo. Deixa eu dar um CTRL ALT F. Vamos ver. Falhou. Perfeito.

**[03:18]** Tem que falhar mesmo, porque o nosso model de mídia, ele não tá atendendo ainda aos pré-requisitos que a gente precisa. Beleza? Então o que ele precisa ter? Vou pegar aqui do vídeo, pra adiantar pra gente, pra não ficar copiando, fazendo zeros, enfim. Então ele precisa ter esse nosso increment em falso, precisa ter os castings, precisa ter o fillable, e eu vou dar um CTRL C aqui, venho aqui e dou um CTRL V. Vou mudar o fillable aqui pra colocar de acordo com o teste, então veja que o nosso teste edita exatamente como tem que ser. Beleza? O casting tá ok, increment em falso, por hora é isso. Vamos rodar aqui de novo pra ver se vai passar, deixa eu só abrir o teste novo, CTRL ALT F e passou.

**[04:09]** Maravilha. Então agora o nosso model de mídia é exatamente como tem que ser. É isso que a gente precisa. Isso é um ponto bem importante. Se eu não tivesse feito isso, ia dar erro

---

← [Registrar e alterar o trailer no banco](../m29-medias-do-video/f338-m29-a01-registrar-e-alterar-o-trailer-no-banco.md) · [Using closures no laravel para gerar uuid](../m29-medias-do-video/f338-m29-a03-using-closures-no-laravel-para-gerar-uuid.md) →
