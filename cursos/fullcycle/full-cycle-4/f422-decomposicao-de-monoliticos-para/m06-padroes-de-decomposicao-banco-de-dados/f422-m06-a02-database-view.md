---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Decomposição de monolíticos para microsserviços"
modulo: "Padrões de Decomposição - Banco de dados"
aula: 2
titulo: "Database View"
duracao: "05:15"
status: transcrita
conteudo_id: 17043
video_id: "8c755fc6-c035-42b2-9a59-b56420159b6c"
temas: []
---

# Database View

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Decomposição de monolíticos para microsserviços](../f422-decomposicao-de-monoliticos-para.md) › [Padrões de Decomposição - Banco de dados](f422-m06-padroes-de-decomposicao-banco-de-dados.md)

← [Introdução](../m06-padroes-de-decomposicao-banco-de-dados/f422-m06-a01-introducao.md) · [Database Wrapping Service](../m06-padroes-de-decomposicao-banco-de-dados/f422-m06-a03-database-wrapping-service.md) →

## Transcrição

**[00:00]** Pessoal, os dois primeiros padrões que nós veremos, eles são padrões paliativos, tá? Eles são padrões que nós podemos adotar quando nós percebemos que é inviável naquele momento decompor o banco de dados. Por exemplo, quando nós temos várias aplicações, vários serviços que acessam aquele banco de dados, que é acessado também pelo nosso monolito, não tem como nós falarmos em decomposição. porque eu tenho outras dependências às quais eu não controlo e que precisam daquelas informações naquele formato, naquele esquema. Então, o que nós conseguimos fazer no primeiro momento é impedir que o problema aumente. É impedir que todo mundo continue acessando indiscriminadamente as informações do nosso banco de dados e alterando esse banco de dados. E o primeiro padrão que vai nos auxiliar com isso é o padrão Data Base View.

**[00:50]** Bom, o próprio nome já sugere, tá? Consiste em expor os dados através de views. Então agora, essas outras aplicações, elas não vão acessar diretamente os nossos dados. Elas vão acessar somente as views. Bom, como eu já disse, essa é uma solução paliativa ou temporária, porque, às vezes, no primeiro momento, a gente adote esse padrão, mas, através do tempo, a gente vai trabalhando junto com as outras equipes, com os outros times, para não precisar mais acessar diretamente aquele banco de dados, nem mesmo através da ASILS. Então, é uma solução temporária para os bancos de dados acessados por múltiplos serviços ou bancos de dados que, no primeiro momento, você julga inviáveis de serem decompostos. Às vezes, você imagina que aquele banco de dados é impossível de ser decomposto, porém, através da experiência, com o tempo, você percebe que não. Talvez tenha alguma solução, tá? Então, o primeiro ponto é impedir que o problema piore. E esse padrão vai nos auxiliar com isso. Ele permite também ocultar informações quando necessário. Através das vias, você pode...

**[01:54]** projetar somente algumas colunas de uma determinada forma, você pode mascarar as informações, você pode também alterar o esquema dos dados. Então, às vezes vocês decidem somente trabalhar na decomposição da aplicação, manter ali aquele banco de dados compartilhado, e às vezes você precisa alterar o esquema. Porém, se você tiver as views expostas para os outros serviços, para as outras aplicações, você não tem nenhum problema com isso. Mas, para que isso funcione, é claro que você precisa dar manutenção nas views. Então, você pode às vezes deixar essas views na responsabilidade daqueles que consomem as views, porém geralmente isso não funciona, tá? O ideal é que você, que controla aquelas informações, que é o responsável pelas informações por aquele banco de dados, também dê manutenção nessas views. Agora, as views, elas se tornaram um contrato público.

**[02:46]** E um contrato público não pode ser alterado. Ele tem que manter ali a compatibilidade e é por isso que essas views têm que manter sempre a mesma estrutura. Bom, é claro que existem limitações. Nós estamos falando aqui de um esquema de acesso que é read-only. Nós não podemos alterar as informações do banco de dados através dessas views. E se é o caso, se você tem serviços que acessam banco de dados e acessam para escrita, o ideal seria, então, antes mesmo de pensar nesse padrão, já pensar numa forma de trazer todas essas funcionalidades, esses processos que fazem alterações no banco de dados para dentro do seu monolito. Então, todo controle de escrita, todas as operações de escrita no seu banco de dados devem ser feitos unicamente pelo seu microserviço, ou pelo seu monolítono, melhor dizendo, já que nós estamos falando antes mesmo da decomposição. Então, o ideal é esse. O ideal é que não haja escrita no banco de dados por outros serviços. Se houver, você precisa tratar disso primeiro. Então, nós temos aqui read-only, E também nem todos os bancos de dados oferecem suporte a views. Quando nós falamos em banco de dados SQL, é claro, a maioria, se não todos, oferecem suporte à criação de views. Alguns bancos de dados NoSQL também oferecem suporte, como é o caso do MongoDB, porém não vai ser o caso de todos os bancos de dados.

**[04:15]** A implementação é relativamente simples. Nós vamos precisar criar um novo esquema para as views. É mais fácil você criar essas views num outro esquema, até para facilitar o controle, a administração, permissões e assim por diante. E depois que você já tem esse esquema com essas views criadas, Os serviços que acessam o banco de dados precisam apontar para esse novo esquema, então eles não vão precisar alterar as queries, não vão precisar alterar a forma como eles acessam o banco de dados. Provavelmente é simplesmente uma alteração na connection string ou então em uma parte bem específica do código que eles precisam alterar para apontar para esse novo esquema. Bom, nós não veremos aqui muita coisa na prática, até porque é algo bem simples e está mais relacionado a implementações de banco de dados, mas eu acho que já deu para entender a ideia, tá? É simplesmente uma solução paliativa quando a situação do seu banco de dados e dos serviços que acessam o seu banco de dados está um pouco complicada.

---

← [Introdução](../m06-padroes-de-decomposicao-banco-de-dados/f422-m06-a01-introducao.md) · [Database Wrapping Service](../m06-padroes-de-decomposicao-banco-de-dados/f422-m06-a03-database-wrapping-service.md) →
