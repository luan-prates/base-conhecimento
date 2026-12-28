---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Conceitos fundamentais"
aula: 3
titulo: "Conceitos fundamentais"
duracao: "09:30"
status: transcrita
conteudo_id: 18683
video_id: "94ec44c1-1fe8-4fee-9e1e-9b7d61713271"
temas: []
---

# Conceitos fundamentais

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Conceitos fundamentais](f426-m01-conceitos-fundamentais.md)

← [Introducao](../m01-conceitos-fundamentais/f426-m01-a02-introducao.md) · [Conceitos fundamentais 2](../m01-conceitos-fundamentais/f426-m01-a04-conceitos-fundamentais-2.md) →

## Transcrição

**[00:00]** Bom pessoal, vamos lá. Antes da gente abrir o terminal, entender um pouco mais da arquitetura do Postgres, MVCC, como ele funciona, a gente precisa fazer uma aula, uma pré-aula, vamos dizer assim, para nivelar aqui um pouco de histórico, filosofia do Postgres. Alguns conceitos básicos, tipos básicos, só pra gente não sair falando sobre algumas especificidades da ferramenta sem entender de onde tudo isso veio, certo? Então, acho que é legal a gente falar por que o Postgres, né? Bom...

**[00:55]** Muitas vezes o desenvolvedor escolhe o banco de dados porque é o framework configurado por padrão, vamos dizer assim. Isso não é legal. É importante a gente escolher a ferramenta e entender por que a gente está escolhendo aquela ferramenta. Então, como eu falei, eu quero falar aqui um pouco mais de onde o Postgres veio, porque também como ele funciona. Em alguns cenários mais básicos, pra você escolher isso de maneira consciente, tá? Bom, vamos começar aqui com um pouco de história então. De onde veio o Postgres SQL? Ele não nasceu ontem, né? Ele não é uma ferramenta que começou recente, de uma startup, de garagem.

**[01:45]** Ele tem uma base acadêmica profunda, assim, profunda. Os estudos do Postgres começaram nos anos 70 com o Michael... Desculpa, não é Michael. É Michael Stonebraker. Michael Stonebraker. Na Universidade de Berkeley, na Califórnia. Vamos pôr uma fotinho do Michael aqui. Aqui, ó. Nosso amigo Michael Stonebraker. Ele foi o cara que começou a estudar isso nos anos 70, né? Ele criou um banco de dados chamado Ingress. Certo? E aí, na continuidade do estudo dele, nos anos 80, ele pensou assim, pô, como que ele consegue evoluir isso, deixar melhor, focado em tipos complexos, regras rigorosas, estruturar mais o Ingress que ele tinha criado.

**[02:40]** E aí, surgiu um projeto que é o Post Ingress. Então, que acabou virando Post Ingress, né? Nos anos 90, o Postgres assumiu a linguagem SQL e aí, de fato, virou Postgres SQL, que a gente conhece hoje. Certo? Então, assim, o que é legal de entender que é um estudo de 40 anos, mais até, é que o Postgres, como eu falei, não é uma startup que começou agora e pode desaparecer do nada. Ele é algo que está sendo... construído com redundância, engenharia, foco em segurança. Ele foi feito não para quebrar rápido, como a gente fala, você age e quebra rápido. Pelo contrário, ele é feito, foi pensado para que o dado que está dentro dele, sob hipótese alguma, seja perdido ou corrompido.

**[03:42]** Então, o foco principal dele, nesses anos de estudo, é isso. Então vamos falar um pouquinho aqui sobre a continuidade da filosofia do Postgres, o fato dele ser open source. Hoje a gente tem muitos bancos bons no mercado, a gente não pode falar que ele é o único banco de dados, não é, tem muitos. Mas vamos pegar aqui um banco de dados que acho que muita gente usa, é bem popular, que é o MySQL. Ele também tinha essa semelhança, mas ele foi comprado... por uma empresa, depois são compradas pela Oracle, se eu não me engano. E essa mudança de direção acaba trazendo receio às pessoas que estão utilizando, um certo medo, instabilidade. E outras ferramentas são criadas para suprir esse desconforto, como o MariaDB, por exemplo.

**[04:42]** Ou, por exemplo, vamos pegar outros bancos aqui, NoSQL, que mudaram de licença. pra impedir provedores de nuvem de usá -la, né? Então, acabou deixando de ser open source. O Postgre é diferente, por quê? Ele é mantido por um grupo global descentralizado, que é o PGDG, se eu não me engano, que é o Postgre Global Development Group. Essa comunidade centralizada, nenhuma empresa é dona dela, né? Então... ele possui uma licença extremamente permissiva. Você pode criar um produto em cima dele, você pode vender o produto que você criou em cima dele. E é por isso que algumas empresas gigantes utilizam o Postgres como motor nas suas ferramentas.

**[05:33]** Como, por exemplo, o Aurora na AWS, o Alain de Bino na GCP. Então eles usam isso por saber da robustez, da qualidade e da questão da licença. É o banco de dados da internet livre, né? Vamos dizer assim. E aí vamos fazer aqui mais uma comparação com outros bancos aqui, principalmente o MySQL, né? É um debate bem comum até, né? Postgres ou MySQL, né? Antigamente, assim, vamos dizer, nos anos 2000, metade dos anos 2000, o MySQL era o banco mais popular, assim, ele era o mais utilizado pra web.

**[06:23]** Ele era focado, ele é, né, focado em leituras ultra rápidas. Mas ele sacrifica uma coisa por isso, né, ele sacrifica a integridade. Lá no Kubernetes, por exemplo, o MySQL não tinha nem chaves estrangeiras habilitadas. Então, o Postgres tomou o caminho inverso. A filosofia do Postgres sempre foi assim. A corretude é o mais importante. Se você manda o Postgres salvar uma string, ele verifica. Se você manda ele salvar uma data, ele valida. Ele prefere gastar esses milissegundos de processamento. do que salvar um dado inconsistente no seu sistema. E hoje em dia, com hardware cada vez mais modernos, o Postgres superou até, ou até empatou, superou em performance muitos cenários de alta concorrência, oferecendo o melhor dos dois mundos. Então, tanto a velocidade quanto a Corretude.

**[07:29]** Tem que contar outras questões, ele possui uma extensibilidade muito maior, com extensões e tipos customizados. Ele pode ser tratado até como um framework de dados, por exemplo, essa questão da extensibilidade. Você precisa salvar mapa e calcular distância, vamos lá, Uber. Você não precisa ter um banco específico para isso, existe uma extensão que é o PostGIS, que faz isso. Você precisa buscar textos no banco ignorando acentuação. Igual o Elasticsearch faz. Ele tem uma extensão que é o Full Text Search. Sei lá. A gente tá na era da IA agora. Ele tem uma extensão que é o PgVector, que faz busca semântica nativa.

**[08:17]** Então assim, ele tem uma extensibilidade enorme, enorme, enorme, enorme. E com uma robustez empresarial comparável. A Oracle ou o SQL Server, por exemplo, que são ferramentas extremamente consolidadas no mercado. Ah, significa que o Postgres deve ser utilizado para tudo ou é a melhor ferramenta de todas? Não necessariamente. Por exemplo, se você tem um app muito simples, CMS, uma SQL atende. Mas para sistemas críticos em que a integridade dos dados tem impacto relevante no seu negócio, usar uma ferramenta mais robusta que garante isso é... é importante, certo? Então é o seguinte, a gente vai fechar essa primeira parte do nivelamento aqui, eu acho que ficou claro de onde o Postgres veio, qual é a filosofia que ele adota, quais alguns benefícios que ele tem perante outros bancos de dados, e no próximo vídeo aqui, ainda no módulo de nivelamento, a gente vai falar um pouco dos tipos de dados, para a gente entender os tipos de dados básicos que o Postgres tem.

**[09:25]** E como eles funcionam. Certo? Até o próximo vídeo.

---

← [Introducao](../m01-conceitos-fundamentais/f426-m01-a02-introducao.md) · [Conceitos fundamentais 2](../m01-conceitos-fundamentais/f426-m01-a04-conceitos-fundamentais-2.md) →
