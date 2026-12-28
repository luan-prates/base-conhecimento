---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Introdução aos modelos de autorização"
aula: 3
titulo: "O que é ACL"
duracao: "05:56"
status: transcrita
conteudo_id: 15783
video_id: "7fbdd1a2-b41a-4ea1-b434-75ee86bfd10a"
temas: []
---

# O que é ACL

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Introdução aos modelos de autorização](f428-m07-introducao-aos-modelos-de-autorizacao.md)

← [O que é RBAC](../m07-introducao-aos-modelos-de-autorizacao/f428-m07-a02-o-que-e-rbac.md) · [O que é DAC e MAC](../m07-introducao-aos-modelos-de-autorizacao/f428-m07-a04-o-que-e-dac-e-mac.md) →

## Transcrição

**[00:00]** Vamos falar sobre o ACL, ou Actual Control List, ou ainda Lista de Controle de Acesso. Este modelo também é muito conhecido na área de tecnologia. A diferença em relação ao RBAC é que ao invés de papéis, nós nos baseamos em objetos ou recursos e as permissões em cima desses objetos ou recursos. Se tem o sujeito, que pode representar um usuário ou um grupo de usuários que tenta acessar esse objeto, então diretamente esse sujeito terá uma lista de permissões baseadas nesse objeto ou recurso.

**[00:51]** Então vamos supor que esse objeto seja um arquivo. Quais permissões que o usuário XPTO pode ter em cima desse arquivo? Ele pode ler, ele pode escrever, executar ou excluir. Essas seriam permissões. Então, aqui eu não tenho um papel, eu tenho uma lista de permissões com cada objeto. Nós podemos ver ACLs implementadas muito em sistemas de arquivos. ver ACLs implementadas muito em sistemas de arquivos. Você vai ter uma ACL, um tipo de ACL, depois a gente vai falar sobre isso, mas um tipo de ACL implementada no seu sistema operacional, lá no Google Drive, no S3. Aqui está um exemplo de como a gente implementaria uma ACL lá na S3 da Amazon.

**[01:44]** Então eu tenho um recurso que é um arquivo, é um relatório, relatório.pdf, esse JSON define as permissões em cima desse objeto. Tudo lá dentro da S3 é considerado um objeto, até mesmo as pastas. Então aqui eu delimito essas permissões. Eu tenho o proprietário ali do recurso, quem é o proprietário tem todas as permissões, mas eu estou fazendo um grand, estou atribuindo uma permissão ao usuário com ID 123, ele tem lá o nome de XPTO, ele pode fazer somente a leitura, então ele pode acessar aquele arquivo e fazer download. Mas aí eu poderia acrescentar outras permissões também.

**[02:31]** Pastas podem ser objetos, então eu posso ter essa ACL aplicada nas pastas, subpastas, e todos os documentos ou arquivos que são considerados objetos também. Tudo isso aqui são objetos. Então eu posso ter essas permissões e elas são sempre focadas nesses recursos. Eu considero o recurso também como algo que não é necessariamente um arquivo físico. não é necessariamente um arquivo físico. Dentro de APIs RESTs, eu posso ter um endpoint que é o de users.123. Isso aqui é um recurso que eu estou expondo na minha API. Então, eu posso, com a CL, liberar acesso à consulta desse recurso.

**[03:24]** Posso acessá-lo, consultar as informações daquele usuário, talvez eu possa excluir, talvez eu possa fazer update. Teria essas permissões aqui para poder aplicar também. Então eu posso fazer isso em coisas que não são necessariamente arquivos. Então, nós vamos ver muito a combinação de RBAC com ACL, justamente para que a gente tenha o melhor dos mundos. Porque aqui a gente vê um ganho muito grande de especificidade, mas não tanto de abstração, porque enquanto lá na RBAC eu tenho os papéis dos usuários, o que eles representam dentro do sistema, e uma lista de permissões, mas eu não tenho essa especificidade, e aqui eu tenho.

**[04:17]** Então, você vai encontrar muitos frameworks, bibliotecas, que fazem essas implementações. A gente vai acabar tendo papéis com os usuários, mas aí, dentro dessas permissões aqui, posso ter mais informações, como o próprio objeto em si e uma relação direta com o sujeito, com o usuário. O usuário tem relação com o papel, mas ele tem uma relação direta também com determinadas permissões para que eu não tenha que ficar criando mais papéis para cada recurso. Então na hora de montar todo o arco de permissões daquele usuário, eu não verifico somente através dos papéis.

**[05:13]** Ele vai ter uma relação direta com essas permissões. Então, isso aqui é muito bacana. A gente tem que, de fato, entender as vantagens e desvantagens. Não tem uma restrição. A gente pode ir combinando esses modelos de autorização da forma que for conveniente para que a gente consiga ter esse modelo sustentável. Quanto mais complexo for o nosso sistema, quanto mais usuários envolvidos com certeza mais abrangente e mais combinados nós vamos ter esses modelos de autorização

---

← [O que é RBAC](../m07-introducao-aos-modelos-de-autorizacao/f428-m07-a02-o-que-e-rbac.md) · [O que é DAC e MAC](../m07-introducao-aos-modelos-de-autorizacao/f428-m07-a04-o-que-e-dac-e-mac.md) →
