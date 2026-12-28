---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Conceitos básicos"
aula: 4
titulo: "Tipos de monolitos"
duracao: "05:08"
status: transcrita
conteudo_id: 8371
video_id: "6a99a788-b3eb-4b3e-808d-e637915c8703"
temas: []
---

# Tipos de monolitos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Conceitos básicos](f323-m01-conceitos-basicos.md)

← [Monolito em primeiro](../m01-conceitos-basicos/f323-m01-a03-monolito-em-primeiro.md) · [Sistemas monolíticos acoplados](../m01-conceitos-basicos/f323-m01-a05-sistemas-monoliticos-acoplados.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente entendeu que sistemas monolíticos são importantes, vamos entender os tipos desses sistemas monolíticos para que a gente tenha uma visão mais clara desse mundo que acaba pegando muita gente desprevenida às vezes. Então vamos nessa. Existe um livro que é Migrando de Monolitos para Microsserviços, inclusive eu vou deixar aqui a descrição para vocês verem, e o que acontece? Ele diz que tem três sistemas monolíticos principais, três tipos de sistemas monolíticos.

**[00:46]** Vamos lá, um que ele chama de Single Process, um outro que ele chama de Monolitos Distribuídos e um outro tipo que ele chama de Black Box, é do Sam Nimon, depois dá uma olhada, esse livro é bem famoso na realidade. O que a gente mais vai focar nesse módulo aqui é nesse Single Process, e o porquê que eu estou dizendo isso? Porque Black Box, no final das contas, a gente está falando em software de prateleira, ou softwares que a gente não tem acesso. Por exemplo, eu tenho um CRM Salesforce, eu não consigo decompor o Salesforce, eu vou usar ele as is, ou seja, eu vou usar ele como ele é naquele momento, então aquilo ali para mim é um Black Box, legal?

**[01:37]** A gente tem um outro caso que são Monolitos Distribuídos, eu vou dar exemplos para vocês também, mas o nosso grande foco aqui é entender esse tal de Single Process, porque no final das contas, o Single Process é exatamente o sistema monolítico que a gente está acostumado. Eu subo uma unidade de deployment, eu vou fazer as chamadas, esse cara ali vai responder. Quando a gente está falando aqui de Single Process, a gente não está querendo dizer do Process, das Threads, dos Forks, ou qualquer coisa, mas a gente está dizendo que é um sistema mesmo que vai rodar para atender o que a gente está precisando, beleza? Então o que acontece? Vamos pensar aqui para a gente, em relação a esse Single Process que ele está trazendo. Se você olhar essa imagem, eu acho que isso aqui é o resumo, se você olhar isso você já entende na hora do que eu estou falando.

**[02:30]** Ou seja, eu tenho o meu sistema, esse sistema acessa um banco de dados e resolvi aqui os meus principais problemas, legal? Esse é o tal do Single Process que a gente está querendo falar, beleza? Agora o que acontece? Quais são as principais características desse cara? Normalmente quando a gente pensa nesse cara, a gente tem algo que a gente chama de autoacoplamento. O que é autoacoplamento, galera? Provavelmente quando você estudou orientação a objetos, você já ouviu falar bastante em autoacoplamento, baixa coesão, ou baixo acoplamento e alta coesão, mas no final das contas, quando a gente está falando que algo é extremamente acoplado, quer dizer que uma coisa depende diretamente da outra, e para eu levar um pedaço de algo junto, eu tenho que levar o restante junto também.

**[03:30]** Vamos imaginar que eu, minha esposa e os meus quatro filhos, a gente vai querer fazer uma viagem, mas eu não posso falar, eu vou levar, eu vou viajar somente com a minha esposa e vou deixar meus filhos em casa, eles estão juntos, eles estão acoplados, onde a gente vai eles vão juntos, é que nem as nossas bibliotecas, tá? Então quando a gente está falando em autoacoplamento, isso que acaba acontecendo. Outra coisa aqui é que existe também um outro tipo, vamos pensar o seguinte, eu tenho um monolito single process, esse single process ele pode ter uma categorização que é o seguinte, autoacoplamento, os monolitos de autoacoplamento, a gente tem um outro cara que a gente chama de monolitos modulares, a gente vai falar desse cara também, e a gente vai falar dos monolitos modulares com bancos segregados, olha só que interessante, então vamos pensar que esse single process ele pode ser dividido em três, o autocoplamento, o modular e o modular com banco de dados segregados, e é esse cara aqui que a gente vai começar a pensar daqui pra frente, beleza?

**[04:45]** Então no próximo vídeo a gente vai falar especificamente sobre os monolitos de autoacoplamento, você vai entender o porquê que isso acontece, e eu acho que vai ser muito familiar pra você todo esse processo conforme eu for demonstrando, maravilha? Então vamos nessa!

---

← [Monolito em primeiro](../m01-conceitos-basicos/f323-m01-a03-monolito-em-primeiro.md) · [Sistemas monolíticos acoplados](../m01-conceitos-basicos/f323-m01-a05-sistemas-monoliticos-acoplados.md) →
