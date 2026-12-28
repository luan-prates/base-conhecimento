---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Medias do vídeo"
aula: 11
titulo: "Teste de integração e validar que banner realmente foi atualizado"
duracao: "04:03"
status: transcrita
conteudo_id: 8917
video_id: "03e22975-bec0-4729-8cbd-a4a035390b6c"
temas: []
---

# Teste de integração e validar que banner realmente foi atualizado

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Medias do vídeo](f338-m29-medias-do-video.md)

← [Teste de integração e atualizar o banner do video](../m29-medias-do-video/f338-m29-a10-teste-de-integracao-e-atualizar-o-banner-do-video.md) · [Refatorar o update media e usar sigle responsability principle](../m29-medias-do-video/f338-m29-a12-refatorar-o-update-media-e-usar-sigle.md) →

## Transcrição

**[00:00]** Agora a gente já fez o teste para verificar quando, por exemplo, eu altero a imagem, ou seja, eu altero o objeto de valor da entidade, passo isso para o repositório e realmente estou atualizando esse valor no banco de dados, exatamente o outro teste que a gente fez para o caso da mídia, agora a gente vai fazer aqui para a imagem. Então o que a gente tem que fazer neste caso daqui? Eu vou setar um novo objeto de valor para esse cara, vamos depois fazer outros testes aqui, vamos agora fazer o nosso entity, set banner file, passo o novo objeto de valor e está certinho, exatamente isso, de primeira, o pilot ajudou, certo, chamo o nosso update mídia, estou até brincadeira com o que ele está fazendo aqui, então chamei o update mídia para não esquecer em qualquer hora, e agora vou verificar no banco se os dados estão ok, ou seja, foram atualizados, posso verificar, vou verificar para ver se não violou o tipo, interessante, o vídeo ID ok, e agora a imagem é teste 2, e eu vou verificar a quantidade no banco, agora faz sentido para caramba, eu chamei aqui o update duas vezes, interessante, permanece apenas um registro no banco, legal, bota agora, opa, encontrou zero e aqui esperado um, vamos ver, vou pegar mídias vídeo, aqui é images vídeo, bota de novo, e está passando, legal, para finalizar, eu posso pegar aqui a entidade que não retornou,

**[01:46]** isso aqui já vai falhar, vou fazer um asset not null, no caso estou pegando o nosso banner file, isso aqui vai falhar, porque a gente não retornou o banner file, então para retornar ele, para resolver esse erro aqui, falta fazer isso aqui, no nosso próprio método convert to entity, então aqui, encontrou zero, agora a gente tem o nosso banner, eu pego o relacionamento banner, agora seto o banner, seto o banner file, aqui eu passo o value object de mês, não tem esse value object aqui, deixa eu importar ele, mês, perfeito, pode dar uma dinâmica bem legal para a gente desenvolver aqui, aqui eu seto o path do banner, e só isso, é bem simples, não precisa nem ter passado o parâmetro aqui, passa assim, para não enxugar, deixar com menos linhas ainda, só mais para a imagem, perfeito, bota de novo, e vamos ver se vai passar, olha não passou, um argumento tipo string, mas recebeu um, vamos ver por que, seto o banner, value object em mês, e ele

**[03:37]** espera no construtor, no parâmetro path, um string, um banner, aqui é path, vai ser isso mesmo, bota aqui de novo, e passou, é isso aí, e bora para a nossa próxima aula.

---

← [Teste de integração e atualizar o banner do video](../m29-medias-do-video/f338-m29-a10-teste-de-integracao-e-atualizar-o-banner-do-video.md) · [Refatorar o update media e usar sigle responsability principle](../m29-medias-do-video/f338-m29-a12-refatorar-o-update-media-e-usar-sigle.md) →
