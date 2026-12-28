---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Repositório de vídeo"
aula: 12
titulo: "Teste de integração atualizar video not found exception"
duracao: "03:11"
status: transcrita
conteudo_id: 8842
video_id: "d078c3a2-29fe-4b88-8114-48a859166b1e"
temas: []
---

# Teste de integração atualizar video not found exception

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Repositório de vídeo](f338-m28-repositorio-de-video.md)

← [Teste de integração método pagination com data providers](../m28-repositorio-de-video/f338-m28-a11-teste-de-integracao-metodo-pagination-com-data.md) · [Teste de integração atualizar video](../m28-repositorio-de-video/f338-m28-a13-teste-de-integracao-atualizar-video.md) →

## Transcrição

**[00:00]** Então agora a gente vai fazer o nosso teste de integração do update, do update do repositório de vídeo. Então, primeira coisa, é testar um cenário onde eu passo um ID inválido, então ele tem que soar um exception, então eu tenho que garantir este comportamento. Vamos criar aqui este teste para isso, teste, update not found, found id, então nesse caso aqui a gente espera, então, test, exception, not found exception, beleza, então estou esperando uma exceção, veja que eu preciso passar a entidade, então aqui o nosso copilot já criou a entidade para mim, básica mesmo, só para a gente passar um valor, e perfeito, já está pronto.

**[00:48]** O código aqui vai falhar, porque a gente não deu essa implementação, e vamos implementar. Novamente apostando para quem pulou essa parte, quem quiser utilizar aqui o copilot, ele vai ajudar demais. Este aqui, a extensão ajuda muito, ela pega outras implementações que a gente fez, implementação que outros devs fez, então eu utilizo a inteligência artificial aqui por trás, e veja que é bem produtivo, em muitos casos ela ajuda, em outros casos ela atrapalha, mas no geral ela ajuda. Então, primeiramente vamos implementar aqui o nosso not found, então, entity db, server, find, onde eu pego a entidade pelo id, se não encontrar este cara, se não encontrar, eu store exception, então eu faço um throw, not found exception, falando vídeo not found, perfeito.

**[01:43]** Caso encontrar, aí eu vou fazer o nosso entity db, e aqui eu faço o update, atualizando as informações do vídeo no banco, e no final, retorno, index, convert, onde eu passo a própria entidade, aqui antes de passar a entidade para ser convertida para o objeto entity, ou seja, o dado no banco para a nossa entidade, eu faço aqui, entity db, refresh, só para atualizar as informações dela nessa variável, depois que atualiza, a gente faz esse update aqui, olha, já implementou para mim, isso é lindo demais, então vamos atualizar aqui já, estou atualizando o id, o título, a descrição, o ano, o rating, a duração, o opennet, vou fazer um casting, embora lá a gente já faça este casting no módulo, então está tranquilo, a equipa está dando erro, é simplesmente um bug daqui, do VSCode, beleza, está ok, vamos rodar aqui para ver, e está passando, daqui a pouco o VSCode cai, demorou um tempinho, mas já corrigiu, então, o nosso teste de not found, já funcionou com sucesso.

---

← [Teste de integração método pagination com data providers](../m28-repositorio-de-video/f338-m28-a11-teste-de-integracao-metodo-pagination-com-data.md) · [Teste de integração atualizar video](../m28-repositorio-de-video/f338-m28-a13-teste-de-integracao-atualizar-video.md) →
