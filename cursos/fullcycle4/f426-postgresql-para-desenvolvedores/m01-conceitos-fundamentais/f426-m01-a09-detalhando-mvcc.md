---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Conceitos fundamentais"
aula: 9
titulo: "Detalhando MVCC"
duracao: "05:25"
status: transcrita
conteudo_id: 18689
video_id: "4cf323eb-eef2-4d7a-8cea-7f34a432c8a6"
temas: []
---

# Detalhando MVCC

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Conceitos fundamentais](f426-m01-conceitos-fundamentais.md)

← [Arquitetura e MVCC](../m01-conceitos-fundamentais/f426-m01-a08-arquitetura-e-mvcc.md) · [MVCC na pratica](../m01-conceitos-fundamentais/f426-m01-a10-mvcc-na-pratica.md) →

## Transcrição

**[00:00]** Bom, pessoal, vamos começar então aqui a nossa segunda parte desse primeiro módulo que a gente está falando um pouquinho de arquitetura do Postgres e de alguns conceitos. Vamos falar agora do que é o conceito mais importante para um desenvolvedor que está utilizando o Postgres, que é o MVCC. O MVCC é o conceito que garante que a gente tenha... concorrência de transações no banco sem nenhum tipo de bloqueio. Vamos tentar fazer uma analogia aqui, tentar simplificar e dar algum exemplo aqui. Acho que todo mundo já trabalhou, já viu como funciona o Google Docs. O Google Docs, quando você faz uma alteração, ele não apaga a versão antiga do documento, ele cria uma versão nova.

**[00:54]** Isso permite que outros usuários continuem lendo a versão antiga enquanto você está editando essa nova versão. Isso é basicamente o MVCC. Ele cria um histórico de versões. Então, ele segue uma regra de ouro. Leitores nunca bloqueiam escritores e escritores nunca bloqueiam leitores. Isso é o que garante a alta disponibilidade. Cada transação vai ver uma snapshot. consistente dos dados no momento em que a transação começou. Certo? Como que é implementado? Como que o Postgres implementa o MVCC para garantir essa disponibilidade, essa concorrência? Bom, ele utiliza outros dois conceitos aqui. Ele utiliza as tuplas, que as tuplas são as versões das linhas, e ele utiliza os Transaction IDs.

**[01:57]** Cada tupla, como que isso se relaciona? Cada tupla tem duas colunas ocultas, que é o Xmin e o Xmax. O Xmin é o ID da transação que criou aquela tupla. E o Xmax é o ID da transação que marcou aquela tupla como morta. Que marcou ela como não mais crucial, não mais certa, não mais correta. Ela deixou de existir. apesar dela não ter desaparecido da base, não ter sido deletada, o XMAX mostra que aquela tupla não é mais para ser lida, vamos dizer assim. Vou tentar falar um pouquinho, vou falar aqui um pouquinho mais detalhado disso.

**[02:45]** Por exemplo, o Postgres, quando você faz um update, ele não atualiza aquela linha que você está dando update naquele lugar, naquele dado. Internamente, ele executa duas operações. Ele faz um delete e ele faz um insert. Ele marca a tupla antiga como morta, ou seja, ele preenche o xmax, e ele cria uma tupla nova, com os dados do tuple date, com o novo xmin. Isso, como você sempre está criando tuplas novas, isso causa um dos principais problemas que eu comentei na primeira parte, o bloat, o inchaço. E é por isso que torna o autovac, o processo que a gente falou há pouco tempo, tão importante.

**[03:32]** Porque ele vai resolvendo essa questão durante o dia a dia, o runtime do banco. Então, como você preenche um xmax e cria uma tupla nova com xbin, quando você der um select, ele vai seguir uma regra. E ele sempre exibe... a tupla que tem o Xmin comitado e o Xmax é nulo ou não comitado. No caso, você fez o update e ainda não deu o commit, por exemplo, vai mostrar a antiga. E se você fez o commit, como o Xmin está comitado e o Xmax está nulo, ele vai mostrar a nova. No slide anterior, eu falei sobre o snapshot. Então, vamos tentar associar as duas coisas. Quando você começa uma transação, O Postgres vai tirar uma foto do estado do banco naquele momento, vai tirar a snapshot.

**[04:28]** Essa snapshot contém a lista de transações ativas naquele momento. Então, quando a tupla é divisível? A tupla é divisível se o Xmin dela for committed e não está no snapshot de transações ativas. E o Xmax dela ainda não foi committed. Então, isso garante a consistência e evita o dirty read, a leitura suja. Esse conceito é crucial para entender como o PostgreSQL funciona, como eu falei. Vamos fazer o seguinte, vou fazer a nossa primeira demonstração prática, mostrando isso, como que duas sessões navegam e interagem quando uma transação ainda está em execução, o outro select está acontecendo.

**[05:18]** A gente vai ver essa questão do versionamento de linha. Na prática. Até o próximo vídeo, pessoal.

---

← [Arquitetura e MVCC](../m01-conceitos-fundamentais/f426-m01-a08-arquitetura-e-mvcc.md) · [MVCC na pratica](../m01-conceitos-fundamentais/f426-m01-a10-mvcc-na-pratica.md) →
