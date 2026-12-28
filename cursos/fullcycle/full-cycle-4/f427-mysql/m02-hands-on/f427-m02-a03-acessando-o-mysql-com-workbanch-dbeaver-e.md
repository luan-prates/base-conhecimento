---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "MySQL"
modulo: "Hands On"
aula: 3
titulo: "Acessando o Mysql com Workbanch Dbeaver e Phpmyadmin"
duracao: "04:56"
status: transcrita
conteudo_id: 19050
video_id: "fe6c7401-284f-4c91-8b11-3cdefaf911a8"
temas: []
---

# Acessando o Mysql com Workbanch Dbeaver e Phpmyadmin

[Full Cycle 4.0](../../00-full-cycle-4.md) › [MySQL](../f427-mysql.md) › [Hands On](f427-m02-hands-on.md)

← [Subindo Containers do Mysql](../m02-hands-on/f427-m02-a02-subindo-containers-do-mysql.md) · [DDL vs DML](../m03-ddl/f427-m03-a01-ddl-vs-dml.md) →

## Transcrição

**[00:00]** Beleza, agora como que a gente faz então para efetivamente acessar o banco e começar as brincadeiras aqui? Uma das formas de utilizar uma ferramenta como, por exemplo, o MySQL Workbench, eu vou pegar aqui o meu, que é o que eu utilizo no meu dia a dia, vou abrir aqui do lado só para não expor uma informação sensível de outros projetos que eu tenho, vou só clicar em adicionar conexão, então tem um íconezinho lá de adicionar conexão, que eu vou chamar de MySQL, o Cycle, meu hostname, é o IP da minha máquina mesmo. A porta que a gente expôs ali é a 3368. Então, 3368. Aqui eu posso logar com o usuário root ou eu posso utilizar aquele usuário de mim e a senha de mim. Com root eu vou deixar a senha root também, que é a senha que a gente definiu ali. Vamos acessar a conexão.

**[00:46]** Pergunta aqui. A gente veio. Beleza. Continuou. Foi com sucesso. Posto OK. E agora eu posso abri-la aqui. Vou abrir aqui e arrasta aqui o meu... Aqui vem pra cá, só pra vocês verem. Beleza. Tá aqui meu Workbench bonitinho. Tá aqui, ó, o meu FooCycle, que é o banco que a gente criou. E a partir daqui agora, eu já posso ir aqui, ó, em New e fazer o que for preciso. Então, Use. Eu vou explicar sobre isso depois. FooCycle. DB. Então, já dou um Use nele pra seleção desse banco de dados. E depois a gente pode ir rodando os nossos comandos. E aqui eu faço o que for necessário. Outro interessante também é esse aqui, o DBeaver. Obviamente existem várias ferramentas, aí você utiliza aquilo que você quiser.

**[01:34]** Conceito de conexão mesmo, usuário, porta e etc. Beleza? Deixa eu baixar aqui. Então você pode vir aqui, nova conexão, escolhe aqui MySQL, Next. É tudo padrãozinho, os dados de acesso são os mesmos. Beleza? Localhost, o IP ali. 3368, o nosso banco de dados ali é o SQL Full Cycle, deixa eu ver aqui, Full Cycle DB, beleza? Usuário root, senha root, salvo password e Finish. Já criou? Tá aqui? Tá aqui e a gente já pode, Tá aqui o nosso ponto de dados aí que eu posso trabalhar e fazer o que for preciso, beleza?

**[02:22]** Eu já rodo minhas queries, dou os meus bancos, já estou selecionado aquele aqui, faço o que for preciso e ele é excelente também. Embora eu prefira mais que ele aqui bem. Outra alternativa que você tem também, é vir aqui, eu vou até trazer já pronto para a gente não ter erros, é subir um outro container do PHPMyAdmin. Ele é mais simples, obviamente, para coisas mais do dia a dia, corriqueiro, tudo ok. Vou pegar o PHPMyAdmin Latest. Aqui eu coloco o host, que é o nome do nosso banco aqui. O mesmo nome está ali. A porta, 3306, que é a porta que eu realmente vou utilizar. E é isso. Vamos testar esse cara aqui. O volume, o flanco depende. Ou seja, ele vai subir esse container e subir o do lado de cima. Vou dar um docker compose up -d para subir aquele container também.

**[03:10]** Espera ele baixar aqui o meu PHPMyAdmin. Lembrando que aqui, os dois, embora eu não defina a network, ele pega a network default. Então, por isso, ele consegue escutar aqui esse container pela porta 3306. Então, ele escuta ele internamente. Então, sem problema que seja 127.0.0.1. Não precisa ser 127.0.0.8. Porque os dois estão na mesma rede. Então, ele consegue conectar aqui internamente. Vamos ver que subiu. Deu um erro aqui para eu já utilizar a porta 8080 em outro projeto. Tem vários projetos usando aqui. Deixa eu colocar a porta 9090. Subo aqui de novo. Deu certo. Se eu acessar, vem aqui.

**[03:58]** Colocar o host. A porta 9090. Beleza, já entrou de cara, acho que talvez já tinha uma sessão aberta aqui. Deixa eu ver se eu saio aqui. Enfim, ele vai me pedir aqui o usuário e senha, mas já acessou de primeira, acessou de primeira também, porque eu já coloquei, coloquei já as informações, beleza? Mas você pediu as informações, usuário root, senha root, e tudo certo. Tá aqui meu banco de dados, Pi-hole SQL, e aqui eu faço o que for preciso, eu tabelo, verifico as coisas. Ele é muito bom para você rodar scripts leves, uma consulta. É excelente. Exportar uma tabela. Eu acho até mais fácil exportar uma tabela por aqui do que lá pelo Workbench ou pelo DBeaver. Acho aqui mais prático. Especialmente tabelas pequenas. Tabela com muitos dados aí você tem que procurar outras alternativas.

**[04:46]** Mas de forma geral, esse cara vai te atender muito bem. E muitos dos projetos comuns a gente rodar vai ser por aqui também. Só para ser mais simples. Beleza? É isso aí e bora continuar.

---

← [Subindo Containers do Mysql](../m02-hands-on/f427-m02-a02-subindo-containers-do-mysql.md) · [DDL vs DML](../m03-ddl/f427-m03-a01-ddl-vs-dml.md) →
