---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 26
titulo: "Teste e2e update de video"
duracao: "03:42"
status: transcrita
conteudo_id: 9218
video_id: "0d66e6f1-39b1-4143-bd74-82374e348231"
temas: []
---

# Teste e2e update de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Corrigir paginação com relacionamentos](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a25-corrigir-paginacao-com-relacionamentos.md) · [Update do video](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a27-update-do-video.md) →

## Transcrição

**[00:00]** Vamos agora então fazer o nosso teste de update, nosso teste end-to-end de update. Por hora eu vou simplesmente copiar aqui o nosso de create, mudar algumas coisinhas ou outras e depois a gente faz a implementação. Lembrando também aquele problema do nosso controle aqui, a gente vai arrastar ele também para o nosso update, mas depois a gente pode aí, não só pode, nós vamos pensar em técnicas de refatoração, não só desse controle, mas do que puder refatorar. Aliás, no final do curso, acho que pode ser interessante ter um módulo específico igual para a refatoração, que isso aí vai trazer bastante técnicas diferentes para aprimorar o nosso código, que é isso que a gente espera. Então vamos lá. Então o que é que eu vou fazer? Eu vou copiar aqui todo o nosso store, porque ele está bem feito de certa forma, de certa forma ele está bem feito, porque tem um cadastro full com vídeo etc, com tudo aquilo que a gente pode validar.

**[00:49]** Vou dar um ctrl-c nesse cara aqui, vou dar um ctrl-v e vou chamar ele aqui de update, então vou criar o nosso media, vídeo, nosso image, categorias, cast members, aqui no data eu vou chamar de title updated, para a gente verificar que realmente atualizou, description eu vou chamar de task updated, no yearlong a gente não precisa disso, duration não preciso, rate não preciso, copy não preciso, categorias eu preciso e eu vou passar as mídias também, ou seja, nesse caso vai atualizar as mídias de vídeo.

**[01:35]** Nosso request aqui vai ser do tipo put this, a gente está passando o nosso endpoint, porém aqui eu tenho que criar um vídeo para atualizar ele, deixa eu criar um vídeo aqui primeiro. Um vídeo, pegar o nosso model vídeo, vector, rate, agora eu já tenho um vídeo no banco e eu posso atualizar este vídeo aqui. Então agora eu vou vir aqui no nosso endpoint, o endpoint é a url barra o id do vídeo, no caso é nosso vídeo id, nosso status code vai ser um ok, de 200, a estrutura é a mesma, vou verificar se na tabela de vídeos eu posso verificar a quantidade, para verificar se não incrementou mais um em vez de atualizar, aqui eu vou verificar pelo id e vou verificar se realmente atualizou, então por exemplo eu posso pegar aqui o nosso title, verificar se realmente existe no banco algo com o nome de data title, vou verificar também se atualizou na descrição, beleza, então estou verificando a quantidade de ids, ou seja, para verificar se realmente atualizou a quantidade de ids no banco, por exemplo, até na tabela que faz o relacionamento man to man entre o vídeo e as categorias, verificar se realmente existem registros ali, vai existir já que ele está validando isso para a gente, então não precisa nem verificar se existe ou não, porque vai existir e ele me dá uma resposta, inclusive a gente tem validação para isso, porque a gente fez o nosso teste de integração

**[03:15]** no próprio repositório que garante essa inserção, verificar as mídias e no final deleto o diretório, beleza, está perfeito aqui, o nosso teste de update é isso, se eu rodar obviamente vai falhar, porque a gente não tem implementação ainda, ou seja, o nosso método update não existe ainda, veja, o nosso método update não existe e o que a gente vai fazer na próxima aula é justamente implementar o nosso método update, é isso aí e bora para a nossa próxima aula.

---

← [Corrigir paginação com relacionamentos](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a25-corrigir-paginacao-com-relacionamentos.md) · [Update do video](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a27-update-do-video.md) →
