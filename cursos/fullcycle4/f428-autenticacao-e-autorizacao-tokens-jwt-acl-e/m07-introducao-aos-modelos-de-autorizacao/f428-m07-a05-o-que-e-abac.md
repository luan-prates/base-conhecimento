---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Introdução aos modelos de autorização"
aula: 5
titulo: "O que é ABAC"
duracao: "06:54"
status: transcrita
conteudo_id: 15785
video_id: "4a7a3782-cd48-40e3-a9b8-b17f51ff6920"
temas: []
---

# O que é ABAC

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Introdução aos modelos de autorização](f428-m07-introducao-aos-modelos-de-autorizacao.md)

← [O que é DAC e MAC](../m07-introducao-aos-modelos-de-autorizacao/f428-m07-a04-o-que-e-dac-e-mac.md) · [Contexto da mini aplicação de gestão de escolas](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a01-contexto-da-mini-aplicacao-de-gestao-de-escolas.md) →

## Transcrição

**[00:00]** Vamos falar agora do ABAC, que significa Attribute-Based Access Control, ou controle de acesso baseado em atributos. Esse modelo de autorização se baseia nesses quatro pilares. Então, tem o sujeito que representa o usuário, o recurso acessado, que pode ser um arquivo, pode ser um endpoint da API REST, pode ser qualquer funcionalidade do sistema. O que o sujeito quer fazer em cima desse recurso ou desse objeto? Ele quer aprovar um empréstimo, acessar alguma informação, cadastrar alguma coisa, enfim. E o contexto ou o ambiente. Para que a gente consolide, con, e o contexto ou o ambiente.

**[00:46]** Para que a gente consolide, conceda o acesso ou não, é considerado informações, atributos desses quatro pilares. Vamos ver um exemplo? Eu tenho uma regra que somente gerentes podem aprovar empréstimos com mais de 100 mil reais. Então, logo de cara, para que eu conceda essa informação, eu vou precisar extrair uma informação do sujeito, que eu vou ver se ele é um gerente. Ah, mas então, nesse caso, eu poderia estar combinando o wayback com o wordback? Sim, não tem problema nenhum. Eu posso ter uma role envolvida aqui com o sujeito, vou verificar se ele é um gerente e etc, que é a primeira etapa.

**[01:32]** Então, como eu tinha falado lá atrás, esses modelos não são exclusivos. Eles podem ser combinados para poder atender as necessidades. Mas, para que eu aprove, conceda essa permissão de aprovar o empréstimo, eu vou ter que acessar o valor do empréstimo. Então, pode estar envolvido ali com o recurso em si. Vamos ver com o ambiente. Imagina que eu tenha um sistema hospitalar que, por via de regra, somente médicos que estão no seu expediente podem acessar os prontuários ali. Se o médico está de folga, não está trabalhando, seria proibido isso. Então, eu vou ter que ver se ele é um médico, ver se o recurso é um prontuário, e no caso do ambiente, nós vamos ter que extrair alguma informação ali do RH se ele está em horário de trabalho.

**[02:41]** está em horário de trabalho. Eu posso ter também um ABEK aplicado em sistemas multi-tenants, que a gente tem ali, multi-inquilinos. Imagina que eu tenha um caso de que eu possa ser gerente e eu tenho filiais, mas eu só vou poder acessar determinados recursos das filiais ao qual eu sou gerente. Às vezes eu posso ter um supergerente ou algo assim, que esse poderia ter acesso a todas as filiais. Então, na hora de conceder o acesso, eu vou ter que ver qual é a role do sujeito, qual é o papel dele dentro do sistema, e verificar se o ID da filial ao qual estou querendo acessar na minha API REST é igual ao ID das filiais ao qual eu faço parte.

**[03:51]** Enfim. Aqui no contexto, eu posso analisar qualquer coisa. Pode ser, às vezes, até informações de localização, data e hora. Às vezes, eu posso ter um sistema que é multipaís, então nós temos que analisar se eu sou de determinado país para poder acessar um recurso. Então, é um modelo de autorização que é muito abrangente. Vou mostrar um outro lugar que talvez você já tenha acessado e não se tocado que se tem esse modelo de autorização, você vai pegar qualquer cloud da vida, eu estou aqui com o Google Cloud nós temos aqui os sistemas de IAM, que é o Identity Administration Manager, que é um sistema utilizado ali para poder gerenciar tanto a autenticação e autorização dos usuários dentro da minha conta da cloud.

**[04:51]** Eu posso conceder permissões para outros. A gente pode ver aqui que na hora que eu vou criar uma conta, eu tenho vários papéis relativos às funcionalidades da minha cloud, mas quando eu adiciono um papel, eu tenho condições que eu posso aplicar, acesso temporário, dia da semana, aí eu posso aplicar aqui questões específicas por serviço, eu tenho condições mais complexas aqui, a gente pode ter cenários muito complexos, imagina uma grande organização que pega uma cloud dessa, quantas regras nós podemos ter aqui então o Wayback está sendo implementado aqui juntamente com o Workback mas como nós vamos ter aqui também com o RBAC.

**[05:48]** Mas, como nós vamos ter aqui também uma lista de permissões em cima de recursos específicos, eu tenho ACL. Então, nós temos esses três aqui. RBAC, ACL e ABAC. Interessante, né? Nós temos a combinação desses três. Por isso que eu trouxe esses três que nós vamos fazer na implementação, porque eles são os mais conhecidos e implementados em sistemas. E é muito importante nós entendermos esses modelos para saber qual utilizar. Um modelo como esse, o ABEK, é utilizado em sistemas mais complexos. é utilizado em sistemas mais complexos. Implementar isso aqui de forma sustentável, que vá suportando as mudanças ao longo do tempo, não é tão linear assim.

**[06:38]** É um sistema complexo, é um modelo complexo de autorização. Então, esse entendimento muda totalmente as regras do jogo. A partir de agora, nós vamos começar a fazer a implementação desses modelos de autorização para que a gente possa consolidar toda essa teoria vista até agora.

---

← [O que é DAC e MAC](../m07-introducao-aos-modelos-de-autorizacao/f428-m07-a04-o-que-e-dac-e-mac.md) · [Contexto da mini aplicação de gestão de escolas](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a01-contexto-da-mini-aplicacao-de-gestao-de-escolas.md) →
