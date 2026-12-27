---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Design Docs com IA"
modulo: "Architecture Decision Record"
aula: 1
titulo: "Introdução a ADRs"
duracao: "02:00"
status: transcrita
conteudo_id: 17118
video_id: "64cf7b98-b7ed-400c-a112-c0e5e071fc8c"
temas: []
---

# Introdução a ADRs

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Design Docs com IA](../fc07-design-docs-com-ia.md) › [Architecture Decision Record](fc07-m06-architecture-decision-record.md)

← [Acesso aos prompts](../m05-diagramas-design-e-arquitetura/fc07-m05-a14-acesso-aos-prompts.md) · [Estrutura clássica](../m06-architecture-decision-record/fc07-m06-a02-estrutura-classica.md) →

## Resumo da plataforma

### ADR como registro do porquê arquitetural
Architecture Decision Record é um documento usado para registrar decisões arquiteturais relevantes e, principalmente, o motivo de elas terem sido tomadas. Código-fonte mostra o que foi implementado, mas raramente preserva com clareza as restrições, trade-offs e pressões que levaram àquela escolha. O ADR existe para transformar esse raciocínio em memória técnica explícita, acessível mesmo anos depois. Isso reduz a perda de contexto e evita que decisões importantes virem apenas tradição oral dentro do time.

### Memória técnica explícita e continuidade ao longo do tempo
Sistemas costumam evoluir por muitos anos, enquanto pessoas entram e saem do projeto continuamente. Quando o contexto das mudanças arquiteturais depende da lembrança de indivíduos específicos, o time fica vulnerável a interpretações incompletas, retrabalho e reversões mal informadas. Registrar decisões cria continuidade do raciocínio arquitetural ao longo do tempo, porque preserva não só a escolha final, mas também o porquê daquela escolha ter feito sentido naquele momento. O valor disso cresce conforme a vida útil do sistema aumenta.

### Valor histórico da documentação arquitetural
O histórico de decisões funciona como uma timeline arquitetural do sistema. Em vez de enxergar a arquitetura como uma fotografia estática, o time passa a enxergá-la como uma sequência de escolhas feitas em resposta a necessidades concretas. Esse histórico ajuda a entender por que certas partes do sistema mudaram, quais direções foram priorizadas e quais consequências já eram conhecidas quando a decisão foi tomada. Documentar esse percurso torna a manutenção e a evolução mais seguras.

### Quando ADR se torna especialmente útil
ADR é mais valioso quando a decisão tem impacto estrutural, afeta múltiplas partes do sistema ou tende a gerar dúvidas no futuro. Isso inclui mudanças arquiteturais relevantes, escolhas que envolvem trade-offs importantes e decisões cujo motivo não ficará evidente apenas olhando o código. Nem toda decisão operacional precisa virar ADR; o foco está naquilo que influencia a arquitetura e cuja justificativa precisa sobreviver ao tempo. O critério central é simples: se esquecer o porquê prejudica a evolução do sistema, vale registrar.

### Relação entre ADR e IA
A utilidade do ADR aumenta em ambientes com inteligência artificial porque modelos conseguem operar melhor quando encontram contexto explícito, e não apenas artefatos dispersos. Um sistema de IA pode usar ADRs para recuperar intenção arquitetural, relacionar mudanças ao longo do tempo e apoiar análise, geração e revisão de documentação. Sem esse registro, a IA tende a inferir motivos a partir do código e de sinais indiretos, o que é mais frágil. Com memória técnica bem documentada, a IA deixa de adivinhar e passa a trabalhar sobre contexto declarado.

## Transcrição

**[00:01]** Bom, pessoal, agora a gente tá entrando num outro momento, num assunto extremamente importante e que tem tudo a ver com essa parte de design docs, tá? Inclusive, na minha opinião, esse é um dos documentos, entre aspas, mais importantes que você pode ter no seu projeto, porque, no final das contas, ele vai documentar o seu projeto durante o ciclo de vida dele, ou seja, ele vai trazer para vocês, de uma forma cada vez mais clara, o porquê determinadas decisões arquiteturais foram tomadas ao longo do tempo. E isso, na realidade, pessoal, é ouro, porque sistemas demoram muito, mais muitos anos para serem feitos, desenvolvedores entram, desenvolvedores saem, e se você tivesse registrado o porquê grandes partes das mudanças arquiteturais foram tomadas durante o tempo, sem dúvidas ficaria muito mais fácil para o time, para o desenvolvedor, e também agora para a inteligência artificial. Então, a gente vai falar sobre um documento chamado ADR, que é Architecture Decision Record.

**[01:13]** E durante esse capítulo, eu quero trazer para vocês e tentar deixar mais claro o quando, como, aonde você deve utilizar e não deve utilizar esse tipo de documento. Vou tentar trazer diversos esquemas para que fique mais fácil você... entre aspas, memorizar ou ressignificar muita coisa que você foi aprendendo ao longo dos anos em relação à documentação. E, obviamente, a gente vai ver como a inteligência artificial consegue fazer, entre aspas, uma mágica para nos ajudar nessas tarefas. Então, vamos nessa, porque tem bastante coisa para a gente ver agora sobre Architecture Decision Record.

---

← [Acesso aos prompts](../m05-diagramas-design-e-arquitetura/fc07-m05-a14-acesso-aos-prompts.md) · [Estrutura clássica](../m06-architecture-decision-record/fc07-m06-a02-estrutura-classica.md) →
