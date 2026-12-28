---
tipo: aula
curso: "Analista de Dados"
disciplina: "Analisando Dados com Pandas & SQL"
modulo: "Onboarding"
aula: 4
titulo: "Quando usar cada um"
duracao: "04:19"
status: transcrita
conteudo_id: 1617
video_id: "05d7f4af-51aa-4470-90e6-801914c97e91"
temas: []
---

# Quando usar cada um

[Analista de Dados](../../00-analista-de-dados.md) › [Analisando Dados com Pandas & SQL](../da08-analisando-dados-com-pandas-sql.md) › [Onboarding](da08-m01-onboarding.md)

← [SQL x Pandas](../m01-onboarding/da08-m01-a03-sql-x-pandas.md) · [Como tirar suas dúvidas?](../m02-apresentacao-do-curso/da08-m02-a01-como-tirar-suas-duvidas.md) →

Material: <https://drive.google.com/file/d/18emrDlJKMo_zojpm3WCJVFli4cZ1kJdE/view?usp=sharing>

## Transcrição

**[00:00]** E aí, pessoal, para fechar agora esse nosso módulo introdutório de SQL e pandas, eu quero discutir quando usar cada um, tá? Então, eu fiz um desenho de novo aqui, colocando um pouquinho mais de informações em relação ao que é possível fazer com SQL e com pandas, quando a gente trata a base de dados relacionais. Como eu comentei anteriormente, o SQL tem uma série de operações aqui que eu acho que são mais pertinentes a gente fazer do lado do SQL. Até daria para fazer do lado do pandas, mas eu acho elas muito boas de serem feitas com SQL quando a gente quer lidar com esse tipo de dados. E aí seriam elas, leituras de dados, deletar informações dessas bases, inserir e atualizar novos dados. Só que existe um ponto aqui no meio do caminho, que seriam operações que a gente faz no processo de leitura. Então, para explicar o que seriam essas operações, vamos pensar um seguinte exemplo.

**[00:47]** Imaginem que vocês têm uma empresa e vocês têm um banco de dados com os clientes de vocês, aquele mesmo exemplo que eu dei há duas aulas atrás. Nessa base de dados a gente pode ter, por exemplo, o nome dos clientes, endereço deles, idade, gênero, a gente pode ter quanto eles já gastaram na empresa nos últimos meses, as últimas compras. Imaginem que a gente está utilizando comandos SQL e a gente quer puxar algumas informações como, por exemplo, banco de dados, me diga qual que é a média de gasto de homens e mulheres nascidos de tal ano até tal ano no ano passado. Reparem que aqui a gente tem um componente de leitura, que seria puxar essas informações dos dados, só que tem muita coisa que está acontecendo aqui no meio do caminho, na parte de leitura. Eu quero fazer um filtro nessas informações, ou seja, homens e mulheres que nasceram de tal data até tal data no ano passado e tem uma operação que eu estou fazendo aqui no meio, que é calcule a média de faturamento, a média de gasto de cada um deles.

**[01:42]** Nesse tipo de caso, a gente poderia escolher tanto o Pandas aqui quanto o SQL para poder fazer essas operações. Vocês vão perceber que no mercado é muito comum as pessoas utilizarem SQL para isso. E aí os conhecimentos de SQL passam a ser muito abrangentes, muito maior do que eu vou dar para vocês aqui. Aqui a gente vai aprender os comandos principais e são os comandos que eu julgo necessários para lidar com SQL, só que o SQL vai muito além disso. E por que eu não vou ensinar isso para vocês? Porque eu não acho necessário, sendo bem sincero. Eu e minha equipe, a gente trabalha nos últimos oito anos com uma série de bases de dados diferentes, a gente sempre utilizou o Pandas para fazer praticamente isso. Por mais que haja uma série de conceitos de SQL aqui no meio, eu quero mostrar que não é necessário que vocês dominem todos eles.

**[02:28]** Dominando os principais conceitos de SQL, vocês vão conseguir utilizar tudo do Pandas aqui para poder fazer esses filtros, operações, agrupar de uma forma muito mais eficiente, muito mais inteligente e até intuitiva, eu diria, do que usar o SQL. Então saibam que existem muitas outras coisas de SQL a serem aprendidas, mas eu não julgo necessário. Eu acho que nesse ponto aqui, quando há uma sobreposição de habilidades que as duas tecnologias conseguem lidar, eu acho que é perda de tempo vocês aprenderem tudo o que dá para fazer com SQL e tudo com o Pandas. Eu prefiro que vocês entendam a parte do Pandas daqui e foquem em aprender e exercitar bastante isso. Esquecer isso aqui do SQL, precisaria de muito estudo, muita técnica ali, eu acho que seria uma habilidade repetida e não faria sentido. Por fim, SQL, a gente vai manter o básico. Nós vamos manter essa parte aqui no módulo de SQL, vocês vão ver como fazer essas operações com elas e vamos entender como lidar com isso aqui dentro do Pandas e como o Pandas vai resolver todas essas questões aqui.

**[03:24]** Na próxima aula, a gente vai entrar, de fato, no primeiro módulo desse curso, que é o curso de Pandas. Ele vai ser o que vai ter uma quantidade de conteúdo bem grande, vai ter muito exercício, muito projeto. Todos os projetos que vêm a seguir no curso, eles são orientados em Pandas e entender as operações, a manipular os dados ali dentro. E a parte de SQL, vocês vão ver que é bem simples, é praticamente a leitura dos dados. É o select, é aquelas principais lógicas que estão aqui na esquerda. O módulo de SQL vai ser bem simples, eu vou sempre apresentar os comandos para vocês e o par deles dentro do Pandas, como resolver cada uma dessas coisas. Eu só vou lembrar aqui que esse curso originalmente tinha o nome de análise de dados com Pandas, então não reparem se eu ficar chamando assim análise de dados com Pandas, porque os conceitos não estão desatualizados, é só esse nome que eu tive que trocar ao longo do tempo para manter o curso 100% funcional para vocês.

**[04:10]** Então, espero que tenha ficado claro a diferença entre as duas. Quando usar o SQL e quando não usar, mas eu acho que esses conceitos vão se fixar na prática. Vamos lá.

---

← [SQL x Pandas](../m01-onboarding/da08-m01-a03-sql-x-pandas.md) · [Como tirar suas dúvidas?](../m02-apresentacao-do-curso/da08-m02-a01-como-tirar-suas-duvidas.md) →
