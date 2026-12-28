---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "CDC - Agregado de Categoria"
aula: 8
titulo: "Teste do evento de leitura de registro"
duracao: "02:17"
status: transcrita
conteudo_id: 11838
video_id: "61f8c511-3273-404f-853d-47036ab76fab"
temas: []
---

# Teste do evento de leitura de registro

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [CDC - Agregado de Categoria](f337-m08-cdc-agregado-de-categoria.md)

← [Teste do evento de exclusão de registro](../m08-cdc-agregado-de-categoria/f337-m08-a07-teste-do-evento-de-exclusao-de-registro.md) · [Criação do consumidor](../m08-cdc-agregado-de-categoria/f337-m08-a09-criacao-do-consumidor.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. E bom, nós já trabalhamos aqui com os eventos de criação de registro, atualização de registro e exclusão de registro. Seria só isso, porém nós temos também um tipo de operação especial, conforme eu já mostrei pra você, que é a operação de leitura, que acontece simplesmente no momento em que nós configuramos o nosso conector, ele se conecta ao banco de dados e ele tira um snapshot do banco de dados. Em alguns casos pode ser que a gente queira simplesmente ignorar estes eventos, porque as duas aplicações vão começar a rodar ao mesmo tempo, ou a gente tirou um snapshot já do banco de dados de origem e já criou um banco de dados de destino com essas informações iniciais, então basta nós ignorarmos esses registros. Porém, para o nosso caso, acho que faz sentido nós considerarmos esses eventos de leitura como nós consideramos os eventos de criação de registro. Então o DBism vai tirar o snapshot e quando o nosso consumidor começar a rodar, ele vai ler todas essas informações, todos esses eventos que vieram desse snapshot. Então vai ser bem simples, basta nós criarmos uma cópia deste método aqui, duplicarmos o método que nós utilizamos para testar a operação de criação, eu vou colar ele aqui, e agora quando a operação for de leitura, isRead, também vai salvar a categoria. Deixa eu alterar aqui o displayName, e agora ao invés de R de C, na verdade de create, nós teremos R de read, e todas as

**[01:40]** demais informações aqui permanecem a mesma. Então não alterou nada, a única coisa que alterou foi a operação. Então, na verdade, nós podemos fazer o seguinte, nós podemos criar aqui uma theory, ou nós podemos deixar dessa forma. Eu acho que faz até mais sentido nós deixarmos dessa forma aqui, para mostrar de forma explícita a nossa intenção. Então vou manter aqui desse jeito, e para os testes do nosso consumidor, eu acho que era isso aqui. Temos quatro cenários de teste para cada uma das operações. Espero que você esteja gostando, e nós nos vemos na nossa próxima aula.

---

← [Teste do evento de exclusão de registro](../m08-cdc-agregado-de-categoria/f337-m08-a07-teste-do-evento-de-exclusao-de-registro.md) · [Criação do consumidor](../m08-cdc-agregado-de-categoria/f337-m08-a09-criacao-do-consumidor.md) →
