---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Conceitos fundamentais"
aula: 4
titulo: "Conceitos fundamentais 2"
duracao: "11:56"
status: transcrita
conteudo_id: 18684
video_id: "d9d63f5c-e418-400b-b4b9-9148fc4d0523"
temas: []
---

# Conceitos fundamentais 2

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Conceitos fundamentais](f426-m01-conceitos-fundamentais.md)

← [Conceitos fundamentais](../m01-conceitos-fundamentais/f426-m01-a03-conceitos-fundamentais.md) · [04 - Conceitos fundamentais 3](../m01-conceitos-fundamentais/f426-m01-a05-04-conceitos-fundamentais-3.md) →

## Transcrição

**[00:00]** Vamos lá então, gente. Vamos falar aqui, nessa segunda etapa aqui desse módulo de nivelamento, vamos falar sobre tipos de dados básicos, que é importante, assim, né? Como desenvolvedores, vocês sabem que em JavaScript ou Python, muitas vezes a gente não se preocupa com limite de memória de uma variável, ou até a tipagem em alguns casos, né? Mas no banco de dados, o tipo é muito importante. Ele dita como o disco e a memória vão se comportar. Então, você escolher um tipo errado no começo do seu projeto, do seu desenvolvimento, principalmente para sistemas que tendem a ficar em produção por bastante tempo, você escolhendo errado nesse início, significa que em um médio, longo prazo, você está jogando a performance para baixo. Então, é muito importante a gente decidir corretamente os tipos das colunas no momento da modelagem do banco.

**[01:13]** Então, aqui nessa tabela tem alguns exemplos e o uso recomendado, mas acho que é legal dar um toque, por exemplo, aqui na questão do float e do numeric. Acho que esse é um exemplo legal para a gente... não tem um problema, né? Aquela coisa, o bug na sexta-feira às 18 horas, esse tipo de... escolher o tipo certo aqui vai evitar esse tipo de problema, essa dor de cabeça. Quando a gente fala de dinheiro, a intuição inicial que a gente tem é assim, porra, eu tenho decimal, né? Então eu vou usar um float. Dinheiro tem decimal, 20 centavos, 10 reais, 20 centavos. Vou usar o float.

**[02:04]** Só que qual é o problema? A matemática. Do float. Ela trabalha com aproximações binárias. Quando ela está lá em processamento. Se você abrir aí. O Python. E digitar aí. 01 mais 02. O resultado não vai ser 03 exatamente. Mas vai ser 03, 00, 00, 00, 04. Por exemplo. Agora. Imagina isso em uma query. que calcula juros compostos, por exemplo, de 1, 2, 5 milhões de clientes, você vai gerar um monte desses centavos falsos, fantasmas, ou a mais ou a menos. Por isso que o ideal, quando você vai usar principalmente valores monetários aqui no Postgres, é usar o numeric ou decimal.

**[02:58]** Então, se você põe lá o numeric, 10, 2. ele garante a precisão matemática base 10, protegendo a regra de negócio. Você não vai ter esses centavos fantasmas, por exemplo, se você utilizar numeric, se você utilizar numeric em vez de utilizar o float. Então, o int, big int, a gente usa para, geralmente, IDs, contadores e tudo mais. Float, para cálculo científico, para matemática mesmo. E para dinheiro, o ideal é usar o numérico, certo? Então aqui, parte de tipos numéricos básicos, eu acho que é legal esse disclaimer aqui.

**[03:47]** Vamos falar do outro tipo aqui agora, o tipo de texto, né? E aqui no tipo de texto, se você já trabalha com uma SQL ou até com SQL Server, você deve ter um hábito... Gravado na sua mente. Que é quando você for gravar um texto. Você usa Varchar(255). Tamanho 255. Para e-mail. Nome. O que for. Varchar(255). O que a gente aprendeu. Eu me incluo nessa. É que isso economiza espaço. E deixa o banco mais rápido. Certo? Porém. No Postgres. Isso é um mito completo.

**[04:33]** A documentação oficial inclusive fala sobre isso. Ela deixa claro. O tipo VARCHAR e o tipo TEXT usam exatamente a mesma estrutura interna. O VARCHAR só adiciona uma checagem de limite, o que gasta uma unidade infinitesimal de CPU a mais aqui. Então, se você usar, por exemplo, um VARCHAR(50), Para o nome do cliente. E amanhã você tiver um cliente. Que tem 51 letras no nome. Quebrou. Você vai ter problema de insert. Se a sua API não tem a validação correta. Pode quebrar também. Você cria um problema maior.

**[05:20]** E aí você vai ter que rodar um. ALTER TABLE em produção. Sabe-se lá que tamanho que vai estar essa tabela. O tempo de processamento. Então você cria um problema. Pela documentação oficial do Postgres não faz muito sentido, não tem porquê. Então, a recomendação é que o texto não tenha um limite rígido exigido. Tipo assim, não pode ser maior que 10, não pode ser maior que 15, maior que 20. Se ele não tem um limite rígido, usa TEXT. E aí você não vai ter mais problema. Ele não tem problema de performance e ele não tem limitação de tamanho. Isso não vai ser um problema no futuro pra você. Então, acho que aqui, dos tipos de texto, eu vou achar o mais conhecido e o TEXT, o que a gente comentou agora. Foi importante para a gente estar por dentro.

**[06:15]** Vou falar de mais um tipo agora, data. A gente sabe, né? Sempre importante gravar as informações no banco de dados do timestamp, para saber quando foi alterado, quando foi inserido. Isso garante auditoria, rastreabilidade. Eu acho que é inquestionável a importância da gente ter um timestamp gravado, né? Mas aí, vamos lá. Quantas vezes você já pegou um problema em produção ou durante o desenvolvimento que era um bug de timezone, não é? De que você gravou, sei lá, o seu servidor está rodando... no horário de Greenwich e aí você, sei lá, no seu aplicativo local tá rodando horário de Brasília e as coisas acabam se perdendo.

**[07:11]** Isso é bem comum. Então, no Postgres a gente tem dois tipos aqui que a gente consegue resolver isso de uma maneira simples. Tem o timestamp e ele não armazena o fuso horário. Então ele pode ter esse problema de timezone. E o timestamp Z. Que ele sim armazena o fuso horário, certo? Ele converte para o UTC. Então, vamos imaginar aqui, vamos pegar um outro exemplo aqui. Imaginar um sistema de e-commerce. Um usuário em São Paulo faz uma compra às 14 horas. O servidor de aplicação está lá na AWS em Virgínia, por exemplo, né? Se você usar o timestamp, o banco vai gravar 14 horas, que é o horário que o cliente fez a compra. Se o servidor mudar...

**[08:02]** Ou sei lá. Olhar um banco de dados. Sei lá. Lá na Índia. Vai ver 14 horas. A informação original se perdeu. Porque ele não comprou isso. Às 14 horas de Virgínia. Ou às 14 horas lá na Índia. Se você usa o timestamp Z. Ele pega a data. Converte para o UTC. E salva. Quando a sua aplicação faz o select. Ele devolve a hora correta. Adaptada para o fuso horário de quem está pedindo. Então, você sempre vai ter o dado exato de quando foi feita a compra, foi feita a compra nesse horário. Então, quando você consultar, alguém consultar em outras regiões do mundo, o horário vai estar ajustado para aquela região e aí isso facilita muito a validação de logs, essas conversas e tudo mais. Então, aqui...

**[09:00]** O timestamp D geralmente é o mais recomendado por evitar essas ambiguidades em produção, certo? E aqui, para a gente fechar essa segunda parte, vamos falar de chaves primárias aqui. Então, o padrão de chave primária geralmente é serial, né? É uma sequência, um, dois, três, e assim vai. Mas ele é ótimo para índice, né? Mas ele tem um cenário de segurança geralmente associado, que é importante, que eu já vi acontecer e você já deve ter visto também. Vamos supor aqui, você tem uma API que o endpoint de consulta dos usuários é pelo ID. Então você tem lá o site .com barra usuário barra 150.

**[09:50]** Você pode sofrer um ataque chamado IDOR, Insecure Direct Object Reference. Porque você pode pôr um bot, alguém pode pôr um bot para rodar em loop. Sei lá, de 1 a 10 mil, e consultar toda a sua base. Além disso, ele expõe quantos clientes têm cadastrados, né? Você consegue, como eu falei, esse loop vai ver até quanto tem, ah, se foi até 10 mil, aqui tem 10 mil, se foi até 11 mil, aqui tem 11 mil. Então você tem essa questão de segurança. O que que é recomendado, né, como melhor prática? Para todas as rotas públicas, a melhor prática é usar o UID, certo? O que é o UID, gente? É aquele ID composto de 16 bytes que ele tem uma...

**[10:42]** Como que pode se dizer? Uma unicidade global, né? Deixa eu abrir aqui um para mostrar para vocês. Só para vocês entenderem. Deixa eu abrir o site aqui. Ó, pronto. Tá aqui. Um gerador de UID. Ele gera esse identificador único que... Globalmente será único. E não significa absolutamente nada, Você não sabe quantos usuários têm, Qual usuário é. Então isso aqui é o UID. Essa é a recomendação para se usar. Ele permite que vários servidores diferentes gerem IDs sem ter uma chave duplicada no caminho. Ele, claro, ocupa um pouco mais de espaço, mas mesmo assim...

**[11:29]** Ele traz aqui outras vantagens que fazem sentido e se tornam muito superiores ao uso de um ID serial normal. Vamos continuar aqui no próximo vídeo, esse modo de nivelamento, Vamos falar um pouco sobre constraints também, Que é importante a gente dar essa unificada no Conhecimento para todo mundo estar no mesmo lugar, Certo? Até o próximo vídeo então.

---

← [Conceitos fundamentais](../m01-conceitos-fundamentais/f426-m01-a03-conceitos-fundamentais.md) · [04 - Conceitos fundamentais 3](../m01-conceitos-fundamentais/f426-m01-a05-04-conceitos-fundamentais-3.md) →
