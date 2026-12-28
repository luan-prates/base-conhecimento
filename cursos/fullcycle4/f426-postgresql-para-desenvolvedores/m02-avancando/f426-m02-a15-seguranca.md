---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Avançando"
aula: 15
titulo: "Segurança"
duracao: "07:15"
status: transcrita
conteudo_id: 18701
video_id: "0187834b-2038-46d1-818f-08d531ffdb21"
temas: []
---

# Segurança

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Avançando](f426-m02-avancando.md)

← [Hands on 5](../m02-avancando/f426-m02-a14-hands-on-5.md) · [Criptografia](../m02-avancando/f426-m02-a16-criptografia.md) →

## Transcrição

**[00:00]** Vamos começar então o nosso sétimo módulo e último aqui desse curso inicial de Postgres. Vamos falar um pouquinho de segurança aqui, pessoal. A segurança ela não é um nice to have em um sistema. Ela é um dos passos mais importantes e ela é responsabilidade sim do desenvolvedor. Uma falha de segurança... no banco de dados, eu acho que talvez seja uma das falhas que pode causar o maior estrago em um sistema, em algum negócio, certo? A gente vai falar um pouco aqui, então, sobre controle de acesso e criptografia para tentar mitigar e falar um pouco de melhores práticas aqui de segurança no desenvolvimento de uma aplicação.

**[00:58]** A regra de ouro de uma... de segurança é o princípio do menor privilégio. A role que a sua aplicação usa para conectar no banco de dados e fazer operações, ela deve ter apenas as permissões estritamente necessárias. Se a aplicação só precisa ler e inserir dados, não tem por que ela ter acesso para deletar uma tabela, certo? Então, a gente tem que sempre estar muito atento a isso. E aí, vocês podem pensar assim, pô, mas conceder permissão em cada tabela nova, nossa, é muito tedioso, é propenso a erros.

**[01:53]** Imagina, toda vez que você cria uma tabela, você tem que dar os comandos de REVOKE, de GRANT. Isso dá muito trabalho e você pode acabar esquecendo. Uma prática muito mais interessante de ser feita e que elimina alguns desses problemas é usar uma das características do Postgres que é alterar todos os privilégios padrão, então existe um comando que é o ALTER DEFAULT PRIVILEGES e ele define os padrões de privilégios. E aí qualquer tabela futura que for criada no schema já vai ter as permissões necessárias para a role da sua aplicação.

**[02:43]** Então isso automatiza parte da segurança. Vamos falar aqui de alguns dos comandos que a gente tem então para controle de acesso. Primeiro, para criar usuário, o CREATE USER no... O Postgres, ele é um atalho para o comando de CREATE ROLE, né? Então, a role, ela é um conceito unificado, né? Então, não tem usuário e role, é uma coisa só. Então, isso é importante saber. O CREATE USER é a mesma coisa que o CREATE ROLE, só que tem a opção LOGIN. E o mais importante de role, de vocês pensarem numa role, é que...

**[03:30]** a sua aplicação não seja um superusuário, porque aí você já está criando... Superusuários, eles podem criar esquemas, bancos de dados, alterar permissões criadas e tal. Então, se você dá esse tipo de acesso à sua aplicação, você está expondo o seu banco a um risco desnecessário. Certo? Então, vamos voltar aqui para os comandos do Grant Revoke. Os comandos principais, assim, de... De controle de acesso, né? Eles são as formas tanto de conceder, que é o grant, e de remover, que é o revoke, né? Então, por exemplo, pra dar permissão de leitura e escrita em uma tabela. Vamos lá, a gente tem uma tabela de pedidos. E aí tem a role usuário, por exemplo.

**[04:17]** Então você vai dar lá o grant, select, insert, update, on pedidos to usuário. E aí você vai dar permissões de leitura para esse usuário nessa tabela específica, certo? É importante lembrar também que você precisa dar grant, por exemplo, de usage no esquema, de conexão no banco de dados. Então, quando você cria um usuário que não é superuser e levando em consideração o princípio de menor privilégio, você tem que dar esses outros acessos de conexão, de uso do esquema, além de se você precisar de leitura e escrita nas tabelas, tá? Para um nível de segurança um pouco mais granular, se você precisar, o Postgres oferece um outro recurso que é o RLS.

**[05:10]** O que é o RLS? É o Row Level Security. Então assim, vamos pensar numa aplicação que é multi-tenant. Você tem lá uma tabela e você atende vários clientes nessa mesma tabela. Então você tem o risco, por exemplo, de vazar dados de um cliente para o outro. O que não é muito interessante, né? Com o RLS, você pode criar uma política que ela se traduz mais ou menos assim. O usuário que está fazendo aquela consulta, aquele insert, só pode ver as linhas que contêm o seu próprio tenant ID, por exemplo. Então, essa regra é aplicada no banco, né?

**[05:57]** E aí você faz um filtro por linha já de acesso. Então você elimina esse risco de vazar informações de um cliente para o outro. Esse é um recurso muito poderoso do Postgres para segurança e que é bem interessante de avaliar o uso dependendo da necessidade da sua aplicação ou das características do seu sistema. Então é legal de lembrar do RLS, que é mais um nível de segurança aqui, tá? Então... Resumindo aqui essa primeira parte, menor privilégio para a gente evitar falhas de segurança, remoção de dados sensíveis sem intenção, então sempre utilizem os comandos de grant e revoke, não utilizem usuários que são superuser nas aplicações e lembrem que existe o alter default privileges.

**[06:52]** Para mudar os privilégios padrão e todas as tabelas novas que foram criadas já terem o acesso configurado, vamos dizer assim, certo? Então, vamos falar um pouquinho no próximo vídeo aqui, de da parte de criptografia em trânsito e criptografia em repouso, certo? Até o próximo vídeo.

---

← [Hands on 5](../m02-avancando/f426-m02-a14-hands-on-5.md) · [Criptografia](../m02-avancando/f426-m02-a16-criptografia.md) →
