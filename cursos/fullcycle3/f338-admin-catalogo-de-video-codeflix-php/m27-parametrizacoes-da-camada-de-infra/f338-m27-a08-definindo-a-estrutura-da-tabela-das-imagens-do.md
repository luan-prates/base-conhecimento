---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Parametrizações da camada de Infra"
aula: 8
titulo: "Definindo a estrutura da tabela das imagens do vídeos"
duracao: "03:48"
status: transcrita
conteudo_id: 8825
video_id: "34c52c11-2837-4ac0-8a7f-34bb3b2718e8"
temas: []
---

# Definindo a estrutura da tabela das imagens do vídeos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Parametrizações da camada de Infra](f338-m27-parametrizacoes-da-camada-de-infra.md)

← [Definindo a estrutura da tabela de mídias do vídeos](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a07-definindo-a-estrutura-da-tabela-de-midias-do.md) · [Criando as tabelas de relacionamentos entre vídeos categorias genres e castmembers](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a09-criando-as-tabelas-de-relacionamentos-entre.md) →

## Transcrição

**[00:00]** Então agora o que falta fazer também? A modelagem da tabela das imagens do vídeo. Obviamente como disse, você pode deixar as imagens aqui, não tem problema, já que apenas do PFDES não tem nenhum status, nem nada do tipo, é bem tranquilo deixar aqui, nessas colunas. Seria uma opção, mas eu vou deixar também separadinho. Então o que eu vou fazer? Eu quero aqui o nosso model e o arquivo de migration, com esse cara que eu vou chamar de image-video, pra ficar bem nítido e vamos implementar esse cara. Image-video, esse é o nome dele. Não posso esquecer depois de renomear no modelar, colocar o atributo table e etc.

**[00:45]** Vou copiar aqui, estrutura dessa tabela de mídias, vai ter uma certa semelhança, vamos ter o id, o video-id, criana.fk, tudo certinho. Aqui nós temos o path e só isso e nada mais. A única coisa que eu vou ter a mais também, é os tipos, exatamente essa mesma renome que a gente fez aqui. Então vamos criar um tipo, ou seja, um enum para representar os tipos da mídia, da imagem, no end app, nós temos aqui o diretório enums, e aqui vamos criar um novo enum chamado image-types, vamos criar esse enum. E quais são os tipos? Nós vamos ter aqui um banner, um trailer, trailer e um trailer-alpha.

**[01:55]** Não é trailer, é Thumb e Thumb-alpha. São os três tipos de imagem que a gente vai trabalhar aqui. Agora eu pego o nosso image-types, então os image-types, o 0 vai ser para banner, 1 para Thumb e 2 para Thumb-alpha. Então quando eu for inserir, tem que levar em consideração isso aqui, ponto bem importante. Vou ter esse enum aqui também, tanto esse quanto o outro, um inteiro e aqui ele receberia o valor, 1 sendo 0, 1 e 2, eu vou deixar esse aqui também com o mesmo tipo, do tipo int, sendo 0 e sendo 1, perfeito, está tudo certo, e essa é a modelagem da nossa tabela de images também, aí só para não esquecer, o que a gente pode fazer? Deixa eu ir lá no nosso model que eu acabei de criar, aqui é o nosso model, usando de app, models, image-video, aqui é o nosso protected table e indico qual é o nome da tabela que ele está ligado.

**[03:24]** O mesmo eu posso fazer aqui para o nosso media, porque esse cara aqui vai ligar com a tabela de medias-video, e não com a tabela de medias, como está aqui. Feito isso então, a gente fez a modelagem também da nossa tabela de video e já também acertou no tributo table, nos models, qual é a tabela que cada um está ligado. Então é isso aí, e bora para a nossa próxima aula.

---

← [Definindo a estrutura da tabela de mídias do vídeos](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a07-definindo-a-estrutura-da-tabela-de-midias-do.md) · [Criando as tabelas de relacionamentos entre vídeos categorias genres e castmembers](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a09-criando-as-tabelas-de-relacionamentos-entre.md) →
