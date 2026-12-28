---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Medias do vídeo"
aula: 5
titulo: "Teste unitário do model de imagem do video"
duracao: "03:01"
status: transcrita
conteudo_id: 8911
video_id: "0971b282-7dd7-41f7-a871-f09f04cee979"
temas: []
---

# Teste unitário do model de imagem do video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Medias do vídeo](f338-m29-medias-do-video.md)

← [Criar trait para gerar uuid no laravel](../m29-medias-do-video/f338-m29-a04-criar-trait-para-gerar-uuid-no-laravel.md) · [Teste de integração da edição da media do video](../m29-medias-do-video/f338-m29-a06-teste-de-integracao-da-edicao-da-media-do-video.md) →

## Transcrição

**[00:00]** Então agora o que a gente vai fazer? Vou criar o nosso teste unitário para aquele nosso módulo de imagem, que é as imagens do vídeo. Eu vou copiar com base nesse nosso media, media unitest, já que ele tem até as braces que precisa, não vou precisar mudar poucas coisas, mas antes deixa eu só dar uma removida nele aqui, limpar umas coisinhas. Vou remover tudo aquilo que eu não estou utilizando e nem vou utilizar. Certo? Deixa eu agora dar um ctrl shift s nele e salvar ele agora com o nome de image video unitest, porque o nome do nosso módulo é justamente este. Vou cobrir isso mesmo para não falar besteira. Contador de app, módulos, nós temos aqui o nosso image video, perfeito. Então eu vou testar este cara. Eu vejo que ele também está bem pelado.

**[00:47]** E agora vamos definir então, qual que é o nosso módulo que eu vou testar? Image video, então deixa eu arrumar aqui. Vamos testar o nosso image video. Como que eu passo o módulo correto, as traces que ele precisa ter. Essa é o edit rate, perfeito. Quais são os fillables que precisa ter lá? Deixa eu abrir aqui o nosso, aqui de migration. Ele precisa ter o video ID que eu não preciso colocar, que a gente já estere a partir do relacionamento. Vou passar o path e o type, bem simples. Então file, nem é file é o path, é só o path e o type. O type é só para não saber se é um banner, se é um thumb, se é um thumb half. Os castings estão ok. Estes castings aqui, se eu tivesse muitas modificações, eu poderia deixar lá no nosso próprio model test case. Faria mais sentido, mas enfim.

**[01:39]** Então deixa eu rodar aqui o teste para falhar. CTRL ALT F, falhou, tem que falhar mesmo. E agora vamos corrigir o nosso módulo. Vamos começar pelo nosso módulo, colocar na trait. Este módulo aqui agora vai utilizar essa trait. Um erro a menos. O table está ok, o relacionamento está ok. Vamos colocar agora o próximo, que é o fillable. O fillable tem que ter esses dois aqui, que é o path e o type. Um protected, fillable, path e o type. Faltam nossos castings também, deixa eu só copiar aqui do vídeo, fica mais fácil para a gente. Do vídeo, pode ser do mídia, tanto faz. Está ok.

**[02:25]** Tem que colocar o nosso incrementing, porque lá no nosso base unit test tem esse teste, para garantir isso. Beleza? Este caso aqui, este cache, eu também poderia deixar ele na trait, não tem problema. Porque como a gente testou a trait ali, poderia ter centralizado lá e funcionaria. Mas, sem paz. Não está uma má prática não, de forma alguma. Muito pelo contrário. Vamos rodar de novo e vamos ver se passa de primeira. E, passou de primeira. Então 4 exceções e o nosso módulo de image do vídeo também está bem feitinho. É isso aí e bora para a nossa próxima aula.

---

← [Criar trait para gerar uuid no laravel](../m29-medias-do-video/f338-m29-a04-criar-trait-para-gerar-uuid-no-laravel.md) · [Teste de integração da edição da media do video](../m29-medias-do-video/f338-m29-a06-teste-de-integracao-da-edicao-da-media-do-video.md) →
