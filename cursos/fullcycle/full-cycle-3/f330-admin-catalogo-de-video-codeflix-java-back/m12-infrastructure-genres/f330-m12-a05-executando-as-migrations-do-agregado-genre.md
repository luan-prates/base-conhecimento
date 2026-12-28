---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure Genres"
aula: 5
titulo: "Executando as migrations do agregado genre"
duracao: "03:02"
status: transcrita
conteudo_id: 8792
video_id: "11ee05eb-1ec4-4f5f-b92b-43032da5a101"
temas: []
---

# Executando as migrations do agregado genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure Genres](f330-m12-infrastructure-genres.md)

← [Criando as migrations do agregado genre](../m12-infrastructure-genres/f330-m12-a04-criando-as-migrations-do-agregado-genre.md) · [Corrigindo alguns probleminhas e criando a implementação do gateway de genre](../m12-infrastructure-genres/f330-m12-a06-corrigindo-alguns-probleminhas-e-criando-a.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai aplicar os nossos scripts ao nosso banco de dados local. Então, primeiramente, a gente vai precisar corrigir aqui que na aula passada a gente criou esse script e ficou com uma vírgula a mais aqui ó. Vamos tirar essa vírgula, beleza, então tinha uma vírgula a mais aqui na linha 16 depois do cascade, do último cascade. A última instrução nunca vai ter a vírgula. Beleza, então agora sim estamos prontos para começar a executar o nosso script. Primeiro de tudo, vamos executar aqui na raiz do projeto, vamos executar, opa, vamos executar, cadê meu terminal, docker compose up-d para garantir que ele já está executando o nosso container, senão ele vai começar a executar agora. Depois disso é bom verificar se o container está rodando de fato, então o meu já está há 5 horas, e agora sim a gente consegue começar a trabalhar com o Flyway. Então, só pra gente relembrar, na primeira aula que eu introduzi o Flyway em vocês, a gente criou junto aqui essa documentaçãozinha, então como trabalhar com os migrations do Flyway. O comando base é o Flyway Migrate, para ele ler todos os scripts da nossa pasta e verificar quais foram aplicados, quais não foram, e já migrar os scripts que não foram. Caso a gente queira limpar toda a informação do banco, a gente pode utilizar o Flyway Clean, para apagar tudo. Se alguma migração der problema, a gente consegue corrigir a migração, executar

**[01:44]** o Flyway Repair, para ele apagar essa execução com falha, e depois a gente executar o Flyway Validate de novo. E tem outros comandos interessantes aqui, que são o Flyway Info e o Flyway Validate, para verificar a execução. Então, beleza, a gente já relembrou os comandinhos, então eu sei que a gente pode executar aqui, por exemplo, o Flyway Info, para verificar o que está pendente, e como o meu banco estava limpo, eu tenho duas migrations pendentes aqui, a Initial e a do Create January. Então, vamos lá, Gradle, Flyway, Migrate, e vamos executar essas duas migrações aqui então. Beleza, deu sucesso, vamos executar o Flyway Info de novo, e ele já fala para mim que está tudo sucesso, tudo foi aplicado corretamente, se a gente também executar o Validate, ele também vai dar um resultado que está tudo com sucesso. E se a gente for dar uma olhada no nosso banco, então eu estou usando aqui o WorkBank da própria IntelliJ, eu vou dar um refresh e a gente já consegue ver que todas as minhas tabelas já estão aplicadas aqui, estão aplicadas corretamente. Espero que é isso, é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Criando as migrations do agregado genre](../m12-infrastructure-genres/f330-m12-a04-criando-as-migrations-do-agregado-genre.md) · [Corrigindo alguns probleminhas e criando a implementação do gateway de genre](../m12-infrastructure-genres/f330-m12-a06-corrigindo-alguns-probleminhas-e-criando-a.md) →
