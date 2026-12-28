---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Conceitos fundamentais"
aula: 10
titulo: "MVCC na pratica"
duracao: "06:01"
status: transcrita
conteudo_id: 18690
video_id: "26ce4306-8e84-42d3-98fa-edfb5241c627"
temas: []
---

# MVCC na pratica

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Conceitos fundamentais](f426-m01-conceitos-fundamentais.md)

← [Detalhando MVCC](../m01-conceitos-fundamentais/f426-m01-a09-detalhando-mvcc.md) · [Diferenciais](../m01-conceitos-fundamentais/f426-m01-a11-diferenciais.md) →

## Transcrição

**[00:00]** Bom pessoal, vamos dar uma olhada então aqui no MVCC sem ação, né? Vamos simular uma concorrência. Eu vou abrir aqui no terminal duas sessões, uma que vai dar a SELECT, a outra vai dar um UPDATE, e aí a gente vai ver como esse UPDATE interage com o SELECT da primeira sessão, tá? A ideia aqui é a gente ver que a sessão 1 continua vendo o valor antigo, mesmo depois do UPDATE da sessão 2, antes dela efetuar o COMMIT. Vendo aquela questão do X-MIN e X-MAX que eu falei, tá bom? E a gente vai ver como então o MVCC protege a sessão 1 de ver dados não comitados, ou a leitura suja, como eu falei. Certo? É para ser uma demonstração bem simples, é realmente para a gente entender aqui o conceito, tá bom? Eu estou aqui com duas sessões abertas, então, no mesmo banco.

**[00:52]** Vamos primeiro criar uma tabela aqui de teste, só para a gente... Consegui fazer essa demonstração. Então vamos lá. Vamos criar uma tabela. Chamada MVCC. Ela vai conter então um ID, que vai ser uma PRIMARY KEY, certo? Ela vai conter mais um campo aqui, que eu vou chamar de nome. Vai ser um VARCHAR. O ID. O nome. E ela vai ter mais um campo aqui, que é o valor. Valor. Certo? Então vamos lá. Criar a tabela MVCC. Beleza. A tabela está criada. Agora a gente tem que popular essa tabela, né?

**[01:39]** A gente tem que inserir alguma informação. Então vamos fazer um INSERT aqui. Um INSERT na MVCC. De nome e valor. E os valores vão ser... Vamos lá. Produto A. E o valor vai ser 100. Pronto. E assim já dá... já dá para a gente ter um INSERT no MVCC, não o valor, valores. Beleza, o INSERT está feito. Então agora, se eu der um SELECT nela, como eu não abri transação, eu não fiz o BEGIN, não fiz COMMIT, a gente está executando direto aqui, então isso aqui já está COMITADO. Se a gente der o SELECT, vamos dar um SELECT no MVCC, com ID igual a 1. Vamos ver se vai voltar.

**[02:32]** Tá aí. Então a gente tem aqui, a tabela criada, com uma linha aqui, produto A, valor 100, que foi o INSERT que eu coloquei acima. Legal. Então, como que a gente vê aqui, relacionado àquilo que a gente falou no vídeo anterior? Essa linha, ela tem aqui duas colunas ocultas, que são o XMIN e o XMAX. O XMIN foi populado com o XID, o Transaction ID do meu INSERT, e o XMAX está nulo. Então, quando eu dou esse SELECT, essa linha aparece. Vamos aqui, na segunda sessão, eu vou dar o mesmo SELECT, só para a gente ver que está na mesma sessão. MVCC, o R é igual a 1.

**[03:19]** Então, como lá o XMIN está preenchido e o XMAX não está, está aí, a gente volta à mesma informação. Legal. Então, como que a gente vai ver agora o MVCC em ação? Nessa seção 2, eu vou abrir uma transação aqui. Begin. Pronto. Abriu uma transação. E eu vou atualizar. Essa linha. Então vamos lá. Update. MVCC. 7. Valor. Igual. Vamos atualizar aqui para 200. Where. ID. Igual. A 1. Certo? Então eu vou atualizar. Essa linha aí que já existe. Para 200. Está feito o update. Legal.

**[04:08]** Então, se eu repetir o SELECT aqui, o mesmo SELECT que eu fiz antes, eu vou ver 200. Opa, eu vi 100. Por que eu ainda vi 100? Eu não comitei a transação da seção 2. Então, o XMAX dessa tupla ainda não está comitado. Então, na snapshot do banco, a linha que tem um XMIN preenchido e um XMAX nulo não comitado, é a linha, é a tupla que o valor ainda é 100. Então, eu não enxergo o 200 enquanto a transação ainda está executando. Beleza. Como que a gente garante isso, então? Se eu der um commit aqui, eu estou encerrando a transação.

**[04:56]** Comitei. Se eu der o select de novo, o mesmo select, agora eu estou vendo 200. Quando eu efetuei o commit na seção 2, o que aconteceu? A tupla... a versão anterior, foi marcada o xmax, foi comitada, e foi criada uma nova tupla com o xmin comitado e o xmax nulo. Então eu passo a ver o update realizado. Então aqui a gente consegue ver na prática que o leitor não atrapalhou o escritor e vice versa. Enquanto a minha transação de update ainda estava aberta, eu estava enxergando a linha antes do commit. Eu não estava sendo prejudicado na leitura.

**[05:42]** A partir do momento que a minha transação foi comitada, eu passei a dar o select e a linha veio com o valor atualizado por conta disso. Eu acho que assim a gente tem uma visão prática do MVCC e dessa visão de tuplas e transactions ID. Eu acho que é isso para a nossa primeira demonstração. Até mais.

---

← [Detalhando MVCC](../m01-conceitos-fundamentais/f426-m01-a09-detalhando-mvcc.md) · [Diferenciais](../m01-conceitos-fundamentais/f426-m01-a11-diferenciais.md) →
