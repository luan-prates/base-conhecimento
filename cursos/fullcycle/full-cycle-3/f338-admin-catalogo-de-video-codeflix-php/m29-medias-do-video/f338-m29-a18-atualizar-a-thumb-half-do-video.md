---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Medias do vídeo"
aula: 18
titulo: "Atualizar a thumb half do video"
duracao: "03:57"
status: transcrita
conteudo_id: 8924
video_id: "dc7aaee7-7b46-4516-bcac-7a79df744979"
temas: []
---

# Atualizar a thumb half do video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Medias do vídeo](f338-m29-medias-do-video.md)

← [Teste de integração atualizar a thumb half do video](../m29-medias-do-video/f338-m29-a17-teste-de-integracao-atualizar-a-thumb-half-do.md) · [Melhorar o construtor do repositório com php 8](../m29-medias-do-video/f338-m29-a19-melhorar-o-construtor-do-repositorio-com-php-8.md) →

## Transcrição

**[00:00]** O que nós vamos fazer agora? Justamente a atualização da ThumbHalf. Eu sugiro novamente que você pegue isso como um desafio, faça por conta própria. Basicamente um Ctrl-C Ctrl-V do nosso update do Thumb. Então vamos fazer esse nosso Ctrl-C Ctrl-V. Vou copiar aqui o nosso MetaUpdateMadeThumb. Duplico ele aqui. Agora é de ThumbHalf. Beleza? Então eu pego o nosso Thumb. Passar para ThumbHalf. O nome do meta lá na entidade é ThumbHalf. Vamos ver aqui no relacionamento do model. Sobre o nosso model vídeo, aqui foca o nome de ThumbHalf. Passa o update para ThumbHalf. Passa no path. Aqui no tipo, muito cuidado com esse tipo, o próprio teste já pega esse erro aqui. Aqui o tipo é ThumbHalf. Fica ok.

**[01:07]** aqui no repositório, lá no nosso updateMedia. E aqui eu vou chamar o nosso updateThumbHalf. Já para tentar passar de primeira, vou vir aqui no nosso metaConvertToEntity, que converte o objeto do model para o tipo entidade. E aqui eu vou setar o nosso setThumbHalf. E aqui onde está Thumb, eu vou mudar só para ThumbHalf. Muito cuidado com essas variáveis aqui, porque se eu tivesse fechado o Thumb, ia de atualizar, mas ia colocar o nome da essa variável aqui de cima. Então, se um caso passar assim e o outro não passar assim, poderia dar problemas bem graves aí para a gente.

**[02:07]** Beleza? Vou rodar os testes e vamos ver se vai passar de primeira. Espero que sim. Não passou de primeira, vamos ver porquê. Isso é o que a gente esperava, isso é o que foi encontrado. Deixa eu ver aqui então, o tipo está certo. Teste 2, o edit está ok. Tipo 1, tipo 2. Deixa eu dar uma conferida aqui, para ver se o teste aqui está errado ou se eu deixei passar algo batido aqui. O nosso ThumbHalf. A implementação acho que está ok. O tipo tem que ser 2.

**[02:59]** Tipo é 2. Vamos ver. Aqui está ok. Vamos fazer testes por partes então. Deixa eu aumentar tudo isso aqui. Até que o nosso primeiro update. Vamos trocar C. Roda esse teste aqui e beleza. Então veja que no processo aqui, nesse primeiro, funcionou certinho. O bug vai aqui depois. Quando atualiza ele aqui. SetThumbFile. Novamente o mesmo erro. SetThumbHalf. Você está atualizando o objeto de valor. Criando um novo objeto de valor de image.

**[03:44]** No caso é um novo objeto de valor do ThumbHalf. Beleza? Rodou aqui. Não passou de primeira por isso aqui. Então deu certo. É isso aí. E bora para a nossa próxima aula.

---

← [Teste de integração atualizar a thumb half do video](../m29-medias-do-video/f338-m29-a17-teste-de-integracao-atualizar-a-thumb-half-do.md) · [Melhorar o construtor do repositório com php 8](../m29-medias-do-video/f338-m29-a19-melhorar-o-construtor-do-repositorio-com-php-8.md) →
