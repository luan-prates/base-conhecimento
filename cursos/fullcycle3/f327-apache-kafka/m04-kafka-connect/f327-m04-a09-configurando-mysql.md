---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Kafka Connect"
aula: 9
titulo: "Configurando MySQL"
duracao: "04:45"
status: transcrita
conteudo_id: 7220
video_id: "c7edb471-bdeb-4db8-b200-5d1b05b1b2b4"
temas: []
---

# Configurando MySQL

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Kafka Connect](f327-m04-kafka-connect.md)

← [Verificando Kafka Connect no Control Center](../m04-kafka-connect/f327-m04-a08-verificando-kafka-connect-no-control-center.md) · [Configurando conector do MySQL](../m04-kafka-connect/f327-m04-a10-configurando-conector-do-mysql.md) →

## Transcrição

**[00:00]** Bom pessoal, o seguinte, no nosso vídeo anterior a gente fez um tour rápido ali no Compliance Control Center, a gente viu que o Kafka Connect foi reconhecido, está tudo rodando no ar, a gente está trabalhando com o Docker, então facilita muito mesmo a nossa vida. Porém o que a gente vai fazer agora? A gente vai fazer uma configuração bem interessante para a gente conseguir trabalhar ali com o nosso MySQL. Você vai entender aqui que por padrão ele já criou pra gente um banco de dados chamado FullCycle, senha root, usuário root, esse banco de dados ele já está com os logs binários configurados, então o que eu vou fazer agora aqui com a gente?

**[00:47]** Eu quero entrar nesse banco de dados, então vou fazer o seguinte, eu vou até colocar aqui para ficar um pouco melhor para você ver, vou aumentar aqui minha fonte para ficar melhor. Então vou dar um docker compose ps, vou pegar o nome aqui do MySQL, esse aqui é aluno-mysql1, isso que você vai fazer baseado no nome que você encontrar, e aqui eu vou dar um docker exec-ip, o nome, o meu container, que eu vou colocar aqui como bash. E agora eu vou entrar no MySQL, então vou dar um mysql-root-p, o nome do meu banco de dados, ele vai pedir a senha, eu vou digitar root, e eu tô aqui no meu banco de dados agora, então eu já tô dentro do meu banco FullCycle. Se eu der aqui um show tables, você vai ver que eu não tenho nenhuma tabela, e agora a gente vai criar a nossa tabela, e a nossa tabela vai ser uma tabela muito complexa. Olha só que interessante, eu vou dar um create-table-categories, onde eu tenho um id, que legal, que é um int, aqui pra gente, autoincrement, eu acho que é assim que se escreve o autoincrement no MySQL, o nome da categoria, que é um varchar 255, legal, e só, que tá bom.

**[02:31]** Vamos dar aqui, opa, então o autoincrement, e eu preciso da primary key, né, vamos lá, primary key. Prontinho, criei minha tabela, tá, lembrei como é que se faz SQL, então eu vou colocar aqui um show tables, aqui pra gente, então eu tenho uma tabela chamada categories, se eu dar um dest aqui, categories, apareceu aqui pra mim o nome e o id, legal, vou inserir um dado aqui pra gente, tá, então vamos lá, insert into categories, eu vou colocar aqui, qual nome que eu posso utilizar será, hein, vamos lá, velhos, aqui eu vou colocar, vamos ver, eletrônicos, eu dito errado, categories, categories, e aqui eu vou colocar, aqui o nome, né, velhos aqui pra gente, então vamos lá, select, asterisco, categories, e eu tenho aqui os nossos eletrônicos, então a gente já tem o MySQL rodando, a gente tem uma tabela criada no banco de dados full cycle, chamada de

**[04:16]** eletrônicos, maravilha aqui pra gente. Agora que a gente tem essa configuração, a gente vai começar o processo de fazer o que? Criar, configurar um conector, pra que esse conector acesse, tá, pra gente, esse MySQL, tá, nesse nosso banco de dados full cycle, por exemplo, e jogue essa parada no Kafka pra gente. Então vamos fazer isso no nosso próximo vídeo.

---

← [Verificando Kafka Connect no Control Center](../m04-kafka-connect/f327-m04-a08-verificando-kafka-connect-no-control-center.md) · [Configurando conector do MySQL](../m04-kafka-connect/f327-m04-a10-configurando-conector-do-mysql.md) →
