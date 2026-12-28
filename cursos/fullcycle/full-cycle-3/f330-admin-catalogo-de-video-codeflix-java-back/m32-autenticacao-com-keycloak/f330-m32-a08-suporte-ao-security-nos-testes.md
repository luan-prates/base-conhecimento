---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Autenticação com KeyCloak"
aula: 8
titulo: "Suporte ao security nos testes"
duracao: "13:35"
status: transcrita
conteudo_id: 10411
video_id: "5dec6c7e-a882-47eb-a991-710e45ab43fa"
temas: []
---

# Suporte ao security nos testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Autenticação com KeyCloak](f330-m32-autenticacao-com-keycloak.md)

← [Configuração de properties e testes manuais](../m32-autenticacao-com-keycloak/f330-m32-a07-configuracao-de-properties-e-testes-manuais.md) · [Introdução ao módulo](../m33-ambiente-sandbox/f330-m33-a01-introducao-ao-modulo.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje, a gente vai fazer a adequação para que os nossos testes voltem a funcionar e suportar a parte de autenticação e autorização que a gente inseriu neste módulo. E antes de mais nada, antes de fazer de fato a correção deles, a gente tem uma correção da correção pra fazer. Porque tem caras aqui, como esses aqui, por exemplo, o Category MySQLGate, é que esses caras não deveriam nem quebrar, eles nem envolvem chamada API. E é aí que eu encontrei um pequeno bug aqui na minha lógica, que a gente vai arrumar aqui agora. Faltou usar aqui, o cara, o UseDefaultFiltersFalse. E aqui, a gente precisa tirar os colchetes e colocar esse asterisco, ou seja, qualquer coisa que tiver alguma coisa finalizando com MySQLGate, o suffix MySQLGate, ele vai encaixar aqui nesse nosso cara. Então, só de fazer essa pequena alteraçãozinha, só de fazer isso aqui, a gente já passou a ter, a corrigir aqueles testes. E se eu não me engano, deixa eu ver se tem algum aqui, componente, ah tá, não, é só aquele cara ali mesmo. Então, ou seja, faltou desabilitar o DefaultFilters e aí sim, e mudar isso aqui pra que ele só procure os bins MySQLGate. Se a gente vier aqui, por exemplo, agora, tentando rodar essa classe do MySQLGate, ele deve rodar com sucesso

**[01:44]** porque ele não vai escanear nenhuma classe de configuração de SecurityConfig, que era o que estava acontecendo, como não estava com os UseDefaultFilters falsos, ele estava ignorando isso aqui e estava rodando um full component scan nesse cara. E aí ele estava escaneando um monte de outras coisas e estava deixando de ser performático o teste, que era uma coisa que era pra ser performático. Então, beleza, fizemos essa primeira correçãozinha. Agora, a gente precisa corrigir a parte dos testes end-to-end, aqui, e as partes do Infrastructure API, que são os testes de API e é só nas beiradas, na API, que a gente está com essa parte de mocar as informações de JWT. Então, o que a gente vai fazer aqui? Eu vou criar aqui, na raiz mesmo, um Java Class, que vai ser uma interface chamada api-tests. E essa interface, na verdade, ela só vai ter umas propriedades úteis, que a gente vai utilizar pra setar em alguns lugares que usa MockMVC. Então, essa interface vai ter os métodos úteis pra gente configurar o MockMVC com certos JWTs. Então, o que a gente vai colocar aqui? A gente vai colocar, basicamente, jwtrequestpostprocessor, e aí pode fazer o import dele direto, adminjota, que é igual a JWT, que a gente vai importar, deixa eu colapsar pra gente ver melhor, importamos

**[03:29]** esse security, MockMVC, requestpostprocessor, ó, tá tudo aqui, tá vendo? Ponto. Authority, new SimpleGrantedAuthority, que é role, catálogo, admin. Beleza? Então, eu vou copiar esse cara aqui, vou colar aqui várias vezes, porque vai ter um pra cada. Então, admin, a gente vai ter o categories, a gente vai ter o castmembers, a gente vai ter o genres, e a gente vai ter o vídeo. Categories, Castmembers, Genres, e Vídeo. Legal. Então, isso aqui é um requestpostprocessor, que ele insere um JWT com um authority específico no MockMVC.

**[04:37]** Ok? Se você quiser entender mais, você consegue acessar ele e ver, basicamente, o que ele faz aqui. Como que a gente vai usar? Vamos lá. CastmemberAPITest. Aqui embaixo, a gente vai selecionar, basicamente, isso aqui. Primeiro eu vou mostrar pra vocês, depois eu mostro como fazer de maneira massiva. Na primeira linha aqui, a gente vai quebrar um cara, e a gente vai colocar o if, e aí esse if tem um requestpostprocessor, tá vendo? E a gente vai colocar aqui, por exemplo, a gente tá falando de castmember, apitest.castmemberjota. Vou copiar esse cara, e aí vamos fazer para os outros. Pra facilitar, eu vou selecionar isso aqui, a requestigual, e apertar o alt-i, alt-j, alt-j, alt-j, vai selecionando todos até lá embaixo. Aí eu vou apertar aqui o end, pra ir até o final, vou quebrar uma linha e vou colar. Então, a ideia é mexer em todos, e talvez você possa ter quebrado algum aqui, vamos dar uma olhada, ó, esse aqui tá quebrado, corrigir, ver se tem algum outro quebrado aqui, mas eu acho que não, vou tentar rodar essa classe aqui com o teste perversivo, se ela vai passar ou se ela vai quebrar no build, né, mas eu acho que vai passar se não quebrar em build. E aí com isso, simples assim, a gente já passou a ter, perfeito, ó, passou, a gente já passou a ter suporte a JWT neste castmember, vamos

**[06:18]** fazer a mesma coisa pro category, vamos pegar isso aqui, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, alt-j, Esse cara tem um pequeno detalhe né, o if tem que vir depois do file, tá vendo?

**[07:36]** Então, vamos fazer aqui na mão, esse aqui dá pra ir, esse aqui, esse aqui eu acho que na maioria dá pra ir. Então vamos indo massivamente aqui ó, e a gente arruma os caras a parte. Vou tentar executar pra ver se vai quebrar pro build ou se vai passar. Tá, esse aqui quebrou aqui ó. Beleza, tentar de novo. Não sei se vai. Aqui também.

**[08:26]** Vamos de novo. Não sei se tem algum outro caminho. Vou entrar nesse aqui, vai pra cima. Aí, agora acho que vai. Vai fechar, vai fechar, vai fechar. Enquanto roda o teste, a gente vai no end-to-end, mockDSL, a gente precisa organizar agora esse mockDSL lá embaixo. Nesse aqui, ó passou, beleza. Nesse aqui é a mesma coisa, tá vendo? Aqui monta a request, a gente consegue colocar aqui. E aí nesse end-to-end a gente pode colocar por padrão, sendo admin.

**[09:13]** Mas a gente, na próxima aula, quando for fazer testes mais específicos né, por hora a gente só tá corrigindo o cenário que tá quebrando, na próxima aula que a gente vai fazer alguns testes mais específicos que é necessário, a gente vem e adequa ele. Só pra ver que tá tudo passando corretamente. Get, post, given, também. Legal, então. Vamos agora executar. Vamos por executar todos os testes aqui de novo. Pra ver se tudo vai passar agora. E aí como eu falei pra vocês, com todos os testes passando, na próxima aula a gente vem e cria uns testes específicos.

**[10:00]** Lá dentro de categoria, a gente tá testando com o JWT, mas seria interessante a gente testar com o JWT admin, a gente tá testando com o JWT categories, lá a gente tem que fazer um JWT admin, e um sem nada, pra garantir que volta 401, e se passar um JWT com um cara inválido que volte 403. Então a gente tem que adicionar esse tipo de teste pra todos os caras lá, pra cada um das APIs. Olha lá, os end-to-end já tão passando também, o cast-members já foi. Todos os testes corrigidos bonitinho.

**[10:48]** Opa, teve um de categoria aqui que quebrou, hein? Ah, ele faltou aqui, ó. .if apicast.app apicast.admin Também, ó. Tem mais um aqui, .if apicast.admin O resto já tá passando tudo.

**[11:41]** Beleza. Basicamente só esses dois, agora vamos fazer o seguinte, ó, vamos rodar todos os testes da aplicação. Inclusive os de domain e application também, a gente já rodou tudo. Foi de bola, já foram 170, absurdamente rápido, né? Agora vem os testes devagares. Já deve estar indo pro end-to-end, pela demora.

**[12:37]** Category-end-to-end-test Aí, agora destravou, hein? Já foram 253, já foram todos os end-to-end. Vamos ver aqui, ó, end-to-end, category-genre, ainda falta o end-to-end do castmember, né? O de vídeo não tem. Castmember acabou de passar também, castmember-api-test. Ó, 431 testes, hein?

**[13:25]** Agora foram todos, 431 testes passaram com sucesso. É isso aí, espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Configuração de properties e testes manuais](../m32-autenticacao-com-keycloak/f330-m32-a07-configuracao-de-properties-e-testes-manuais.md) · [Introdução ao módulo](../m33-ambiente-sandbox/f330-m33-a01-introducao-ao-modulo.md) →
