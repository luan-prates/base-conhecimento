---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Multitenant"
modulo: "Modelos de arquitetura multitenant"
aula: 3
titulo: "Single-Tenant - Prático"
duracao: "07:09"
status: transcrita
conteudo_id: 16310
video_id: "6ccd816b-cede-4781-8995-b299f8916698"
temas: []
---

# Single-Tenant - Prático

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Multitenant](../f416-arquitetura-multitenant.md) › [Modelos de arquitetura multitenant](f416-m03-modelos-de-arquitetura-multitenant.md)

← [Modelo Single-Tenant](../m03-modelos-de-arquitetura-multitenant/f416-m03-a02-modelo-single-tenant.md) · [Shared Database, Isolated Schema](../m03-modelos-de-arquitetura-multitenant/f416-m03-a04-shared-database-isolated-schema.md) →

## Transcrição

**[00:00]** Olá pessoal, seja bem-vindo à terceira aula do segundo módulo. Nesta aula vamos ver um exemplo prático de como funciona o Single Tenant. Vamos ver um exemplo real, ok? Qual o cenário de estudo que nós vamos ver neste momento? É um sistema de gestão hospitalar. O produto que você trabalha é um SAR de prontuários eletrônicos. O teu cliente são grandes redes hospitalares e os dados são informações de saúde sensíveis. Esse é o cenário e esses são os requisitos. Tá bom? Vamos avançando. Quais são os requisitos críticos para você ter um software desse tipo? Primeira coisa que você tem que pensar é a conformidade regulatória. Quais são as normas e as leis que regem esse tipo de software? No Brasil nós temos a LGPD, nos Estados Unidos nós temos a IPA e na Europa nós temos o GDPR.

**[00:51]** São normas regulamentadoras que garantem a lei de proteção daqueles dados ali, são dados sensíveis. A segurança desses dados tem que ser absoluta. Não pode acontecer a mistura de dados de saúde de um paciente com outro paciente. Assim como também um hospital não pode acessar os dados de outro hospital. A performance tem que ser crítica. Ela tem que ser clicou, está na tela. Então, a latência é baixíssima e alta disponibilidade. Não pode falhar. Ok? Tem que ocorrer também uma integração com o software legado. Então, a tua base de código vai para aquele cliente e aquela base vai ter que fazer a integração com o sistema legado ou adaptações para o cenário daquele hospital. Tá bom?

**[01:39]** Imagine aqui. Qual seria a arquitetura sem alternante na prática? Então, nós temos três hospitais. Cada um seria a arquitetura sem alternante na prática. Então, nós temos três hospitais, cada um fez a contratação no seu software. Então, cada um vai ter servidor de aplicação dedicado para cada um. Então, a tua aplicação vai estar no hospital A, o servidor com a tua aplicação, no B e no C. O banco de dados também. Então, cada um vai ter o banco de dados. Um vai ter um Postgres, outro vai ter um post que eles outra vai ter hora com outro vai ter mais ciclo tá isso é até legal porque vamos dizer o cliente do hospital a ele o banco dele ele não quer investir nesse banco então pode instalar um banco ou pessoa que eu já tenho um posto aqui dentro tá já hospital dele tem uma licença do álbum ele tem uma exigência que seja hora que já tem um dba ali e dá manutenção nesse órgão então ele vai vai pedir que você instale a sua aplicação naquele sistema, naquele sistema de banco de dados.

**[02:30]** E o ambiente dessas redes são isolados, VPC, VNET, tem todo um parque de firewall, equipe de segurança da informação, que garantem a segurança desses dados aí. E o código-fonte compartilhado, ou seja, tem a versão daquele código-fonte em cada cliente, de acordo com a linha do tempo que ele vai contratando o teu software, e também tem que ser instâncias distintas, é uma instância para cada cliente, não pode ter mistura desses dados. Certo? E, neste caso, neste cenário hipotético, com aqueles requisitos, quais os benefícios que vai trazer? Primeiro, conformidade é inquestionável. Facilita qualquer tipo de auditoria do governo ou de órgãos regulamentadores da área de saúde que vão lá ditar o hospital para ele conseguir avaliar que ele está todo conforme com as normas das leis dos países.

**[03:19]** A segurança é reforçada, ou seja, ela é máxima minimizada de riscos, ou seja, o hospital, com certeza, ele tem uma equipe ali que faz essa segurança desses dados, a segurança dos equipamentos fisicamente, logicamente, equipe de segurança de informação para evitar que sejam roubados esses dados de forma ilícita. A performance é consistente, não vai ter o vizinho barulhento. Um exemplo, tem um hospital A, vai ter um médico ali fazendo uma consulta E um hospital B, o outro médico fazendo uma consulta lá O de cá está demandando mais consultas E o de cá, isso não vai atrapalhar O outro médico, tá certo? A flexibilidade de customização Ou seja Você vendeu o software para aquele hospital Só que ainda o contrato diz que ele tem que integrar com o software tal.

**[04:06]** Então, se for um outro software comum de integração, um outro software comum para hospitais, é fácil, você já leva no teu pacote que vai atender os outros hospitais. Mas, se for um software muito personalizado, feito dentro de casa, pela equipe de Itaí do hospital, você vai ter que entender ali e fazer essa customização essa integração de sócios e o modelo de negócio o alto valor por cliente justifica o custo hospital a rede grande hospital ele tem dinheiro suficiente para bancar o curso de pessoas e bancar o custo de máquinas bancar o teu software instalado ali as visitas da tua equipe a hora de implementação extra de customização também ela tem esse dinheiro a investir e vale a pena para ele vale a pena também para software real tá certo e quais são os desafios operacionais para esse tipo de trabalhar com esse tipo de arquitetura com esse tipo de modelo de arquitetura tá ou seja para o provedor que trabalha alto custo operacional mas ele você dá uma manutenção em múltiplas filhas de tech e é servidor é banco de dados é aplicação e por aí vai tá equipe monitoramento ela mística então é um custo alto para você operacionalizar isso vou pensar depois atualização processam e visualizados né antigamente a gente ir lá com disquetezinho com o pen drivezinho cd alguma coisa e atualizados né antigamente tinha lá com tiquetezinho com o pen drivezinho cd alguma coisa e atualizava hoje você já faz a mais dinâmica faz uma sessão remoto mas mesmo assim você tem que ter autorização para fazer esse acesso e tem que fazer um roi e que fazer uma série de coisas ali para poder é de ploiar ou atualizar aplicação tá tem que ter uma janela de manutenção, tem que ter o horário certo, tem vários fatores envolvidos ali.

**[05:46]** Gerenciamento de recursos, a subutilização e a dificuldade de otimizar. Imagina, o cara foi lá e comprou um servidor das galáxias, o melhor do que existe no mundo, e ele tem ali uma quantidade de memória gigantesca, mas você só usa 20% daquilo. Então você está com 80% subutilizado. É a mesma coisa de comprar uma Ferrari e andar 20km. Você nunca vai usar o poder que aquela máquina lhe dá. E otimizar também acontece o caso. Às vezes as máquinas são subotimizadas, são subdimensionadas, e para depois você ir avançando no parque é bem complicado. Também ocorre esses cenários. Single-tenant, tenant gente ele é ideal para cenários deste tipo onde o requisito extremo ele é muito é sensível então você tem que ter segurança conformidade customizar e o melhor de tudo o alto custo ele já paga porque tá emb embutido tudo isso, tá bom? É interessante para o cliente ter esse tipo de rebuscamento, de robustez, tá certo?

**[06:52]** Na próxima aula vamos falar sobre o primeiro modelo multi-tenancy de verdade, que se chama Share Database Isolated Schema, ok? Obrigado e até a próxima aula.

---

← [Modelo Single-Tenant](../m03-modelos-de-arquitetura-multitenant/f416-m03-a02-modelo-single-tenant.md) · [Shared Database, Isolated Schema](../m03-modelos-de-arquitetura-multitenant/f416-m03-a04-shared-database-isolated-schema.md) →
