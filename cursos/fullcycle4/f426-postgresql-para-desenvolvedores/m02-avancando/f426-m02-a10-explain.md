---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Avançando"
aula: 10
titulo: "Explain"
duracao: "04:27"
status: transcrita
conteudo_id: 18680
video_id: "1688eca5-ecba-4c65-bb12-e1ce71324b1f"
temas: []
---

# Explain

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Avançando](f426-m02-avancando.md)

← [Indices](../m02-avancando/f426-m02-a09-indices.md) · [Hands on 4](../m02-avancando/f426-m02-a11-hands-on-4.md) →

## Transcrição

**[00:00]** Bom, vamos falar então aqui um pouquinho do comando explain para entender e analisar como que está sendo a execução de uma query dentro do nosso banco, certo? O comando explain é a ferramenta de diagnóstico de performance, né? Ele mostra o plano de execução que o otimizador de consultas do próprio PostgreSQL criou, certo? Olha lá o Explain Analyze, né? Ele executa a consulta, quando você faz o Explain Analyze, ele executa a consulta e mostra o plano real de execução. Quando você vê o plano, é legal você prestar atenção em algumas coisas. Por exemplo, o Actual Time é o tempo que aquela consulta levou em milissegundos.

**[00:55]** E também é importante você ver... Os rows, a quantidade de linhas retornadas e também o custo estimado pelo otimizador. Se você tem o plano estimado que ia retornar uma linha, mas na verdade retornou um milhão de linhas, então provavelmente esse plano está ruim e isso indica, por exemplo, que... as estatísticas da tabela estão desatualizadas. Então, existe um outro comando que é o Analyze, que pode ajudar o planejador de execuções a escolher um plano melhor de execução. Certo? Quando você analisa o plano de execução, ele vai ter lá escrito...

**[01:45]** Ele pode ter alguns gargalos que você pode identificar. Um deles é ler como foi feita a consulta. Se tiver escrito lá sequential scan, é porque ele fez uma varredura completa da tabela. Ou seja, provavelmente se essa tabela tem índice, ele não foi utilizado. Ou, se ela não tiver índice, é exatamente por isso. Ele fez um scan sequencial, um sequential scan. Ele é o mais lento, né? Então, pense assim, você tem uma tabela muito grande, ele vai varrer a tabela em... de fora a fora para depois selecionar o que você filtrou na sua query. E você tem o index scan, que aí você está utilizando um índice dentro dessa consulta e ele vai ser sempre mais rápido.

**[02:32]** Vamos falar aqui então de alguns tipos de scan. A gente tem o sequential scan, como eu falei, que ele faz a varredura completa em tabelas grandes. O principal é a gente minimizar ou não ter sequential scan quando a gente tem consultas muito recorrentes em uma tabela grande como essa. Você tem também o IndexScan, como eu falei, que ele utiliza diretamente o índice para fazer a consulta. E tem um pouco mais complexo, que é o BitmapHeapScan. O que ele é? Ele usa o índice para criar... um bitmap, um mapa de bits aqui que vão ser lidos e depois busca os dados nesse bitmap. Ele é eficiente quando você tem consultas que voltam muitas e muitas e muitas linhas. Ele é mais complexo de se entender porque ele é utilizado em consultas mais complexas. Pensem em bancos de dados, tabelas muito grandes ou joins muito grandes.

**[03:49]** Provavelmente o bitmap ReScan é o que vai ser utilizado e quando você der um explain lá, você vai ver esse tipo de scan na sua consulta. Então vamos lá, a gente tem que reduzir aqui sequential scans. O explain ajuda a gente a entender... se o índice está sendo utilizado corretamente ou se o índice não está sendo utilizado corretamente. Vamos fazer uma prática aqui rapidinho para entender, mostrar uma otimização dessa, uma consulta lenta e como o índice torna essa consulta um pouco mais rápida. Vamos fazer essa prática aqui no próximo vídeo.

---

← [Indices](../m02-avancando/f426-m02-a09-indices.md) · [Hands on 4](../m02-avancando/f426-m02-a11-hands-on-4.md) →
