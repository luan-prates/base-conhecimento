---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Introdução"
aula: 6
titulo: "Principais caso de uso"
duracao: "05:43"
status: transcrita
conteudo_id: 10863
video_id: "12035270-224f-4b66-a248-482367fee293"
temas: []
---

# Principais caso de uso

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Introdução](f328-m01-introducao.md)

← [Principais características e funcionalidades](../m01-introducao/f328-m01-a05-principais-caracteristicas-e-funcionalidades.md) · [Rodando Keycloak com Docker Compose](../m01-introducao/f328-m01-a07-rodando-keycloak-com-docker-compose.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuamos essa saga aqui no Kiklowkin. Agora eu quero falar sobre os principais casos de uso do Kiklowkin. Então, provavelmente você vai se identificar ou já pensar assim, já poderia usar esse cara aqui para essa situação, ou aqui para poder resolver esse problema dentro da minha empresa. A gente falou já nas últimas aulas sobre o conceito de single sign-on. Então, o Kiklowkin permite essa situação. Então, imagina que você tenha 100 aplicações dentro da sua empresa, 100 aplicações diferentes, mas todos estão utilizando o Kiklowkin como servidor de identidade. Então, se o usuário se logou uma vez no Kiklowkin, quando ele acessar essas outras aplicações, não vai ter que digitar login e senha novamente, já vai usar a mesma autenticação que já foi feita.

**[00:49]** Então, esse é o single sign-on, você se autentica uma vez. Então, ele já provê isso. Ele protege as suas APIs, porque uma vez que a gente trabalha com o Auth Server, o conceito de Auth2, temos o token de acesso que é gerado nessa autenticação. Então, toda vez que a sua aplicação precisar verificar se o usuário está autenticado ou não, ela pode usar esse token de acesso. É muito fácil fazer a verificação. Eu posso me comunicar lá com o Kiklowkin, perguntando para ele, olha, se o token aqui está válido, está tudo ok, aí ele te retorna sim, mas isso não seria muito efetivo. Eu poderia pegar uma chave pública que é capaz da gente ver se o token foi emitido lá pelo Kiklowkin.

**[01:39]** Então, eu consigo, dentro de qualquer aplicação, fazer uma verificação offline para ver se está tudo ok. Não precisaria do próprio Kiklowkin, ou ainda poderia integrar o Kiklowkin com a API Gateway. Então, toda a requisição que vai bater ali na minha rede vai passar pela API Gateway, mas a API Gateway que comunica lá com o Kiklowkin e vê se está tudo ok ou não. Então, ele protege as APIs da sua aplicação. Tem o gerenciamento de usuários que a gente falou na aula passada. Então, nós vamos ter o cadastro de usuário com todos os dados pertinentes, tem muitos dados. Você pode criar campos personalizados. Então, sei lá, quero colocar data de nascimento, quero colocar endereço e outras coisas, ele vai permitir isso também. Então, não tem limites ali para você poder criar esses campos personalizados.

**[02:27]** Você pode criar, editar, excluir. Inclusive, é até possível criar um nível de permissão para somente esses usuários aqui, esses tipos de usuários, que vão conseguir chegar lá no painel administrativo dele e vai conseguir ver e administrar esses usuários ou vai poder só ver. Enfim, é possível fazer essa configuração também. É possível usar uma autenticação two-factor, por exemplo, para que a gente tenha mais segurança. Então, o Kiklowkin já tem isso totalmente pronto. Então, você quer ali que os usuários consigam cadastrar com o Google Authenticator. Tem um outro lá que normalmente o pessoal usa também, que é tudo centralizado nele, diferente do Google Authenticator também.

**[03:13]** Já tem todo esse suporte. Você consegue fazer autenticação por SMS, por e-mail, aplicativos móveis. Então, ele já traz isso pronto. Você não precisa configurar nada. Você vai tirar essa responsabilidade das suas aplicações e mover exatamente ali para o Kiklowkin. Ele também permite a integração com sistemas de modo geral, porque como ele tem uma API REST, então, qualquer tipo de aplicação que tenha a devida permissão, ela pode, via API REST, pegar a listinha de usuários, pegar a listinha de clients, pegar a listinha de permissões, criar um novo realm. Eu posso ter uma aplicação com ultra nível de acesso que ela gera um novo realm com um novo tenant ali na minha aplicação.

**[04:01]** Além disso, ele gerencia as seções dos usuários também. Então, eu consigo forçar com que o usuário seja desautenticado. Consigo também permitir que o usuário... Eu coloco ali uma política de senha. Agora, os usuários vão ter que renovar a senha de tempos em tempos, de quanto em quanto tempo que a seção vai expirar. Aí, vai forçar com que o usuário autentique-se novamente. Então, imagine só. Se você tem várias aplicações dentro da sua empresa, se você divide essa autenticação entre as aplicações, fica muito ruim. Configurar tudo isso aqui é muito complicado. Não é simples. Você já tem uma solução pronta aí que você não precisa nem pagar, porque ela é o pensou-se.

**[04:46]** Claro que se você for jogar no servidor, tem o custo ali devido, mas já está pronto. Além de também fazer o gerenciamento aqui dos papéis. Nós conseguimos, como eu já falei também nas últimas aulas, criar vários níveis de permissões. Eu consigo trabalhar com papéis e permissões, mas um nível mais sofisticado, mais robusto, em que eu consigo dividir resources, policies, ligar isso às minhas APIs e etc. Então, esses aqui são alguns dos casos de uso. A gente consegue fazer uma autenticação só, proteção da API, gerenciamento de usuários, 12-factor e outros meios também de autenticação, integração entre sistemas que tem API REST, gerenciamento de seção e outras coisas também.

**[05:31]** Então, você usa esse cara para poder resolver os seus problemas de autenticação e autorização dentro da sua empresa. Show de bola, pessoal. Então, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Principais características e funcionalidades](../m01-introducao/f328-m01-a05-principais-caracteristicas-e-funcionalidades.md) · [Rodando Keycloak com Docker Compose](../m01-introducao/f328-m01-a07-rodando-keycloak-com-docker-compose.md) →
