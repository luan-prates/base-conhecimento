---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 19
titulo: "Ajuste na configuração de mapeamento"
duracao: "03:12"
status: transcrita
conteudo_id: 10356
video_id: "fa991840-dbf5-40b1-a2e4-65e7fb3e0ad5"
temas: []
---

# Ajuste na configuração de mapeamento

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Delete com as entidades do agregado](../m17-videos-repository/f336-m17-a18-delete-com-as-entidades-do-agregado.md) · [Implementando o Get por Id simples](../m17-videos-repository/f336-m17-a20-implementando-o-get-por-id-simples.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. Nesta aula a gente vai dar prosseguimento, né? Na última aula acabou que o Deletion of All Properties, a gente acabou ajustando um ponto ali que acabou, né, quebrando ali, ainda bem que a gente tem testes aí pra verificar tudo sempre, né, fazer os testes de regressão. Acabou quebrando e voltando aquele erro que a gente havia pegado lá no nosso update, né, Ants and Values. Pra gente continuar aqui, pra gente passar pra frente, o que a gente vai fazer? A gente vai lá no nosso Video Configuration e acabou que aquela linha que eu havia tirado realmente fez um pouco de falta ali, né? Então, por ora, o que a gente vai fazer? A gente vai adicionar aqui de volta. Esse cara vai ser o If1, HasForeignKey e aqui Media.

**[00:47]** Aqui é quem vai ter a ForeignKey, né, apontando pra quem, na verdade. HasForeignKey, Media, belezinha. Só que aqui, assim, depois que a gente terminar ali tanto o nosso Get quanto a nossa Distagem, a gente vai voltar nesse carinha aqui e a gente vai jogar no Banco de Dados, né, pra ficar um pouco mais palpável pra vocês. No final, a gente vai pegar e executar esse DBContext que a gente fez, né, fazer ele criar uma estrutura de banco ali e a gente vai analisar essa estrutura de banco juntos, né, só pra eu mostrar o porquê que esse carinha aqui com o HasForeignKey tem um tradeoffzinho ruim.

**[01:32]** Mas, só pra a gente já passar e seguir, aí depois a gente vai, jogando no banco, vai até ficar melhor pra mim também, pra eu entender certinho esse tradeoff que eu tô pensando que ele tá fazendo, ele vai fazer de fato, né, que é, ele vai, no Trader, ele vai acabar criando na nossa tabela de vídeo, ele vai criar o ID do Trader. Mas no Media, se eu tô lembrando corretamente, na tabela ali da entidade Media, que é a mesma tabela, né, vai ser a tabela Media, a mesma tabela do Trader, ele vai usar o mesmo ID do nosso vídeo pra a Media, né. Claro que tá ok também, né, ele vai conseguir se encontrar e se achar, mas eu queria que ele gerasse um ID próprio da Media e colocasse esse ID na tabela do vídeo. Então, no finalzinho aqui desse capítulo, na hora que a gente estiver ali já com o nosso guest e com a nossa listagem prontas, a gente volta aqui e dá um foco na modelagem das tabelas do banco de dados, gente.

**[02:24]** Inclusive, faz ele criar a tabela, olha a tabela, altera, olha outras maneiras, né, enfim. E vai andando ali conforme a gente for vendo que a gente precisa ajustar, né, que eu acho que vai ter um... Somente aqui, né, o restante tá tudo ok, somente aqui eu acho que vai ter um pequeno ajuste que a gente vai precisar fazer, mas como esse ajuste vai ter que ser jogando na tabela e olhando, vai ser melhor a gente fazer na próxima etapa. Por hora, isso aqui que a gente, voltando esse cara pra cá, ele já vai passar em todos os testes. Então, tá tudo certinho, beleza? Só, né, só ajustando esse ponto aí. E bom, na verdade essa aula ficou só por esse ajuste, né, vou estar encerrando ela aí. E na próxima aula a gente parte pro guest, belezinha?

**[03:09]** Obrigadão por estar comigo em mais uma aula e até a próxima. Valeu!

---

← [Delete com as entidades do agregado](../m17-videos-repository/f336-m17-a18-delete-com-as-entidades-do-agregado.md) · [Implementando o Get por Id simples](../m17-videos-repository/f336-m17-a20-implementando-o-get-por-id-simples.md) →
