---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Keycloak"
aula: 6
titulo: "Middlewares do keycloak no laravel"
duracao: "03:41"
status: transcrita
conteudo_id: 11985
video_id: "764e7584-9b2b-4057-80c4-928761bbec17"
temas: []
---

# Middlewares do keycloak no laravel

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Keycloak](f339-m19-keycloak.md)

← [Configurar guard do keycloak no laravel](../m19-keycloak/f339-m19-a05-configurar-guard-do-keycloak-no-laravel.md) · [Realizando a auntenticação do usuário no keycloak](../m19-keycloak/f339-m19-a07-realizando-a-auntenticacao-do-usuario-no-keycloak.md) →

## Transcrição

**[00:00]** Então, agora aqui no Postman, o que a gente vai fazer? Vamos, primeiramente, tentar acessar nossos endpoints para verificar se realmente não tem retorno nos registros. Então, vamos acessar o nosso projeto, colocar o host, responder a porta 81, vamos pegar aqui, porta 81, vamos acessar nosso, por exemplo, genres, os headers aqui, vamos analisar eles, vamos colocar, Application.json, beleza, e colocar também o nosso content-type, Application.json.

**[00:51]** Olha lá, se eu tentar acessar aqui, já vai dar um 502 aqui, mas é porque eu precisei reiniciar meus containers, que já é um erro do NGX, enfim, quando trabalha com remote containers, às vezes ele deve ser bugado. Deixa eu reiniciá-los aqui, e isso vai dar certo. Agora já deu alguma coisa, já era um erro dos meus containers, enfim. Aqui ele está dando um erro, aí já é bom que eu vou mostrar um bugzinho no nosso projeto do Larvel.

**[01:40]** Vou abrir com o meu VSCode novamente, então Reload, ele vai reabrir aqui com o remote container, deixa eu ver se não derrubou aqui, aí está tudo ok, beleza. Aqui tem um erro, por que não mostrou nada? Porque ele gerou um exception, tem que gerar um exception mesmo, mas não reportou, aí é um bugzinho que ficou no projeto quando a gente interceptou os erros. Então você vai vir aqui em App, Exceptions, Handler, e aqui no Handler, faltou a gente ter reportado esse cara, faltou aqui um return. E agora sim, eu volto aqui, mando de novo, ele vai instalar um exception e mostrar aqui para mim. Aqui é o driver keycloak guard API not defined, beleza.

**[02:26]** Coloquei aqui o nome errado, vai acontecer isso, que aí a gente vai trabalhando juntos esses erros. Aqui na dúvida, você olha sempre a documentação, porque não mostra exatamente quais são os nomes, que as vezes a gente coloca o nome errado e tudo mais. Se tiver dúvida, vem aqui na documentação. Keycloak, coloquei um C a mais. C Keycloak, até aqui a minha branch foi errada. Enfim, estou de menos. Beleza. Então agora eu mando aqui de novo para verificar. Aí está falando que não está autenticado, perfeito, é isso que eu preciso, já não está autorizando mais o acesso. Para validar aqui, que realmente é isso, removo aqui esse middle, ele já vai permitir o acesso.

**[03:18]** Avilha. Então vamos voltar aqui. E já não está permitindo mais o acesso, porque agora o nosso driver já está funcionando. Então o que a gente precisa por hora é isso e na próxima aula a gente vai fazer a autenticação do usuário e mandar o token para cá para verificar se realmente vai permitir ou não o acesso. É isso aí e bora continuar.

---

← [Configurar guard do keycloak no laravel](../m19-keycloak/f339-m19-a05-configurar-guard-do-keycloak-no-laravel.md) · [Realizando a auntenticação do usuário no keycloak](../m19-keycloak/f339-m19-a07-realizando-a-auntenticacao-do-usuario-no-keycloak.md) →
