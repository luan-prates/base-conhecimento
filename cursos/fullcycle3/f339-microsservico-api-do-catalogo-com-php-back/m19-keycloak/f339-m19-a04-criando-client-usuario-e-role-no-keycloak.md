---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Keycloak"
aula: 4
titulo: "Criando client usuário e role no keycloak"
duracao: "04:49"
status: transcrita
conteudo_id: 11983
video_id: "75708ba6-a400-44ae-9b39-20b9d572371b"
temas: []
---

# Criando client usuário e role no keycloak

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Keycloak](f339-m19-keycloak.md)

← [Navegando no painel do keycloak](../m19-keycloak/f339-m19-a03-navegando-no-painel-do-keycloak.md) · [Configurar guard do keycloak no laravel](../m19-keycloak/f339-m19-a05-configurar-guard-do-keycloak-no-laravel.md) →

## Transcrição

**[00:00]** então agora nós vamos criar o nosso cliente, o usuário, definir o papel dele atribuir um ao outro, então vamos lá, então a gente vai em clientes, e no caso aqui eu posso ter vários clientes, seria pra gente todos os projetos desse tênis que eu quero dar acesso, então esse projeto aqui a gente já tem o admin do catálogo de vídeo então eu poderia ter um cliente pra ele, e eu posso ter outro cliente, que é o que a gente vai fazer agora para o API de catálogo de vídeo, vou colocar aqui o protocolo, vou usar esse companhia de connect, bem importante, vou chamar esse cara aqui de full cycle f3 API catálogo vídeo, poderia dar um nome ou descrição, colocar apenas a informação obrigatória aqui o restante eu vou deixar tudo ok, só confere se as suas informações estão coerentes com a minha, como eu disse eventualmente o painel pode mudar, mas a ideia é a mesma, beleza, aqui ele não me obriga a colocar nenhum url, se eu for obrigar a colocar um url pega qualquer um aqui e coloca, seria por exemplo quando você utiliza a interface gráfica ele faz o redirect pra algum lugar, normalmente você pode colocar o redirect, não pra onde você coloca o redirect, para o teu painel, para o teu dashboard, depois você já fez a autenticação beleza, eu confiro novamente as informações um check pra ver se tá tudo ok, tá tudo ok, tudo coerente com o jeito que eu preciso, poderia describir um url aqui pra ele beleza, nosso cliente foi criado com sucesso, dele aqui bonitinho beleza, é isso que eu preciso, só isso e nada mais, próxima coisa, vamos criar aqui uma das formas de definir acesso através de urls, obviamente tem outras formas

**[01:40]** também, outras dinâmicas também que você pode trabalhar vamos definir aqui um novo url, uma lg, por exemplo, de API, o grande ponto aqui é que o usuário que vai acessar, ele precisa ter esse url aqui, ou seja, ele precisa ter esse papel, se ele não tiver ele não vai conseguir ter acesso ao nosso microserviço, a gente não pode dar o acesso se ele não tiver essa permissão, beleza, aí eu já posso aqui, por essa própria aba, atribuir esse url a um usuário, não tem nenhum usuário, ou eu também posso ir lá no usuário e atribuir o url tanto faz, eu vou vir aqui no meu usuário, vamos criar um novo usuário adnewuser, uma lg de Carlos Ferreira, vou salvar esse cara com o nome de user arroba o cycle, beleza, eu vou colocar que esse e-mail está verificado, se não depois vai ficar reclamando que eu tenho que verificar o e-mail, eu já poderia atribuir alguma ação aqui por exemplo, eu quero falar que ele precisa verificar o e-mail quando criar ele, alternativa enfim, tem várias configurações aqui bem legais, eu não vou atribuir nenhuma ação obrigatória simplesmente assim, eu poderia juntar um grupo aqui, por enquanto eu vou simplesmente criar um usuário coloquei o nome e o e-mail, só isso e nada mais, pronto, já criei meu usuário vou voltar aqui para o listado de usuários, está aqui meu usuário tudo certinho e agora o que eu vou fazer, eu vou vir aqui em groups e vou adicionar ele a um grupo aqui no grupo, eu vou adicionar aquele grupo que a gente criou, api, não listou nenhum aqui

**[03:24]** aqui é em roles na verdade, aqui em roles, ele mostra aqui os roles que eu tenho vou pegar aqui e vou colocar o nosso api catálogo de vídeo, beleza agora ele tem dois roles, que é o default que ele tem, me e esse api catálogo de vídeo só isso e nada mais, beleza, pronto está feito, então a gente já criou o client criou também o nosso role, o usuário e atribuiu um ao outro mesma coisa, eu podia vir aqui no próprio role, aqui o nosso api catálogo de vídeo podia vir aqui e atribuir ao usuário, mas já está atribuído, beleza obviamente eu posso lá no meu usuário também, remover esse role dele caso eventualmente estiver colocado errado por exemplo, eu quero tirar alguma permissão desse usuário, eu não quero permitir mais que ele acesse esse microserviço apenas um outro microserviço, aí fica até o critério de como que você vai gerenciar isso beleza, então tudo isso aí é gerenciável, ok, eu poderia remover um do outro desrelacionar um com o outro, pronto, pronto é feito, e por hora que a gente precisar disso não se esqueça essa informação aqui, ela vai ser extremamente importante, que é o nosso posso vir aqui, o nosso public key, ou posso vir também aqui nas keys vou utilizar essa criptografia rs256, obviamente podia utilizar qualquer outra aqui e tem aqui o nosso public key, que vai ser bem importante pra gente especialmente o nosso backend pra ele fazer a sua autenticação, então é isso aí e bora continuar

---

← [Navegando no painel do keycloak](../m19-keycloak/f339-m19-a03-navegando-no-painel-do-keycloak.md) · [Configurar guard do keycloak no laravel](../m19-keycloak/f339-m19-a05-configurar-guard-do-keycloak-no-laravel.md) →
